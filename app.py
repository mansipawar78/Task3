from flask import Flask, request, jsonify, render_template
from models.post_model import add_post, get_all_posts
from scheduler import start_scheduler

app = Flask(__name__)
start_scheduler()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/history")
def history():
    posts = get_all_posts()
    return render_template("history.html", posts=posts)

@app.route("/schedule", methods=["POST"])
def schedule_post():
    platform = request.form.get("platform")
    content = request.form.get("content")
    scheduled_time = request.form.get("scheduled_time")
    add_post(platform, content, scheduled_time)
    return jsonify({"status": "success", "message": "Post scheduled"})

if __name__ == "__main__":
    app.run(debug=True)
