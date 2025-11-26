from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Fake database
users = {"admin": "123"}
posts = []


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        content = request.form["content"]
        posts.append(content)
        return redirect("/")
    return render_template("home.html", posts=posts)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        uname = request.form["username"]
        pwd = request.form["password"]

        if uname in users and users[uname] == pwd:
            return redirect("/")
        else:
            return "Invalid Login"

    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)
