from flask import Flask, request, jsonify

app = Flask(__name__)
tasks = [{"id": 1, "title": "demo", "done": False}]

@app.get("/")
def index():
    return "Welcome to the Tasks API. Try /api/health or /api/tasks"

@app.get("/__routes")
def routes():
    # quick route lister
    return jsonify(sorted([str(r) for r in app.url_map.iter_rules()]))

@app.get("/api/health")
def health():
    return jsonify({"ok": True})

@app.get("/api/tasks")
def list_tasks():
    return jsonify(tasks)

@app.post("/api/tasks")
def create_task():
    data = request.get_json(force=True) or {}
    new_id = tasks[-1]["id"] + 1 if tasks else 1
    t = {"id": new_id, "title": data.get("title",""), "done": bool(data.get("done", False))}
    tasks.append(t)
    return jsonify(t), 201

@app.patch("/api/tasks/<int:task_id>")
def update_task(task_id):
    data = request.get_json(force=True) or {}
    for t in tasks:
        if t["id"] == task_id:
            if "title" in data: t["title"] = data["title"]
            if "done" in data: t["done"] = bool(data["done"])
            return jsonify(t)
    return jsonify({"error": "not found"}), 404

@app.delete("/api/tasks/<int:task_id>")
def delete_task(task_id):
    global tasks
    before = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    if len(tasks) == before:
        return jsonify({"error": "not found"}), 404
    return "", 204

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5057, debug=True)

