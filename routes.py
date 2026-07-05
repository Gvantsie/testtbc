from flask_login import login_user, logout_user, login_required
from sqlalchemy.testing.util import round_decimal

from ext import app, db
from flask import render_template, redirect, flash, url_for
import os
from forms import RegisterForm, ProductForm, CommentForm, LoginForm
from models import Product, Comment, User

role = "Guest"


# Read
@app.route("/")
def home():
    products = Product.query.all()
    # products = Product.query.filter(Product.price < 100).all()
    return render_template("main.html", products=products, role=role)


@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter(form.username.data == User.username).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            flash("მომხმარებელმა წარმატებით გაიარა ავტორიზაცია!", "success")
            return redirect("/")
        else:
            flash("მოხდა შეცდომა", "danger")
    return render_template("login.html", form=form)


@app.route("/logout")
def logout():
    logout_user()
    flash("თქვენ დალოგაუთდით!", "danger")
    return redirect("/")


@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        new_user = User(username=form.username.data, password=form.password.data)

        db.session.add(new_user)
        db.session.commit()
        flash("მომხმარებელი წარმატებით დარეგისტრირდა!", "info")
        return redirect("/login")

    return render_template("register.html", form=form)


@app.route("/product/<int:prod_id>", methods=["GET", "POST"])
def product(prod_id):
    product = Product.query.get(prod_id)

    form = CommentForm()
    if form.validate_on_submit():
        new_comment = Comment(text=form.text.data, rating=form.rating.data, product_id=prod_id)

        db.session.add(new_comment)
        db.session.commit()
        flash("კომენტარი დაწერილია!", "info")

        return redirect(url_for("product", prod_id=product.id))

    comments = Comment.query.filter(Comment.product_id == product.id).all()

    return render_template("product.html", product=product, form=form, comments=comments)


@app.route("/profile/<int:profile_id>")
def profile(profile_id):
    pass
    return render_template("profile.html")


@app.route("/about_us")
def about_us():
    return render_template("about_us.html")


# CRUD Create Read Update Delete
# Create
@app.route("/create_product", methods=["GET", "POST"])
@login_required
def create_product():
    form = ProductForm()
    if form.validate_on_submit():
        new_product = Product(name=form.name.data, price=form.price.data)

        if form.img.data:
            image = form.img.data
            img_location = os.path.join(app.root_path, "static", "images", image.filename)
            print(img_location)
            image.save(img_location)

            new_product.image = image.filename

        db.session.add(new_product)
        db.session.commit()

    return render_template("create_product.html", form=form, role=role)


# Delete
@app.route("/delete_product/<int:product_id>")
def delete_product(product_id):
    product = Product.query.get(product_id)

    db.session.delete(product)
    db.session.commit()

    return redirect("/")


# Update
@app.route("/update_product/<int:product_id>", methods=["GET", "POST"])
def update_product(product_id):
    product = Product.query.get(product_id)
    form = ProductForm(name=product.name, price=product.price)
    if form.validate_on_submit():
        product.name = form.name.data
        product.price = form.price.data

        db.session.commit()

        flash("თქვენ წარმატებით შეცვალეთ პროდუქტის მახასიათებლები", "info")
        return redirect("/")

    return render_template("create_product.html", form=form)
