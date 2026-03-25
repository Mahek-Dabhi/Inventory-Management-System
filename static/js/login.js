// Don't check auth on login page
if (window.location.pathname.includes('login.html')) {
    localStorage.removeItem('username');
}

// Login Form Handler
document.getElementById('loginForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const loginBtn = document.getElementById('loginBtn');
    const originalText = loginBtn.textContent;
    
    try {
        loginBtn.textContent = 'Logging in...';
        loginBtn.disabled = true;
        
        const username = document.getElementById('username').value.trim();
        const password = document.getElementById('password').value;
        
        if (!username || !password) {
            throw new Error('Please fill in all fields');
        }
        
        // Enforce password max length
        if (password.length > 72) {
            throw new Error('Password too long (max 72 characters)');
        }
        
        const result = await UsersAPI.login({ username, password });
        
        Session.setUser(username);
        showNotification('Login successful! Redirecting...', 'success');
        
        setTimeout(() => {
            window.location.href = '/dashboard.html';
        }, 1000);
        
    } catch (error) {
        loginBtn.textContent = originalText;
        loginBtn.disabled = false;
        
        console.error('Login error:', error);
        showNotification(error.message || 'Login failed. Please check your credentials.', 'error');
    }
});

// Register Form Handler
document.getElementById('registerForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const registerBtn = document.getElementById('registerBtn');
    const originalText = registerBtn.textContent;
    
    try {
        registerBtn.textContent = 'Registering...';
        registerBtn.disabled = true;
        
        const username = document.getElementById('regUsername').value.trim();
        const email = document.getElementById('regEmail').value.trim();
        const password = document.getElementById('regPassword').value;
        const confirmPassword = document.getElementById('regPasswordConfirm').value;
        
        // Validation
        if (!username || !password || !confirmPassword) {
            throw new Error('Please fill in all required fields');
        }
        
        if (username.length < 3) {
            throw new Error('Username must be at least 3 characters long');
        }
        
        if (username.length > 50) {
            throw new Error('Username cannot be longer than 50 characters');
        }
        
        if (password.length < 4) {
            throw new Error('Password must be at least 4 characters long');
        }
        
        if (password.length > 72) {
            throw new Error('Password cannot be longer than 72 characters');
        }
        
        if (password !== confirmPassword) {
            throw new Error('Passwords do not match');
        }
        
        const userData = {
            username: username,
            password: password,
            email: email || ""
        };
        
        console.log('Attempting to register user:', username);
        
        const result = await UsersAPI.register(userData);
        
        console.log('Registration result:', result);
        
        showNotification('Registration successful! Please login.', 'success');
        
        // Clear form and close modal
        document.getElementById('registerForm').reset();
        setTimeout(() => {
            closeRegisterModal();
            // Pre-fill the username in login form
            document.getElementById('username').value = username;
            document.getElementById('password').focus();
        }, 1500);
        
    } catch (error) {
        registerBtn.textContent = originalText;
        registerBtn.disabled = false;
        
        console.error('Registration error:', error);
        
        let errorMessage = 'Registration failed. ';
        
        if (error.message) {
            errorMessage = error.message;
        } else if (error.detail) {
            errorMessage += error.detail;
        } else {
            errorMessage += 'Please try again.';
        }
        
        showNotification(errorMessage, 'error');
    }
});

// Real-time password length check
document.getElementById('regPassword').addEventListener('input', (e) => {
    const password = e.target.value;
    const small = e.target.nextElementSibling;
    
    if (password.length > 72) {
        small.textContent = `Password too long! (${password.length}/72 characters)`;
        small.style.color = 'red';
        e.target.style.borderColor = 'red';
    } else if (password.length >= 4) {
        small.textContent = `Good password length (${password.length}/72 characters)`;
        small.style.color = 'green';
        e.target.style.borderColor = 'green';
    } else {
        small.textContent = '4-72 characters';
        small.style.color = '#6b7280';
        e.target.style.borderColor = '';
    }
});

// Show/Hide Register Modal
document.getElementById('showRegister').addEventListener('click', (e) => {
    e.preventDefault();
    document.getElementById('registerModal').classList.add('active');
});

function closeRegisterModal() {
    document.getElementById('registerModal').classList.remove('active');
    document.getElementById('registerForm').reset();
    document.getElementById('registerBtn').textContent = 'Register';
    document.getElementById('registerBtn').disabled = false;
    
    // Reset password field styling
    const passwordField = document.getElementById('regPassword');
    const small = passwordField.nextElementSibling;
    passwordField.style.borderColor = '';
    small.textContent = '4-72 characters';
    small.style.color = '#6b7280';
}

// Close modal on outside click
document.getElementById('registerModal').addEventListener('click', (e) => {
    if (e.target.id === 'registerModal') {
        closeRegisterModal();
    }
});

// Close modal with Escape key
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
        closeRegisterModal();
    }
});