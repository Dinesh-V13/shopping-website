from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from model import db, User, Product, CartItem
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'  # Change to a secure key
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///shopease.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Create database and add sample data
with app.app_context():
    db.create_all()
    if not Product.query.first():
        db.session.add_all([
            Product(name='Wireless Headphones', price=99.99, image_url='https://via.placeholder.com/250x200?text=Product+1', description='High-quality sound.'),
            Product(name='Smartphone Case', price=19.99, image_url='https://via.placeholder.com/250x200?text=Product+2', description='Protective case.'),
            Product(name='Laptop Stand', price=49.99, image_url='https://via.placeholder.com/250x200?text=Product+3', description='Ergonomic stand.'),
            Product(name='Bluetooth Speaker', price=79.99, image_url='https://via.placeholder.com/250x200?text=Product+4', description='Portable speaker.')
        ])
        db.session.commit()

@app.route('/')
def index():
    products = Product.query.all()
    return render_template('index.html', products=products)

@app.route('/products')
def products():
    query = request.args.get('q', '').lower()
    all_products = Product.query.all()
    if query:
        products = [p for p in all_products if query in p.name.lower() or query in p.description.lower()]
    else:
        products = all_products
    return render_template('products.html', products=products)

@app.route('/add_to_cart/<int:product_id>', methods=['POST'])
@login_required
def add_to_cart(product_id):
    cart_item = CartItem.query.filter_by(user_id=current_user.id, product_id=product_id).first()
    if cart_item:
        cart_item.quantity += 1
    else:
        new_item = CartItem(user_id=current_user.id, product_id=product_id)
        db.session.add(new_item)
    db.session.commit()
    flash('Item added to cart!')
    return redirect(url_for('index'))

@app.route('/cart')
@login_required
def cart():
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    total = sum(item.product.price * item.quantity for item in cart_items)
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/remove_from_cart/<int:item_id>')
@login_required
def remove_from_cart(item_id):
    item = CartItem.query.get(item_id)
    if item and item.user_id == current_user.id:
        db.session.delete(item)
        db.session.commit()
        flash('Item removed from cart!')
    return redirect(url_for('cart'))

@app.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    if request.method == 'POST':
        # Simulate payment processing (integrate with Stripe/PayPal in production)
        CartItem.query.filter_by(user_id=current_user.id).delete()
        db.session.commit()
        flash('Order placed successfully!')
        return redirect(url_for('index'))
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    total = sum(item.product.price * item.quantity for item in cart_items)
    return render_template('checkout.html', cart_items=cart_items, total=total)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user and user.check_password(request.form['password']):
            login_user(user)
            return redirect(url_for('index'))
        flash('Invalid credentials.')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        user = User(username=request.form['username'], email=request.form['email'])
        user.set_password(request.form['password'])
        db.session.add(user)
        db.session.commit()
        flash('Account created! Please log in.')
        return redirect(url_for('login'))
    return render_template('register.html')  # You'll need to create this template

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)