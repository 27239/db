<<<<<<< HEAD
from flask import Flask, request, redirect, render_template, jsonify
from flask_pymongo import PyMongo
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager, create_access_token
from flask_cors import CORS

app = Flask(__name__)

# Config
app.config["MONGO_URI"] = "mongodb://localhost:27017/register"
app.config["JWT_SECRET_KEY"] = "supersecretkey"

mongo = PyMongo(app)
bcrypt = Bcrypt(app)
jwt = JWTManager(app)
CORS(app)

# Routes for rendering
@app.route("/")
def home():
    return render_template("register.html")

@app.route("/login-page")
def login_page():
    return render_template("login.html")

# Register user
@app.route("/register", methods=["POST"])
def register():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    if mongo.db.users.find_one({"email": email}):
        return jsonify({"error": "User already exists"}), 400

    hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")
    mongo.db.users.insert_one({"email": email, "password": hashed_password})

    return jsonify({"message": "User registered successfully!"})

# Login user
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    user = mongo.db.users.find_one({"email": email})
    if not user:
        return jsonify({"error": "User not found"}), 400

    if not bcrypt.check_password_hash(user["password"], password):
        return jsonify({"error": "Invalid password"}), 400

    # Create JWT token
    access_token = create_access_token(identity=str(user["_id"]))

    # Redirect to Server 2 with token in URL
    server2_url = f"http://192.168.29.118:5000/index.html?token={access_token}"
    return redirect(server2_url)  # ✅ This performs an actual browser redirect

if __name__ == "__main__":
    app.run(debug=True)
=======
from flask import Flask, request, send_from_directory, render_template
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'C:/flask_upload'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        files = request.files.getlist('files')
        for file in files:
            if file and file.filename:
                relative_path = file.filename  # This includes subfolder info
                save_path = os.path.join(app.config['UPLOAD_FOLDER'], relative_path)
                os.makedirs(os.path.dirname(save_path), exist_ok=True)
                file.save(save_path)

    files = []
    for root, dirs, filenames in os.walk(app.config['UPLOAD_FOLDER']):
        for filename in filenames:
            rel_path = os.path.relpath(os.path.join(root, filename), app.config['UPLOAD_FOLDER'])
            files.append(rel_path)

    return render_template('index.html', files=files)

@app.route('/uploads/<path:filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
>>>>>>> d6efc43745d2e8ba294bfc8f5f93e460e50fe73b
