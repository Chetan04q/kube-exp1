from flask import Flask
app = Flask(__name__)

@app.route("/")
def hello():
    return "GitOps Experiment 1 – ArgoCD Working!"

app.run(host="0.0.0.0", port=3000)
