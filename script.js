window.onload = function () {
    loadProducts();
};

function loadProducts() {

    fetch("/api/products")
        .then(response => response.json())
        .then(data => {

            let table = document.getElementById("productTable");

            table.innerHTML = "";

            data.forEach(product => {

                table.innerHTML += `
                    <tr>
                        <td>${product.id}</td>
                        <td>${product.name}</td>
                        <td>${product.category}</td>
                        <td>${product.quantity}</td>
                        <td>${product.price}</td>

                        <td>
                            <button
                                class="btn btn-warning btn-sm"
                                onclick="updateProduct(${product.id})">

                                Update
                            </button>

                            <button
                                class="btn btn-danger btn-sm"
                                onclick="deleteProduct(${product.id})">

                                Delete
                            </button>
                        </td>
                    </tr>
                `;
            });

        });
}


// Add Product
function addProduct() {

    let product = {

        name: document.getElementById("name").value,

        category: document.getElementById("category").value,

        quantity: document.getElementById("quantity").value,

        price: document.getElementById("price").value
    };

    fetch("/api/products", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify(product)

    })

    .then(response => response.json())

    .then(data => {

        alert(data.message);

        loadProducts();

        location.reload();

    });

}


// Delete Product
function deleteProduct(id) {

    if (!confirm("Delete this product?")) {
        return;
    }

    fetch(`/api/product/${id}`, {

        method: "DELETE"

    })

    .then(response => response.json())

    .then(data => {

        alert(data.message);

        loadProducts();

    });

}


// Update Product
function updateProduct(id) {

    let name = prompt("Enter Product Name");

    let category = prompt("Enter Category");

    let quantity = prompt("Enter Quantity");

    let price = prompt("Enter Price");

    fetch(`/api/product/${id}`, {

        method: "PUT",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            name: name,

            category: category,

            quantity: quantity,

            price: price

        })

    })

    .then(response => response.json())

    .then(data => {

        alert(data.message);

        loadProducts();

    });

}


// Search Product
document.addEventListener("DOMContentLoaded", () => {

    let searchBox = document.getElementById("search");

    if (searchBox) {

        searchBox.addEventListener("keyup", function () {

            let keyword = this.value;
            console.log(keyword);


            fetch(`/api/search?q=${keyword}`)

                .then(response => response.json())

                .then(data => {
                    console.log(data)

                    let table =
                        document.getElementById("productTable");

                    table.innerHTML = "";

                    data.forEach(product => {

                        table.innerHTML += `
                            <tr>
                                <td>${product.id}</td>
                                <td>${product.name}</td>
                                <td>${product.category}</td>
                                <td>${product.quantity}</td>
                                <td>${product.price}</td>

                                <td>
                                    <button
                                      class="btn btn-warning btn-sm"
                                      onclick="updateProduct(${product.id})">

                                      Update
                                    </button>

                                    <button
                                      class="btn btn-danger btn-sm"
                                      onclick="deleteProduct(${product.id})">

                                      Delete
                                    </button>
                                </td>
                            </tr>
                        `;
                    });

                });

        });

    }

});