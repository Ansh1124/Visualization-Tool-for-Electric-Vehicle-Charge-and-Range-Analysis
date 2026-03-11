import utils.net
import utils.clients
import utils.http_session
import utils.transport
import utils.session
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)