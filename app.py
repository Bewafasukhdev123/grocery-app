print("sukhdev kumar")
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h2>Grocery Order</h2>
    <form action="/order" method="post">
        Name: <input type="text" name="name"><br><br>
        Item: <input type="text" name="item"><br><br>
        Quantity: <input type="number" name="qty"><br><br>
        <button type="submit">Order</button>
    </form>
    '''

@app.route('/order', methods=['POST'])
def order():
    name = request.form['name']
    item = request.form['item']
    qty = request.form['qty']

    return f"Order Confirmed: {name} ordered {qty} {item}"

import os 
app.run(host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000)))

orders = []

@app.route('/order', methods=['POST'])
def order():
    name = request.form['name']
    item = request.form['item']
    qty = int(request.form['qty'])

    orders.append({
        "name": name,
        "item": item,
        "qty": qty
    })

    return f"Order saved: {name} ordered {qty} {item}"
