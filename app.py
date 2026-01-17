from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>QuickBite - Food Delivery</title>
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
                font-family: 'Segoe UI', system-ui, sans-serif;
            }

            :root {
                --primary-yellow: #FFD700;
                --dark-yellow: #FFC107;
                --light-yellow: #FFF9C4;
                --accent-yellow: #FFEB3B;
                --dark-bg: #1A1A1A;
                --card-bg: #2D2D2D;
                --text-light: #FFFFFF;
                --text-gray: #E0E0E0;
                --shadow: 0 8px 30px rgba(255, 215, 0, 0.15);
            }

            body {
                background-color: var(--dark-bg);
                color: var(--text-light);
                min-height: 100vh;
            }

            .container {
                max-width: 1200px;
                margin: 0 auto;
                padding: 0 20px;
            }

            /* Header Styles */
            .header {
                background: linear-gradient(135deg, var(--dark-bg) 0%, #2A2A2A 100%);
                border-bottom: 2px solid var(--primary-yellow);
                padding: 15px 0;
                position: sticky;
                top: 0;
                z-index: 100;
                box-shadow: var(--shadow);
            }

            .nav-container {
                display: flex;
                justify-content: space-between;
                align-items: center;
            }

            .logo {
                display: flex;
                align-items: center;
                gap: 10px;
                font-size: 1.8rem;
                font-weight: 700;
                color: var(--primary-yellow);
                text-decoration: none;
            }

            .logo i {
                font-size: 2rem;
                animation: pulse 2s infinite;
            }

            @keyframes pulse {
                0% { transform: scale(1); }
                50% { transform: scale(1.1); }
                100% { transform: scale(1); }
            }

            .nav-links {
                display: flex;
                gap: 30px;
                align-items: center;
            }

            .nav-links a {
                color: var(--text-light);
                text-decoration: none;
                font-weight: 500;
                transition: color 0.3s;
                position: relative;
            }

            .nav-links a:hover {
                color: var(--primary-yellow);
            }

            .nav-links a::after {
                content: '';
                position: absolute;
                bottom: -5px;
                left: 0;
                width: 0;
                height: 2px;
                background: var(--primary-yellow);
                transition: width 0.3s;
            }

            .nav-links a:hover::after {
                width: 100%;
            }

            .cart-btn {
                background: var(--primary-yellow);
                color: var(--dark-bg);
                border: none;
                padding: 10px 20px;
                border-radius: 25px;
                font-weight: 600;
                cursor: pointer;
                display: flex;
                align-items: center;
                gap: 8px;
                transition: transform 0.3s;
            }

            .cart-btn:hover {
                transform: translateY(-2px);
                box-shadow: 0 5px 15px rgba(255, 215, 0, 0.3);
            }

            /* Hero Section */
            .hero {
                padding: 60px 0;
                background: linear-gradient(rgba(0,0,0,0.8), rgba(0,0,0,0.8)), 
                            url('https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&q=80');
                background-size: cover;
                background-position: center;
                margin-bottom: 40px;
                border-radius: 0 0 30px 30px;
            }

            .hero-content {
                text-align: center;
                max-width: 700px;
                margin: 0 auto;
            }

            .hero h1 {
                font-size: 3.5rem;
                margin-bottom: 20px;
                color: var(--primary-yellow);
                text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
            }

            .hero p {
                font-size: 1.2rem;
                margin-bottom: 30px;
                color: var(--text-gray);
            }

            .search-box {
                display: flex;
                max-width: 500px;
                margin: 0 auto;
                overflow: hidden;
                border-radius: 30px;
                box-shadow: var(--shadow);
            }

            .search-box input {
                flex: 1;
                padding: 18px 25px;
                border: none;
                font-size: 1rem;
                background: var(--card-bg);
                color: var(--text-light);
            }

            .search-box input:focus {
                outline: none;
            }

            .search-btn {
                background: var(--primary-yellow);
                color: var(--dark-bg);
                border: none;
                padding: 0 30px;
                cursor: pointer;
                font-weight: 600;
                transition: background 0.3s;
            }

            .search-btn:hover {
                background: var(--dark-yellow);
            }

            /* Categories */
            .categories {
                padding: 40px 0;
            }

            .section-title {
                font-size: 2rem;
                margin-bottom: 30px;
                color: var(--primary-yellow);
                display: flex;
                align-items: center;
                gap: 10px;
            }

            .category-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 20px;
                margin-bottom: 40px;
            }

            .category-card {
                background: var(--card-bg);
                border-radius: 15px;
                overflow: hidden;
                transition: transform 0.3s;
                cursor: pointer;
                border: 1px solid transparent;
            }

            .category-card:hover {
                transform: translateY(-10px);
                border-color: var(--primary-yellow);
            }

            .category-img {
                height: 120px;
                background: var(--light-yellow);
                display: flex;
                align-items: center;
                justify-content: center;
                color: var(--dark-bg);
                font-size: 3rem;
            }

            .category-info {
                padding: 20px;
                text-align: center;
            }

            .category-info h3 {
                margin-bottom: 10px;
                color: var(--text-light);
            }

            /* Food Items */
            .food-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
                gap: 30px;
                padding: 40px 0;
            }

            .food-card {
                background: var(--card-bg);
                border-radius: 15px;
                overflow: hidden;
                transition: all 0.3s;
                position: relative;
            }

            .food-card:hover {
                transform: translateY(-5px);
                box-shadow: var(--shadow);
            }

            .food-img {
                height: 180px;
                background: var(--light-yellow);
                display: flex;
                align-items: center;
                justify-content: center;
                color: var(--dark-bg);
                font-size: 4rem;
            }

            .food-badge {
                position: absolute;
                top: 15px;
                left: 15px;
                background: var(--primary-yellow);
                color: var(--dark-bg);
                padding: 5px 15px;
                border-radius: 20px;
                font-weight: 600;
                font-size: 0.9rem;
            }

            .food-info {
                padding: 20px;
            }

            .food-header {
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 10px;
            }

            .food-title {
                font-size: 1.3rem;
                color: var(--text-light);
            }

            .food-price {
                color: var(--primary-yellow);
                font-weight: 700;
                font-size: 1.2rem;
            }

            .food-desc {
                color: var(--text-gray);
                margin-bottom: 15px;
                font-size: 0.95rem;
            }

            .add-to-cart {
                width: 100%;
                padding: 12px;
                background: var(--primary-yellow);
                color: var(--dark-bg);
                border: none;
                border-radius: 8px;
                font-weight: 600;
                cursor: pointer;
                transition: background 0.3s;
                display: flex;
                align-items: center;
                justify-content: center;
                gap: 8px;
            }

            .add-to-cart:hover {
                background: var(--dark-yellow);
            }

            /* Footer */
            .footer {
                background: var(--card-bg);
                padding: 40px 0;
                margin-top: 60px;
                border-top: 2px solid var(--primary-yellow);
            }

            .footer-content {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 40px;
            }

            .footer-section h3 {
                color: var(--primary-yellow);
                margin-bottom: 20px;
                font-size: 1.3rem;
            }

            .footer-links {
                list-style: none;
            }

            .footer-links li {
                margin-bottom: 10px;
            }

            .footer-links a {
                color: var(--text-gray);
                text-decoration: none;
                transition: color 0.3s;
            }

            .footer-links a:hover {
                color: var(--primary-yellow);
            }

            .social-icons {
                display: flex;
                gap: 15px;
                margin-top: 20px;
            }

            .social-icons a {
                display: inline-flex;
                align-items: center;
                justify-content: center;
                width: 40px;
                height: 40px;
                background: var(--dark-bg);
                color: var(--primary-yellow);
                border-radius: 50%;
                transition: all 0.3s;
            }

            .social-icons a:hover {
                background: var(--primary-yellow);
                color: var(--dark-bg);
                transform: translateY(-3px);
            }

            .copyright {
                text-align: center;
                padding-top: 40px;
                border-top: 1px solid rgba(255,255,255,0.1);
                margin-top: 40px;
                color: var(--text-gray);
                font-size: 0.9rem;
            }

            /* Responsive */
            @media (max-width: 768px) {
                .nav-links {
                    display: none;
                }
                
                .hero h1 {
                    font-size: 2.5rem;
                }
                
                .category-grid {
                    grid-template-columns: repeat(2, 1fr);
                }
            }
        </style>
    </head>
    <body>
        <!-- Header -->
        <header class="header">
            <div class="container nav-container">
                <a href="#" class="logo">
                    <i class="fas fa-bolt"></i>
                    QuickBite
                </a>
                <nav class="nav-links">
                    <a href="#"><i class="fas fa-home"></i> Home</a>
                    <a href="#categories"><i class="fas fa-utensils"></i> Categories</a>
                    <a href="#foods"><i class="fas fa-hamburger"></i> Menu</a>
                    <a href="#"><i class="fas fa-percent"></i> Offers</a>
                    <button class="cart-btn">
                        <i class="fas fa-shopping-cart"></i>
                        <span>Cart (3)</span>
                        <span class="cart-total">₹899</span>
                    </button>
                </nav>
            </div>
        </header>

        <!-- Hero Section -->
        <section class="hero">
            <div class="container hero-content">
                <h1>Craving Something Delicious?</h1>
                <p>Get your favorite food delivered in minutes. Over 1000+ restaurants to choose from!</p>
                <div class="search-box">
                    <input type="text" placeholder="Search for food or restaurants...">
                    <button class="search-btn">Search</button>
                </div>
            </div>
        </section>

        <!-- Categories Section -->
        <section id="categories" class="container categories">
            <h2 class="section-title">
                <i class="fas fa-layer-group"></i>
                Browse Categories
            </h2>
            <div class="category-grid">
                <div class="category-card">
                    <div class="category-img">
                        <i class="fas fa-pizza-slice"></i>
                    </div>
                    <div class="category-info">
                        <h3>Pizzas</h3>
                        <p>From ₹199</p>
                    </div>
                </div>
                <div class="category-card">
                    <div class="category-img">
                        <i class="fas fa-hamburger"></i>
                    </div>
                    <div class="category-info">
                        <h3>Burgers</h3>
                        <p>From ₹99</p>
                    </div>
                </div>
                <div class="category-card">
                    <div class="category-img">
                        <i class="fas fa-ice-cream"></i>
                    </div>
                    <div class="category-info">
                        <h3>Desserts</h3>
                        <p>From ₹149</p>
                    </div>
                </div>
                <div class="category-card">
                    <div class="category-img">
                        <i class="fas fa-coffee"></i>
                    </div>
                    <div class="category-info">
                        <h3>Beverages</h3>
                        <p>From ₹79</p>
                    </div>
                </div>
                <div class="category-card">
                    <div class="category-img">
                        <i class="fas fa-bread-slice"></i>
                    </div>
                    <div class="category-info">
                        <h3>Biryani</h3>
                        <p>From ₹249</p>
                    </div>
                </div>
                <div class="category-card">
                    <div class="category-img">
                        <i class="fas fa-drumstick-bite"></i>
                    </div>
                    <div class="category-info">
                        <h3>Chicken</h3>
                        <p>From ₹299</p>
                    </div>
                </div>
            </div>
        </section>

        <!-- Food Items Section -->
        <section id="foods" class="container">
            <h2 class="section-title">
                <i class="fas fa-fire"></i>
                Popular Items
            </h2>
            <div class="food-grid">
                <!-- Food Item 1 -->
                <div class="food-card">
                    <div class="food-img">
                        <i class="fas fa-pizza-slice"></i>
                    </div>
                    <div class="food-badge">BESTSELLER</div>
                    <div class="food-info">
                        <div class="food-header">
                            <h3 class="food-title">Margherita Pizza</h3>
                            <span class="food-price">₹299</span>
                        </div>
                        <p class="food-desc">Classic pizza with fresh mozzarella, tomato sauce, and basil</p>
                        <button class="add-to-cart">
                            <i class="fas fa-cart-plus"></i>
                            Add to Cart
                        </button>
                    </div>
                </div>

                <!-- Food Item 2 -->
                <div class="food-card">
                    <div class="food-img">
                        <i class="fas fa-hamburger"></i>
                    </div>
                    <div class="food-badge">NEW</div>
                    <div class="food-info">
                        <div class="food-header">
                            <h3 class="food-title">Double Cheeseburger</h3>
                            <span class="food-price">₹189</span>
                        </div>
                        <p class="food-desc">Double beef patty with cheese, lettuce, and special sauce</p>
                        <button class="add-to-cart">
                            <i class="fas fa-cart-plus"></i>
                            Add to Cart
                        </button>
                    </div>
                </div>

                <!-- Food Item 3 -->
                <div class="food-card">
                    <div class="food-img">
                        <i class="fas fa-ice-cream"></i>
                    </div>
                    <div class="food-badge">TRENDING</div>
                    <div class="food-info">
                        <div class="food-header">
                            <h3 class="food-title">Chocolate Sundae</h3>
                            <span class="food-price">₹149</span>
                        </div>
                        <p class="food-desc">Rich chocolate ice cream with nuts and chocolate syrup</p>
                        <button class="add-to-cart">
                            <i class="fas fa-cart-plus"></i>
                            Add to Cart
                        </button>
                    </div>
                </div>

                <!-- Food Item 4 -->
                <div class="food-card">
                    <div class="food-img">
                        <i class="fas fa-drumstick-bite"></i>
                    </div>
                    <div class="food-badge">SPICY</div>
                    <div class="food-info">
                        <div class="food-header">
                            <h3 class="food-title">Chicken Wings</h3>
                            <span class="food-price">₹349</span>
                        </div>
                        <p class="food-desc">Crispy chicken wings with buffalo sauce & blue cheese dip</p>
                        <button class="add-to-cart">
                            <i class="fas fa-cart-plus"></i>
                            Add to Cart
                        </button>
                    </div>
                </div>
            </div>
        </section>

        <!-- Footer -->
        <footer class="footer">
            <div class="container">
                <div class="footer-content">
                    <div class="footer-section">
                        <h3>QuickBite</h3>
                        <p>Delivering happiness to your doorstep. Order your favorite food from the best restaurants in town.</p>
                        <div class="social-icons">
                            <a href="#"><i class="fab fa-facebook-f"></i></a>
                            <a href="#"><i class="fab fa-twitter"></i></a>
                            <a href="#"><i class="fab fa-instagram"></i></a>
                            <a href="#"><i class="fab fa-linkedin-in"></i></a>
                        </div>
                    </div>
                    <div class="footer-section">
                        <h3>Quick Links</h3>
                        <ul class="footer-links">
                            <li><a href="#">About Us</a></li>
                            <li><a href="#">Contact Us</a></li>
                            <li><a href="#">Careers</a></li>
                            <li><a href="#">Privacy Policy</a></li>
                            <li><a href="#">Terms & Conditions</a></li>
                        </ul>
                    </div>
                    <div class="footer-section">
                        <h3>Contact Info</h3>
                        <ul class="footer-links">
                            <li><i class="fas fa-map-marker-alt"></i> 123 Food Street, City</li>
                            <li><i class="fas fa-phone"></i> +91 9876543210</li>
                            <li><i class="fas fa-envelope"></i> support@quickbite.com</li>
                            <li><i class="fas fa-clock"></i> 24/7 Delivery</li>
                        </ul>
                    </div>
                </div>
                <div class="copyright">
                    <p>© 2024 QuickBite. All rights reserved. | Made with <i class="fas fa-heart" style="color: #ff4757;"></i> for food lovers</p>
                </div>
            </div>
        </footer>

        <script>
            // Add to Cart functionality
            document.querySelectorAll('.add-to-cart').forEach(button => {
                button.addEventListener('click', function() {
                    const foodCard = this.closest('.food-card');
                    const foodName = foodCard.querySelector('.food-title').textContent;
                    const foodPrice = foodCard.querySelector('.food-price').textContent;
                    
                    // Create notification
                    const notification = document.createElement('div');
                    notification.style.cssText = `
                        position: fixed;
                        top: 20px;
                        right: 20px;
                        background: linear-gradient(135deg, #FFD700, #FFC107);
                        color: #1A1A1A;
                        padding: 15px 25px;
                        border-radius: 10px;
                        box-shadow: 0 5px 15px rgba(0,0,0,0.3);
                        z-index: 1000;
                        font-weight: 600;
                        animation: slideIn 0.3s ease;
                    `;
                    notification.innerHTML = `
                        <i class="fas fa-check-circle"></i> Added ${foodName} to cart!
                    `;
                    
                    document.body.appendChild(notification);
                    
                    // Remove notification after 3 seconds
                    setTimeout(() => {
                        notification.style.animation = 'slideOut 0.3s ease';
                        setTimeout(() => notification.remove(), 300);
                    }, 3000);
                });
            });

            // Search functionality
            document.querySelector('.search-btn').addEventListener('click', function() {
                const searchTerm = document.querySelector('.search-box input').value;
                if (searchTerm.trim()) {
                    alert(`Searching for: "${searchTerm}"`);
                }
            });

            // Add CSS animations
            const style = document.createElement('style');
            style.textContent = `
                @keyframes slideIn {
                    from { transform: translateX(100%); opacity: 0; }
                    to { transform: translateX(0); opacity: 1; }
                }
                @keyframes slideOut {
                    from { transform: translateX(0); opacity: 1; }
                    to { transform: translateX(100%); opacity: 0; }
                }
            `;
            document.head.appendChild(style);
        </script>
    </body>
    </html>
    """

@app.route('/health')
def health():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Health Check</title>
        <style>
            body {
                font-family: 'Segoe UI', system-ui, sans-serif;
                background: linear-gradient(135deg, #1A1A1A, #2D2D2D);
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }
            .status {
                background: #2D2D2D;
                padding: 50px 60px;
                border-radius: 20px;
                text-align: center;
                box-shadow: 0 15px 35px rgba(255, 215, 0, 0.2);
                border: 2px solid #FFD700;
                max-width: 500px;
                color: white;
            }
            .status h2 {
                color: #FFD700;
                margin-bottom: 20px;
                font-size: 2.5rem;
                display: flex;
                align-items: center;
                justify-content: center;
                gap: 15px;
            }
            .status p {
                color: #E0E0E0;
                font-size: 1.2rem;
                margin-bottom: 30px;
            }
            .status-info {
                background: rgba(255, 215, 0, 0.1);
                padding: 20px;
                border-radius: 10px;
                text-align: left;
                margin-top: 20px;
            }
            .status-info p {
                margin: 10px 0;
                font-size: 1rem;
            }
            .icon {
                font-size: 3rem;
                color: #00FF00;
                margin-bottom: 20px;
                animation: pulse 2s infinite;
            }
            @keyframes pulse {
                0% { transform: scale(1); }
                50% { transform: scale(1.1); }
                100% { transform: scale(1); }
            }
        </style>
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    </head>
    <body>
        <div class="status">
            <div class="icon">
                <i class="fas fa-heartbeat"></i>
            </div>
            <h2><i class="fas fa-check-circle"></i> System Healthy</h2>
            <p>Food ordering service is operational</p>
            <div class="status-info">
                <p><i class="fas fa-server" style="color: #FFD700;"></i> Server Status: <strong style="color: #00FF00;">Running</strong></p>
                <p><i class="fas fa-bolt" style="color: #FFD700;"></i> Response Time: <strong>48ms</strong></p>
                <p><i class="fas fa-clock" style="color: #FFD700;"></i> Uptime: <strong>99.9%</strong></p>
                <p><i class="fas fa-shopping-cart" style="color: #FFD700;"></i> Orders Processed: <strong>1,248 today</strong></p>
            </div>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)