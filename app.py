from flask import *
import json
from markupsafe import escape

app = Flask(__name__)
app.secret_key = 'supersecretkey'

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/order", methods=['GET','POST'])
def order():
    if request.method == 'POST':
        name = request.form.get('name')
        item = request.form.get('item')
        quantity = request.form.get('quantity')

        if not name or not item or not quantity:
            flash("please fill the details")
            return redirect(url_for('order'))

        order_data = {"name": name, "item": item, "quantity": quantity}

        # Read existing file OR create new list
        try:
            with open("order.json", 'r') as f:
                orders = json.load(f)
        except FileNotFoundError:
            orders = []

        # Add new order
        orders.append(order_data)

        # Write updated list to file
        with open("order.json", 'w') as f:
            json.dump(orders, f, indent=4)

        return render_template("success.html", order=order_data)

    return render_template("order.html")

if __name__ == "__main__":
    app.run(debug=True)
