from flask import Flask
from routes import task_routes

def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = "secret"
    
    app.register_blueprint(task_routes)

    @app.route("/health")
    def health():
        return {"status": "healthy"}

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)


    from flask import Blueprint, request, jsonify

task_routes = Blueprint("tasks", __name__)

tasks = []

@task_routes.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)

@task_routes.route("/tasks", methods=["POST"])
def create_task():
    data = request.json
    tasks.append(data)
    return jsonify({"message": "Task added"}), 201

@task_routes.route("/tasks/<int:index>", methods=["DELETE"])
def delete_task(index):
    if index < len(tasks):
        tasks.pop(index)
        return jsonify({"message": "Task deleted"})
    return jsonify({"error": "Task not found"}), 404