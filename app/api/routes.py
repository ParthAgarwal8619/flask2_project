from flask import Blueprint, request
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from ..models import User,Blog
from ..extensions import db



api = Blueprint("api", __name__)


@api.route("/login", methods=["POST"])
def api_login():
    data = request.get_json()
    user = User.query.filter_by(username=data["username"]).first()

    if user and user.check_password(data["password"]):
        token = create_access_token(identity=user.id)
        return {"access_token": token}

    return {"msg": "Invalid credentials"}, 401


@api.route("/blog", methods=["POST"])
@jwt_required()
def create_blog():
    user_id = get_jwt_identity()
    data = request.get_json()

    blog = Blog(
        title=data["title"],
        content=data["content"],
        user_id=user_id
    )

    db.session.add(blog)
    db.session.commit()

    return {"msg": "Blog created"}


@api.route("/blogs")
def get_blogs():
    blogs = Blog.query.all()
    return [
        {
            "id": b.id,
            "title": b.title,
            "content": b.content
        }
        for b in blogs
    ]


@api.route("/admin")
@jwt_required()
def admin_only():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    if user.role != "admin":
        return {"msg": "Access denied"}, 403

    return {"msg": "Welcome Admin"}
