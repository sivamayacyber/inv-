from flask import Flask
from config import SECRET_KEY

from views.auth import LoginView, LogoutView
from views.dashboard import DashboardView
from views.product import ProductAPI, SearchAPI,DeleteProduct,EditProduct,ProductsPageView,ProductDataAPI

app = Flask(__name__)
app.secret_key = SECRET_KEY
product_view=ProductAPI.as_view("products")
search_view=SearchAPI.as_view("search")

app.add_url_rule("/products",view_func=product_view,methods=['GET','POST'])


app.add_url_rule(
    "/",
    view_func=LoginView.as_view("login")
)

app.add_url_rule(
    "/logout",
    view_func=LogoutView.as_view("logout")
)

app.add_url_rule(
    "/dashboard",
    view_func=DashboardView.as_view("dashboard")
)

app.add_url_rule(
    "/api/products",
    view_func=ProductAPI.as_view("products_api")

)
app.add_url_rule(
    "/api/search",
    view_func=SearchAPI.as_view("search")
)
app.add_url_rule(
    "/delete/<int:id>",
    view_func=DeleteProduct.as_view("delete_product")
)
app.add_url_rule(
    "/edit/<int:id>",
    view_func=EditProduct.as_view("edit")
)
app.add_url_rule(
    "/api/products/<int:id>",
    view_func=ProductDataAPI.as_view("product_detail")
    
)
if __name__ == "__main__":
    app.run(debug=True)