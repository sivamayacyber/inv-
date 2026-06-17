from flask import *
from flask.views import MethodView
from database import get_db

class ProductAPI(MethodView):
    

    def get(self):

        conn = get_db()

        products = conn.execute(
            "SELECT * FROM products ORDER BY id DESC"
        ).fetchall()

        conn.close()

        return render_template("products.html",products=products)

    def post(self):

        data = request.get_json()

        conn = get_db()

        conn.execute(
            """
            INSERT INTO products
            (name,category,quantity,price)
            VALUES (?,?,?,?)
            """,
            (
                data["name"],
                data["category"],
                data["quantity"],
                data["price"]
            )
        )

        conn.commit()
        conn.close()

        return jsonify({"message":"Added"})
product_view=ProductAPI.as_view("products")
class SearchAPI(MethodView):
    def get(self):
      keyword=request.args.get("q","")
      conn=get_db()
      products=conn.execute(
        """SELECT * FROM products WHERE name LIKE ? OR category LIKE ?""",
        (
            "%"+keyword +"%",
            "%"+keyword +"%"
        )
        
       ).fetchall()
      conn.close()
      return  jsonify([dict(row)for row in products])
search_view=SearchAPI.as_view("search")
class DeleteProduct(MethodView):
    def get(self,id):
        conn=get_db()
        conn.execute(
            "DELETE FROM products WHERE id=?",(id,)
        )
        conn.commit()
        conn.close()
        return redirect("/products")
class EditProduct(MethodView):

    def get(self, id):
        conn = get_db()

        product = conn.execute(
            "SELECT * FROM products WHERE id=?",
            (id,)
        ).fetchone()

        conn.close()

        return render_template(
            "edit.html",
            product=product
        )

    def post(self, id):

        name = request.form["name"]
        category = request.form["category"]
        quantity = request.form["quantity"]
        price = request.form["price"]

        conn = get_db()

        conn.execute(
            """
            UPDATE products
            SET name=?,
                category=?,
                quantity=?,
                price=?
            WHERE id=?
            """,
            (name, category, quantity, price, id)
        )

        conn.commit()
        conn.close()

        return redirect("/products")
class ProductsPageView(MethodView):
    def get(self):
        return render_template("products.html")

class ProductDataAPI(MethodView):
    def delete(self,id):
        conn=get_db()
        conn.execute(
            """DELETE FROM productsWHERE id=?""",
               (id,)
        )
        conn.commit()
        conn.close()
        return jsonify ({"message":"Product Deleted"})