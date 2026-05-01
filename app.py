from flask import Flask, render_template
from api.routes import skin_bp
import os

app = Flask(__name__)
app.register_blueprint(skin_bp)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    # Ensure the templates directory exists for the index.html
    os.makedirs('templates', exist_ok=True)
    app.run(debug=True, port=5000)
