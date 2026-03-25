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

// Load recent sales
async function loadSales() {
    try {
        const result = await ReportsAPI.sales();
        const tbody = document.getElementById('salesTable');
        
        if (result.sales.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6" class="text-center">No sales recorded</td></tr>';
            return;
        }

        // Show only recent 10 sales
        const recentSales = result.sales.slice(0, 10);
        
        tbody.innerHTML = recentSales.map(sale => `
            <tr>
                <td>${new Date(sale.timestamp).toLocaleDateString()}</td>
                <td>${sale.product_name}</td>
                <td>${sale.quantity}</td>
                <td>₹${sale.sale_price.toFixed(2)}</td>
                <td><strong>₹${sale.total_amount.toFixed(2)}</strong></td>
                <td>${sale.customer_name || '-'}</td>
            </tr>
        `).join('');
    } catch (error) {
        document.getElementById('salesTable').innerHTML = 
            '<tr><td colspan="6" class="text-center">Error loading sales</td></tr>';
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

    document.getElementById('availableStock').textContent = stock;
    document.getElementById('productPrice').textContent = price.toFixed(2);
    document.getElementById('salePrice').value = price;
    document.getElementById('productInfo').classList.remove('hidden');
    
    calculateTotal();
});

// Quantity input handler
document.getElementById('quantity').addEventListener('input', calculateTotal);
document.getElementById('salePrice').addEventListener('input', calculateTotal);

// Calculate total amount
function calculateTotal() {
    const quantity = parseInt(document.getElementById('quantity').value) || 0;
    const salePrice = parseFloat(document.getElementById('salePrice').value) || 0;
    
    if (quantity > 0 && salePrice > 0) {
        const total = quantity * salePrice;
        document.getElementById('totalValue').textContent = total.toFixed(2);
        document.getElementById('totalAmount').classList.remove('hidden');
    } else {
        document.getElementById('totalAmount').classList.add('hidden');
    }

    // Check if quantity exceeds stock
    if (selectedProduct && quantity > selectedProduct.stock) {
        document.getElementById('quantity').style.borderColor = 'var(--danger-color)';
        showNotification(`Only ${selectedProduct.stock} units available in stock!`, 'error');
    } else {
        document.getElementById('quantity').style.borderColor = '';
    }
}

// Sales form submit
document.getElementById('salesForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    if (!selectedProduct) {
        showNotification('Please select a product', 'error');
        return;
    }

    const quantity = parseInt(document.getElementById('quantity').value);
    
    if (quantity > selectedProduct.stock) {
        showNotification('Insufficient stock!', 'error');
        return;
    }

    const saleData = {
        product_id: selectedProduct.id,
        quantity: quantity,
        sale_price: parseFloat(document.getElementById('salePrice').value),
        customer_name: document.getElementById('customerName').value
    };

    try {
        await SalesAPI.create(saleData);
        showNotification('Sale recorded successfully!', 'success');
        document.getElementById('salesForm').reset();
        document.getElementById('productInfo').classList.add('hidden');
        document.getElementById('totalAmount').classList.add('hidden');
        selectedProduct = null;
        loadProducts();
        loadSales();
    } catch (error) {
        showNotification(error.message, 'error');
    }
});

// Initialize
loadProducts();
loadSales();