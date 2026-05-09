from flask import Flask, render_template_string

app = Flask(__name__)

html = """

<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Python E-Commerce Website</title>

<style>

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:Arial;
}

body{
    background:#f5f5f5;
}

header{
    background:linear-gradient(45deg,#0f2027,#203a43,#2c5364);
    color:white;
    text-align:center;
    padding:25px;
    animation:slide 1s;
}

@keyframes slide{
    from{
        transform:translateY(-100px);
    }
    to{
        transform:translateY(0);
    }
}

.container{
    width:90%;
    margin:auto;
    padding:20px;
}

.page{
    display:none;
    animation:fade 1s;
}

.active{
    display:block;
}

@keyframes fade{
    from{opacity:0;}
    to{opacity:1;}
}

.products{
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(250px,1fr));
    gap:20px;
}

.card{
    background:white;
    border-radius:15px;
    overflow:hidden;
    box-shadow:0 5px 15px rgba(0,0,0,0.2);
    transition:0.4s;
}

.card:hover{
    transform:scale(1.05);
}

.card img{
    width:100%;
    height:220px;
    object-fit:cover;
}

.card-content{
    padding:15px;
}

.price{
    color:green;
    font-size:22px;
    margin:10px 0;
}

button{
    background:#203a43;
    color:white;
    border:none;
    padding:10px 20px;
    border-radius:10px;
    cursor:pointer;
    transition:0.3s;
}

button:hover{
    background:#0f2027;
}

.nav{
    margin-top:30px;
    display:flex;
    justify-content:space-between;
}

.about{
    background:white;
    padding:30px;
    border-radius:15px;
    box-shadow:0 5px 15px rgba(0,0,0,0.2);
}

footer{
    margin-top:30px;
    background:#203a43;
    color:white;
    text-align:center;
    padding:20px;
}

</style>
</head>

<body>

<header>
    <h1>Python E-Commerce Website</h1>
    <p>Animated Shopping Website</p>
</header>

<div class="container">

    <!-- PAGE 1 -->
    <div class="page active" id="page1">

        <h2>Electronics</h2><br>

        <div class="products">

            <div class="card">
                <img src="https://images.unsplash.com/photo-1511707171634-5f897ff02aa9">
                <div class="card-content">
                    <h3>Smart Phone</h3>
                    <p class="price">$500</p>
                    <button onclick="showPrice('Smart Phone','$500')">
                        View Price
                    </button>
                </div>
            </div>

            <div class="card">
                <img src="https://images.unsplash.com/photo-1517336714739-489689fd1ca8">
                <div class="card-content">
                    <h3>Laptop</h3>
                    <p class="price">$900</p>
                    <button onclick="showPrice('Laptop','$900')">
                        View Price
                    </button>
                </div>
            </div>

        </div>
    </div>

    <!-- PAGE 2 -->
    <div class="page" id="page2">

        <h2>Fashion</h2><br>

        <div class="products">

            <div class="card">
                <img src="https://images.unsplash.com/photo-1521572163474-6864f9cf17ab">
                <div class="card-content">
                    <h3>T-Shirt</h3>
                    <p class="price">$40</p>
                    <button onclick="showPrice('T-Shirt','$40')">
                        View Price
                    </button>
                </div>
            </div>

            <div class="card">
                <img src="https://images.unsplash.com/photo-1542291026-7eec264c27ff">
                <div class="card-content">
                    <h3>Shoes</h3>
                    <p class="price">$120</p>
                    <button onclick="showPrice('Shoes','$120')">
                        View Price
                    </button>
                </div>
            </div>

        </div>
    </div>

    <!-- PAGE 3 -->
    <div class="page" id="page3">

        <h2>Home Accessories</h2><br>

        <div class="products">

            <div class="card">
                <img src="https://images.unsplash.com/photo-1505693416388-ac5ce068fe85">
                <div class="card-content">
                    <h3>Sofa</h3>
                    <p class="price">$700</p>
                    <button onclick="showPrice('Sofa','$700')">
                        View Price
                    </button>
                </div>
            </div>

            <div class="card">
                <img src="https://images.unsplash.com/photo-1519710164239-da123dc03ef4">
                <div class="card-content">
                    <h3>Chair</h3>
                    <p class="price">$150</p>
                    <button onclick="showPrice('Chair','$150')">
                        View Price
                    </button>
                </div>
            </div>

        </div>
    </div>

    <!-- PAGE 4 -->
    <div class="page" id="page4">

        <div class="about">

            <h2>About Our Store</h2><br>

            <p>
                Welcome to our Python E-Commerce Website.
                Buy electronics, fashion and furniture products.
            </p>

            <br>

            <p>
                ✔ 4 Pages<br>
                ✔ Animation<br>
                ✔ Next Previous Button<br>
                ✔ Product Price Page<br>
                ✔ Responsive Website
            </p>

        </div>

    </div>

    <!-- PRICE PAGE -->
    <div class="page" id="pricePage">

        <div class="about">

            <h2 id="productName"></h2>
            <br>
            <h1 id="productPrice" style="color:green;"></h1>

            <br>

            <p>
                Product detailed price page.
            </p>

        </div>

    </div>

    <!-- BUTTONS -->
    <div class="nav">

        <button onclick="prevPage()">Previous</button>
        <button onclick="nextPage()">Next</button>

    </div>

</div>

<footer>
    <p>© 2026 Python E-Commerce Website</p>
</footer>

<script>

let currentPage = 1;
let totalPages = 4;

function showPage(page){

    document.querySelectorAll('.page').forEach(p=>{
        p.classList.remove('active');
    });

    document.getElementById('page'+page).classList.add('active');
}

function nextPage(){

    if(currentPage < totalPages){
        currentPage++;
        showPage(currentPage);
    }
}

function prevPage(){

    if(currentPage > 1){
        currentPage--;
        showPage(currentPage);
    }
}

function showPrice(name,price){

    document.querySelectorAll('.page').forEach(p=>{
        p.classList.remove('active');
    });

    document.getElementById('pricePage').classList.add('active');

    document.getElementById('productName').innerHTML = name;
    document.getElementById('productPrice').innerHTML = price;
}

</script>

</body>
</html>

"""

@app.route("/")
def home():
    return render_template_string(html)

if __name__ == "__main__":
    app.run(debug=True)