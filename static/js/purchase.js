Session.checkAuth();

let selectedProduct = null;

// Load products for dropdown
async function loadProducts() {
    try {
        const result = await ProductsAPI.getAll();
        const select = document.getElementById('productSelect');
        
        select.innerHTML = '<option value="">-- Select Product --</option>' +
            result.products.map(product => 
                `<option value="${product.product_id}" data-stock="${product.quantity}" data-price="${product.price}">
                    ${product.name} (ID: ${product.product_id}) - Stock: ${product.quantity}
                </option>`
            ).join('');
    } catch (error) {
        console.error('Error loading products:', error);
    }
}

// Load suppliers for dropdown
async function loadSuppliers() {
    try {
        const result = await SuppliersAPI.getAll();
        const select = document.getElementById('supplierSelect');
        
        select.innerHTML = '<option value="">-- Select Supplier --</option>' +
            result.suppliers.map(supplier => 
                `<option value="${supplier._id}">
                    ${supplier.name} - ${supplier.contact}
                </option>`
            ).join('');
    } catch (error) {
        console.error('Error loading suppliers:', error);
    }
}

// Load recent purchases
async function loadPurchases() {
    try {
        const result = await ReportsAPI.purchases();
        const tbody = document.getElementById('purchaseTable');
        
        if (result.purchases.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6" class="text-center">No purchases recorded</td></tr>';
            return;
        }

        // Show only recent 10 purchases
        const recentPurchases = result.purchases.slice(0, 10);
        
        tbody.innerHTML = recentPurchases.map(purchase => `
            <tr>
                <td>${new Date(purchase.timestamp).toLocaleDateString()}</td>
                <td>${purchase.product_name}</td>
                <td>${purchase.supplier_id}</td>
                <td>${purchase.quantity}</td>
                <td>₹${purchase.cost_per_unit.toFixed(2)}</td>
                <td><strong>₹${purchase.total_cost.toFixed(2)}</strong></td>
            </tr>
        `).join('');
    } catch (error) {
        document.getElementById('purchaseTable').innerHTML = 
            '<tr><td colspan="6" class="text-center">Error loading purchases</td></tr>';
    }
}

// Product selection handler
document.getElementById('productSelect').addEventListener('change', (e) => {
    const option = e.target.selectedOptions[0];
    
    if (!option.value) {
        document.getElementById('productInfo').classList.add('hidden');
        selectedProduct = null;
        return;
    }

    const stock = parseInt(option.dataset.stock);
    const price = parseFloat(option.dataset.price);

    selectedProduct = {
        id: option.value,
        stock: stock,
        price: price
    };

    document.getElementById('currentStock').textContent = stock;
    document.getElementById('productPrice').textContent = price.toFixed(2);
    document.getElementById('costPerUnit').value = price;
    document.getElementById('productInfo').classList.remove('hidden');
    
    calculateTotal();
});

// Calculate total cost
document.getElementById('quantity').addEventListener('input', calculateTotal);
document.getElementById('costPerUnit').addEventListener('input', calculateTotal);

function calculateTotal() {
    const quantity = parseInt(document.getElementById('quantity').value) || 0;
    const costPerUnit = parseFloat(document.getElementById('costPerUnit').value) || 0;
    
    if (quantity > 0 && costPerUnit > 0 && selectedProduct) {
        const total = quantity * costPerUnit;
        const newStock = selectedProduct.stock + quantity;
        
        document.getElementById('totalValue').textContent = total.toFixed(2);
        document.getElementById('newStock').textContent = `New Stock after purchase: ${newStock} units`;
        document.getElementById('totalCost').classList.remove('hidden');
    } else {
        document.getElementById('totalCost').classList.add('hidden');
    }
}

// Purchase form submit
document.getElementById('purchaseForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    if (!selectedProduct) {
        showNotification('Please select a product', 'error');
        return;
    }

    const purchaseData = {
        product_id: selectedProduct.id,
        supplier_id: document.getElementById('supplierSelect').value,
        quantity: parseInt(document.getElementById('quantity').value),
        cost_per_unit: parseFloat(document.getElementById('costPerUnit').value)
    };

    try {
        await PurchasesAPI.create(purchaseData);
        showNotification('Purchase recorded successfully! Stock updated.', 'success');
        document.getElementById('purchaseForm').reset();
        document.getElementById('productInfo').classList.add('hidden');
        document.getElementById('totalCost').classList.add('hidden');
        selectedProduct = null;
        loadProducts();
        loadPurchases();
    } catch (error) {
        showNotification(error.message, 'error');
    }
});

// Initialize
loadProducts();
loadSuppliers();
loadPurchases();