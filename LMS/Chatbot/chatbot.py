from flask import Flask, request, jsonify,render_template
    

app = Flask(__name__)

# Predefined questions and responses
responses = {
    "what courses are available":
        "The available courses are Unit 1: IT Systems, Unit 2: Database Design, Unit 4: Programming, Unit 5: Data Modelling and Unit 9: IT Project Management.",

    "how long is the course":
        "The BTEC course duration is two years.",

    "how can i apply":
        "You can apply for admission through the college admission process.",

    "Where can i find course materials":
        "Course materials can be found in the relevant course section of the LMS.",

    "how can i contact support":
        "You can contact the college support team for further assistance.",

    "what is an lms":
        "LMS stands for Learning Management System. It is used to provide learning materials, course information, assessments and other educational resources.",

    "where can I find my assignments":
        "You can find your assignments inside the relevant course section of the LMS."
}

@app.route("/")
def home():
    return render_template("chatbot.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    user_message = data.get("message", "").lower()

    response = responses.get(
        user_message,
        "Sorry, I don't understand that question."
    )

    return jsonify({"response": response})


@app.route("/questions", methods=["GET"])
def questions():

    return jsonify({
        "questions": list(responses.keys())
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)