from flask import Flask , render_template
# import os

app = Flask(__name__)

# picFolder = os.path.join("static")
# app.config["UPLOAD_FOLDER"] = picFolder

@app.route("/")
def first():
    # pic = os.path.join(app.config["UPLOAD_FOLDER"], "Profile.jpg")
    # return render_template("home.html", user_image = pic)
    return render_template("index.html")

# @app.route("/second")
# def second():
#     return render_template("second.html")

if __name__ == "__main__" :
    app.run(debug=True)