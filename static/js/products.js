Session.checkAuth();

let isEditMode = false;
let existingProductIds = [];

// Generate random Product ID
function generateProductId() {
    const prefix = 'PROD';
    const timestamp = Date.now().toString().slice(-6);
    const random = Math.floor(Math.random() * 1000).toString().padStart(3, '0');
    const productId = `${prefix}${timestamp}${random}`;
    
    document.getElementById('productId').value = productId;
    
    // Check if it already exists
    checkProductIdAvailability(productId);
}

// Check if Product ID is available
async function checkProductIdAvailability(productId) {
    if (!productId || productId.trim() === '') return;
    
    const inputField = document.getElementById('productId');
    
    try {
        // Check in our local list first
        if (existingProductIds.includes(productId)) {
            inputField.style.borderColor = 'var(--danger-color)';
            showNotification('Product ID already exists! Click Generate for a new one.', 'error');
            return false;
        }
        
        inputField.style.borderColor = 'var(--success-color)';
        return true;
        
    } catch (error) {
        console.error('Error checking product ID:', error);
        return true; // Assume available if check fails
    }
}

// Load all products
async function loadProducts() {
    const tbody = document.getElementById('productsTable');
    
    try {
        console.log('Loading products...');
        const result = await ProductsAPI.getAll();
        console.log('Products loaded:', result);
        
        // Store existing product IDs
        existingProductIds = result.products.map(p => p.product_id);
        
        displayProducts(result.products);
    } catch (error) {
        console.error('Error loading products:', error);
        tbody.innerHTML = `
            <tr>
                <td colspan="7" class="text-center" style="color: var(--danger-color); padding: 40px;">
                    <div style="font-size: 48px; margin-bottom: 15px;">❌</div>
                    <strong>Error loading products</strong>
                    <p style="color: #6b7280; margin-top: 10px;">${error.message || 'Please check if the server is running'}</p>
                    <button class="btn btn-primary" onclick="loadProducts()" style="margin-top: 15px;">🔄 Retry</button>
                </td>
            </tr>
        `;
    }
}

// Display products in table
function displayProducts(products) {
    const tbody = document.getElementById('productsTable');
    
    if (!products || products.length === 0) {
        tbody.innerHTML = `
            <tr>
                <td colspan="7" class="text-center" style="padding: 40px;">
                    <div style="font-size: 48px; margin-bottom: 15px;">📦</div>
                    <strong>No products found</strong>
                    <p style="color: #6b7280; margin-top: 10px;">Click "+ Add Product" to create your first product</p>
                    <button class="btn btn-primary" onclick="openAddModal()" style="margin-top: 15px;">+ Add Your First Product</button>
                </td>
            </tr>
        `;
        return;
    }

    tbody.innerHTML = products.map(product => `
        <tr>
            <td><strong>${product.product_id}</strong></td>
            <td>${product.name}</td>
            <td><span class="badge" style="background: #e0e7ff; color: #3730a3;">${product.category}</span></td>
            <td><strong>₹${product.price.toFixed(2)}</strong></td>
            <td><strong>${product.quantity}</strong></td>
            <td>
                ${product.low_stock ? 
                    '<span class="badge badge-danger">⚠️ Low Stock</span>' : 
                    '<span class="badge badge-success">✓ In Stock</span>'}
            </td>
            <td>
                <button class="btn btn-sm btn-primary" onclick="editProduct('${product.product_id}')" title="Edit product">✏️ Edit</button>
                <button class="btn btn-sm btn-danger" onclick="deleteProduct('${product.product_id}')" title="Delete product">🗑️</button>
            </td>
        </tr>
    `).join('');
}

// Load categories for dropdown
async function loadCategories() {
    try {
        console.log('Loading categories...');
        const result = await CategoriesAPI.getAll();
        console.log('Categories loaded:', result);
        
        const select = document.getElementById('category');
        
        if (!result.categories || result.categories.length === 0) {
            select.innerHTML = `
                <option value="">⚠️ No categories available</option>
                <option value="" disabled>──────────────────</option>
                <option value="" disabled>Please add categories first</option>
            `;
            showNotification('No categories found. Please add categories first!', 'error');
            return;
        }
        
        // Sort categories alphabetically
        const sortedCategories = result.categories.sort((a, b) => 
            a.name.localeCompare(b.name)
        );
        
        select.innerHTML = '<option value="">-- Select Category --</option>' + 
            sortedCategories.map(cat => 
                `<option value="${cat.name}">${cat.name}</option>`
            ).join('');
            
    } catch (error) {
        console.error('Error loading categories:', error);
        const select = document.getElementById('category');
        select.innerHTML = '<option value="">❌ Error loading categories</option>';
    }
}

// Open add modal
function openAddModal() {
    isEditMode = false;
    document.getElementById('modalTitle').textContent = 'Add New Product';
    document.getElementById('productForm').reset();
    document.getElementById('productId').disabled = false;
    document.getElementById('productId').style.borderColor = '';
    document.getElementById('saveBtn').textContent = '💾 Save Product';
    
    // Auto-generate Product ID
    generateProductId();
    
    document.getElementById('productModal').classList.add('active');
    
    // Reload categories when opening modal
    loadCategories();
}

