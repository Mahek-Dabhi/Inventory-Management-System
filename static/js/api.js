// API Configuration
const API_BASE_URL = 'http://localhost:8000';

// Helper function to make API calls
async function apiCall(endpoint, method = 'GET', data = null) {
    const options = {
        method: method,
        headers: {
            'Content-Type': 'application/json',
        }
    };

    if (data) {
        options.body = JSON.stringify(data);
    }

    try {
        console.log(`API Call: ${method} ${endpoint}`, data || '');
        
        const response = await fetch(`${API_BASE_URL}${endpoint}`, options);
        const result = await response.json();
        
        console.log(`API Response:`, result);
        
        if (!response.ok) {
            throw new Error(result.detail || 'API request failed');
        }
        
        return result;
    } catch (error) {
        console.error('API Error:', error);
        showNotification(error.message, 'error');
        throw error;
    }
}

// Notification system
function showNotification(message, type = 'success') {
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 25px;
        background: ${type === 'success' ? '#4CAF50' : '#f44336'};
        color: white;
        border-radius: 5px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        z-index: 10000;
        animation: slideIn 0.3s ease;
    `;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

// Products API
const ProductsAPI = {
    getAll: () => apiCall('/products'),
    getById: (id) => apiCall(`/products/${id}`),
    create: (product) => apiCall('/products', 'POST', product),
    update: (id, product) => apiCall(`/products/${id}`, 'PUT', product),
    delete: (id) => apiCall(`/products/${id}`, 'DELETE'),
    search: (query) => apiCall(`/products/search/${query}`)
};

// Sales API
const SalesAPI = {
    create: (sale) => apiCall('/sales', 'POST', sale)
};

// Purchases API
const PurchasesAPI = {
    create: (purchase) => apiCall('/purchases', 'POST', purchase)
};

// Categories API
const CategoriesAPI = {
    getAll: () => apiCall('/categories'),
    create: (category) => apiCall('/categories', 'POST', category),
    delete: (name) => apiCall(`/categories/${name}`, 'DELETE')
};

// Suppliers API
const SuppliersAPI = {
    getAll: () => apiCall('/suppliers'),
    getById: (id) => apiCall(`/suppliers/${id}`),
    create: (supplier) => apiCall('/suppliers', 'POST', supplier),
    delete: (id) => apiCall(`/suppliers/${id}`, 'DELETE')
};

// Users API
const UsersAPI = {
    register: (user) => apiCall('/users/register', 'POST', user),
    login: (credentials) => apiCall('/users/login', 'POST', credentials)
};

// Reports API
const ReportsAPI = {
    products: () => apiCall('/reports/products'),
    sales: () => apiCall('/reports/sales'),
    purchases: () => apiCall('/reports/purchases'),
    profit: () => apiCall('/reports/profit'),
    lowStock: () => apiCall('/reports/low-stock')
};

// Audit API
const AuditAPI = {
    getAll: () => apiCall('/audit'),
    getRecent: (limit) => apiCall(`/audit/recent/${limit}`)
};

// Backup API
const BackupAPI = {
    export: () => apiCall('/backup/export')
};

// Session management
const Session = {
    setUser: (username) => localStorage.setItem('username', username),
    getUser: () => localStorage.getItem('username'),
    logout: () => {
        localStorage.removeItem('username');
        window.location.href = '/login.html';
    },
    checkAuth: () => {
        if (!Session.getUser() && !window.location.pathname.includes('login.html')) {
            window.location.href = '/login.html';
        }
    }
};

// Add CSS for notifications
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from { transform: translateX(400px); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    @keyframes slideOut {
        from { transform: translateX(0); opacity: 1; }
        to { transform: translateX(400px); opacity: 0; }
    }
`;
document.head.appendChild(style);