from flask import Flask

app = Flask(__name__)

# ❌ Hardcoded secret (vulnerability)
SECRET_KEY = "supersecretpassword123"

@app.route("/")
def home():
    return f"Welcome! Secret key is {SECRET_KEY}"

if __name__ == "__main__":
    # ❌ Debug mode enabled (vulnerability)
    app.run(host="0.0.0.0", port=5000, debug=True)
