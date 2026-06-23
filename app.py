from flask import Flask, render_template , request ,redirect , url_for
from models import db , Product , Order

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///store.db'
app.config['SQLALCHMT_TRACK_MODIFCATIONS']= False


db.init_app(app)

with app.app_context():
        db.create_all()

@app.route('/products')
def products():
        all_products = Product.query.all()
        return render_template('products.html', products=all_products)


@app.route('/products/add' , methods = ['GET', 'POST'])
def add_product():
        if request.method =="POST":
                new_product = Product(
                        name = request.form['name'],
                        price = float(request.form['price']),
                        stock = int (request.form['stock'])
                ) 


                db.session.add(new_product)
                db.session.commit()
                return redirect(url_for('products'))
        return render_template('add_product.html')


# ******* Orders*******
@app.route('/orders')
def orders ():
        all_orders =  Order.query.all()
        return render_template('orders.html', orders=all_orders)

@app.route('/orders/add', methods = ['GET','POST'])
def add_orders ():
        all_products = Product.query.all()
        if request.method =="POST":
                new_order = Order(
                        customer_name = request.form['customer_name'],
                        product_id =int( request.form['product_id']),
                        quantity = int(request.form['quantity'])
                )

                db.session.add(new_order)
                db.session.commit()
                return redirect(url_for('orders'))
        return render_template('add_order.html', products=all_products)

if __name__ =='__main__':
        app.run(debug=True)


                



