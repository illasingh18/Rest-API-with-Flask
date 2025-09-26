from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory "database"
users = {}
user_id_counter = 1

# ------------------- ROUTES -------------------

@app.route("/")
def home():
    return "Welcome to Flask REST API! use /users endpoint."

# GET all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200


# GET a single user by ID
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if user:
        return jsonify(user), 200
    return jsonify({"error": "User not found"}), 404


# POST - Create a new user
@app.route('/users', methods=['POST'])
def create_user():
    global user_id_counter

    data = request.get_json()

    # Validation
    if not data:
        return jsonify({"error": "No input provided"}), 400

    name = data.get("name")
    email = data.get("email")

    if not name or not email:
        return jsonify({"error": "Name and Email are required"}), 400

    users[user_id_counter] = {
        "name": name,
        "email": email
    }

    response = {
        "id": user_id_counter,
        "name": name,
        "email": email,
        "message": "User created successfully"
    }

    user_id_counter += 1
    return jsonify(response), 201


# PUT - Update existing user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()

    if not data:
        return jsonify({"error": "No input provided"}), 400

    user = users.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    name = data.get("name")
    email = data.get("email")

    # Optional update
    if name:
        user["name"] = name
    if email:
        user["email"] = email

    return jsonify({"message": "User updated successfully", "user": user}), 200


# DELETE - Remove user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id in users:
        del users[user_id]
        return jsonify({"message": "User deleted successfully"}), 200
    return jsonify({"error": "User not found"}), 404


# ------------------- RUN APP -------------------
if __name__ == '__main__':
    app.run(debug=True)
