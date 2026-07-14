from flask import Flask, render_template, request
import qrcode
import os
from datetime import datetime

app = Flask(__name__)

UPLOAD_FOLDER = "static/qr_codes"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.route("/", methods=["GET", "POST"])
def index():

    qr_image = None

    if request.method == "POST":

        link = request.form["link"]

        filename = datetime.now().strftime("%Y%m%d%H%M%S") + ".png"

        filepath = os.path.join(UPLOAD_FOLDER, filename)

        img = qrcode.make(link)

        img.save(filepath)

        qr_image = filepath

    return render_template("index.html", qr_image=qr_image)


if __name__ == "__main__":
    app.run(debug=True)