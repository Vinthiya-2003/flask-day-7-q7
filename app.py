from flask import Flask, request
from flask_restful import Resource, Api
import re

app = Flask(__name__)
api = Api(app)

# In-memory storage
feedback_store = []

# Helper: Validate email
def is_valid_email(email):
    # Simple regex for validation
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

class Feedback(Resource):
    def post(self):
        data = request.get_json()

        # Validation
        name = data.get("name")
        email = data.get("email")
        message = data.get("message")

        if not name or not email or not message:
            return {"error": "All fields (name, email, message) are required"}, 400

        if not is_valid_email(email):
            return {"error": "Invalid email format"}, 400

        # Store feedback
        feedback = {
            "id": len(feedback_store) + 1,
            "name": name,
            "email": email,
            "message": message
        }
        feedback_store.append(feedback)

        return {"message": f"Thank you {name}, your feedback has been received!"}, 201

    def get(self):
        return {"feedbacks": feedback_store}, 200


api.add_resource(Feedback, "/feedback")

if __name__ == "__main__":
    app.run(debug=True)
