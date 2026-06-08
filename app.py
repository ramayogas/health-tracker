from flask import Flask, render_template, request
from routes.home import home_bp
from routes.profile import profile_bp

app = Flask(__name__)

app.register_blueprint(home_bp)
app.register_blueprint(profile_bp)


if __name__ == "__main__":
    app.run(debug=True)