from flask import Flask
app = Flask(__name__)

@app.route("/")
def accueil():
    return "L'application tourne dans un conteneur !"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
