from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField,IntegerField, RadioField, FloatField, DateField, SelectField, SubmitField, FileField
from wtforms.validators import DataRequired, equal_to, length

from choices import countries


class RegisterForm(FlaskForm):
    username = StringField("შეიყვანე იუზერნეიმი", validators=[DataRequired()])
    password = PasswordField("მოიფიქრე პაროლი", validators=[DataRequired(), length(min=8, max=64,
                                                                                   message="პაროლის სიგრძე უნდა იყოს 8 სიმბოლოზე მეტი და 64ზე ნაკლები")])
    repeat_password = PasswordField("გაიმეორე პაროლი", validators=[DataRequired(), equal_to("password",
                                                                                            message="პაროლები ერთმანეთს უნდა ემთხვეოდეს!")])
    submit = SubmitField("რეგისტრაცია")


class LoginForm(FlaskForm):
    username = StringField("შეიყვანე იუზერნეიმი")
    password = PasswordField("შეიყვანე პაროლი")

    login = SubmitField("ავტორიზაცია")

class ProductForm(FlaskForm):
    img = FileField("პროდუქტის ფოტო")
    name = StringField("პროდუქტის სახელი")
    price = FloatField("პროდუქტის ფასი")

    submit = SubmitField("შექმნა")


class CommentForm(FlaskForm):
    text = StringField("დაწერე კომენტარი")
    rating = IntegerField("შეფასება")

    comment = SubmitField("დაწერა")