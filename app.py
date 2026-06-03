from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    print("this fxn is being called ")
    return {
        "message": "Hello World from Azure App Service"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)