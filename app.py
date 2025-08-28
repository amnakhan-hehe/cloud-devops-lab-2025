from flask import Flask, request, jsonify
from models import db, Todo
import config

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = config.SQLALCHEMY_DATABASE_URI
db.init_app(app)

@app.route("/")
def home():
    return {"message": "Flask + PostgreSQL DevOps Demo"}

@app.route("/todos", methods=["GET"])
def get_todos():
    todos = Todo.query.all()
    return jsonify([{"id": t.id, "task": t.task} for t in todos])

@app.route("/todos", methods=["POST"])
def add_todo():
    data = request.json
    new_todo = Todo(task=data["task"])
    db.session.add(new_todo)
    db.session.commit()
    return {"message": "Todo added successfully!"}, 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
