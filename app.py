from flask import Flask
from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase

app = Flask(__name__)

app.config["SECRET_KEY"] = "your_secret_key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"

# set optional bootswatch theme
app.config["FLASK_ADMIN_SWATCH"] = "cerulean"


# Flask and Flask-SQLAlchemy initialization here
class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)
db.init_app(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)


class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    user = db.relationship("User", backref=db.backref("posts", lazy=True))


with app.app_context():
    db.create_all()


class PostView(ModelView):
    column_list = ("id", "title", "user.username")
    form_columns = ("title", "user")


admin = Admin(app, name="microblog", template_mode="bootstrap3")

# Add administrative views here
admin.add_view(ModelView(User, db.session))
admin.add_view(PostView(Post, db.session))

if __name__ == "__main__":
    app.run(debug=True, reload=True)