// Edit product
async function editProduct(productId) {
    try {
        const result = await ProductsAPI.getById(productId);
        const product = result.product;
        
        isEditMode = true;
        document.getElementById('modalTitle').textContent = 'Edit Product';
        document.getElementById('editProductId').value = product.product_id;
        document.getElementById('productId').value = product.product_id;
        document.getElementById('productId').disabled = true;
        document.getElementById('productId').style.borderColor = '';
        document.getElementById('productName').value = product.name;
        document.getElementById('category').value = product.category;
        document.getElementById('price').value = product.price;
        document.getElementById('quantity').value = product.quantity;
        document.getElementById('description').value = product.description || '';
        document.getElementById('saveBtn').textContent = '💾 Update Product';
        
        document.getElementById('productModal').classList.add('active');
        
        // Reload categories when opening modal
        await loadCategories();
        // Set the category again after categories are loaded
        document.getElementById('category').value = product.category;
        
    } catch (error) {
        showNotification('Error loading product: ' + error.message, 'error');
    }
}

// Delete product
async function deleteProduct(productId) {
    if (!confirm(`⚠️ Are you sure you want to delete product "${productId}"?\n\nThis action cannot be undone!`)) return;
    
    try {
        await ProductsAPI.delete(productId);
        showNotification('✅ Product deleted successfully', 'success');
        loadProducts();
    } catch (error) {
        showNotification('❌ Error deleting product: ' + error.message, 'error');
    }
}

// Close modal
function closeProductModal() {
    document.getElementById('productModal').classList.remove('active');
    document.getElementById('productForm').reset();
    document.getElementById('productId').style.borderColor = '';
}

// Product form submit
document.getElementById('productForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const saveBtn = document.getElementById('saveBtn');
    const originalText = saveBtn.textContent;
    
    const productData = {
        product_id: document.getElementById('productId').value.trim(),
        name: document.getElementById('productName').value.trim(),
        category: document.getElementById('category').value,
        price: parseFloat(document.getElementById('price').value),
        quantity: parseInt(document.getElementById('quantity').value),
        description: document.getElementById('description').value.trim()
    };

    // Validation
    if (!productData.product_id) {
        showNotification('❌ Product ID is required', 'error');
        return;
    }

    if (!productData.name) {
        showNotification('❌ Product name is required', 'error');
        return;
    }

    if (!productData.category) {
        showNotification('❌ Please select a category', 'error');
        return;
    }

    if (isNaN(productData.price) || productData.price <= 0) {
        showNotification('❌ Price must be greater than 0', 'error');
        return;
    }

    if (isNaN(productData.quantity) || productData.quantity < 0) {
        showNotification('❌ Quantity cannot be negative', 'error');
        return;
    }

    // Check if Product ID already exists (only for new products)
    if (!isEditMode && existingProductIds.includes(productData.product_id)) {
        showNotification('❌ Product ID already exists! Click Generate button for a new ID.', 'error');
        return;
    }

    try {
        saveBtn.textContent = '⏳ Saving...';
        saveBtn.disabled = true;
        
        if (isEditMode) {
            const editId = document.getElementById('editProductId').value;
            delete productData.product_id; // Don't send product_id in update
            await ProductsAPI.update(editId, productData);
            showNotification('✅ Product updated successfully', 'success');
        } else {
            await ProductsAPI.create(productData);
            showNotification('✅ Product created successfully', 'success');
        }
        
        closeProductModal();
        loadProducts();
        
    } catch (error) {
        saveBtn.textContent = originalText;
        saveBtn.disabled = false;
        
        let errorMessage = error.message || 'Error saving product';
        
        // Handle specific error cases
        if (errorMessage.includes('already exists')) {
            errorMessage = '❌ Product ID already exists! Click "Generate" button for a new ID.';
            // Auto-generate a new ID
            if (!isEditMode) {
                setTimeout(() => generateProductId(), 1500);
            }
        }
        
        showNotification(errorMessage, 'error');
    }
});

// Real-time Product ID validation
document.getElementById('productId').addEventListener('input', (e) => {
    const productId = e.target.value.trim();
    if (productId && !isEditMode) {
        checkProductIdAvailability(productId);
    }
});

// Search functionality
let searchTimeout;
document.getElementById('searchInput').addEventListener('input', (e) => {
    clearTimeout(searchTimeout);
    const query = e.target.value.trim();
    
    if (query.length === 0) {
        loadProducts();
        return;
    }
    
    if (query.length < 2) {
        return; // Wait for at least 2 characters
    }
    
    searchTimeout = setTimeout(async () => {
        try {
            console.log('Searching for:', query);
            const result = await ProductsAPI.search(query);
            console.log('Search results:', result);
            displayProducts(result.products);
        } catch (error) {
            console.error('Search error:', error);
            showNotification('Search error: ' + error.message, 'error');
        }
    }, 300);
});

// Close modal on outside click
document.getElementById('productModal').addEventListener('click', (e) => {
    if (e.target.id === 'productModal') {
        closeProductModal();
    }
});

// Close modal with Escape key
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && document.getElementById('productModal').classList.contains('active')) {
        closeProductModal();
    }
});

// Initialize
console.log('Initializing products page...');
loadProducts();
loadCategories();