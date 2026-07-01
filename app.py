import os
from flask import (
    Flask,
    render_template,
    send_from_directory,
    request,
    redirect,
    url_for,
)

app = Flask(__name__, static_folder="assets", static_url_path="/assets")

app.config["UPLOAD_FOLDER"] = os.path.join(app.root_path, "media")
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024


@app.route("/")
def home():
    username = "Jack"
    age = 30
    favorite_color = ["red", "green", "blue"]

    return render_template("index.html", name=username, age=age, colors=favorite_color)


@app.route("/about/")
def about():
    return "This is the about page!"


@app.route("/contact/")
def contact():
    return "This is the contact page!"


@app.route("/media/<filename>")
def media_file(filename):
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)


@app.route("/upload", methods=["GET", "POST"])
def upload_file():
    if request.method == "POST":
        file = request.files["file"]
        if file:
            file.save(os.path.join(app.config["UPLOAD_FOLDER"], file.filename))
            return redirect(url_for("media_file", filename=file.filename))

    return """
    <form method="post" enctype="multipart/form-data">
        <input type="file" name="file">
        <input type="submit" value="Upload">
    </form>
    """
