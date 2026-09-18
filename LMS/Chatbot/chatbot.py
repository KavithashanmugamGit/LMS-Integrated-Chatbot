from flask import Flask, render_template, request, jsonify

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


app = Flask(__name__)


# Training Questions

questions = [

    # Courses available
    "What courses are available?",
    "What subjects are available?",
    "Which units can I study?",
    "What units are offered?",
    "Tell me about the available courses",
    "What courses can I take?",
    "Which subjects are taught in the BTEC course?",
    "Can you tell me the available units?",

    # Course duration
    "How long is the course?",
    "What is the duration of the course?",
    "How many years is the BTEC course?",
    "How long does BTEC take?",
    "How many years do I need to complete the course?",
    "What is the length of the course?",
    "How long will I study?",
    "Is the course two years?",

    # Admission 
    "How can I apply?",
    "How do I apply for the course?",
    "Where can I apply?",
    "What is the admission process?",
    "How can I join the college?",
    "How do I register for the course?",
    "I want to apply for BTEC",
    "How can I get admission?",

    # Course materials
    "Where can I find course materials?",
    "Where are the learning materials?",
    "How can I access my course materials?",
    "Where can I find my notes?",
    "Where are my study materials?",
    "How do I access learning resources?",
    "Where are the course resources?",
    "Can I find course notes in the LMS?",

    # Support
    "How can I contact support?",
    "Who can I contact for help?",
    "I need technical support",
    "How can I get help?",
    "Where can I contact the support team?",
    "I am having a problem with the LMS",
    "Who should I contact if I have an issue?",
    "How do I contact college support?",

    # LMS information
    "What is an LMS?",
    "What does LMS mean?",
    "Explain LMS",
    "What is a learning management system?",
    "Why do we use LMS?",
    "What is LMS used for?",
    "Can you explain the LMS?",
    "What does learning management system mean?",

    # Assignments
    "Where can I find my assignments?",
    "Where are my assignments?",
    "How can I access my assignment?",
    "Where can I see my assessment?",
    "How do I find assignments in LMS?",
    "Where is my coursework?",
    "Can I see my assignments online?",
    "How can I access assessment tasks?"
]

# 2. LABELS

labels = [

    # Courses
    "courses", "courses", "courses", "courses",
    "courses", "courses", "courses", "courses",

    # Duration
    "duration", "duration", "duration", "duration",
    "duration", "duration", "duration", "duration",

    # Application
    "application", "application", "application", "application",
    "application", "application", "application", "application",

    # Materials
    "materials", "materials", "materials", "materials",
    "materials", "materials", "materials", "materials",

    # Support
    "support", "support", "support", "support",
    "support", "support", "support", "support",

    # LMS
    "lms", "lms", "lms", "lms",
    "lms", "lms", "lms", "lms",

    # Assignments
    "assignments", "assignments", "assignments", "assignments",
    "assignments", "assignments", "assignments", "assignments"
]


# Make sure every question has one label
assert len(questions) == len(labels)

# 3. SPLIT DATA INTO TRAINING AND TESTING


X_train, X_test, y_train, y_test = train_test_split(
    questions,
    labels,
    test_size=0.25,
    random_state=54,
    stratify=labels
)

# 4. CREATE MACHINE LEARNING MODEL


model = Pipeline([

    # Convert text into numerical TF-IDF features
    ("vectorizer",
     TfidfVectorizer(
         analyzer="char_wb",
         ngram_range=(3, 5),
         min_df=1
     )),

    # Linear Support Vector Machine classifier
    ("classifier", LinearSVC())

])

# 5. TRAIN THE MODEL


model.fit(X_train, y_train)

# 6. TEST MODEL ACCURACY


predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("LMS Chatbot Machine Learning Model")
print("Model Accuracy:", round(accuracy * 100, 2), "%")

# 7. RESPONSES FOR EACH INTENT

responses = {

    "courses":
        "The available courses are Unit 1: IT Systems, "
        "Unit 2: Database Design, Unit 4: Programming, "
        "Unit 5: Data Modelling and Unit 9: IT Project Management.",

    "duration":
        "The BTEC course duration is two years.",

    "application":
        "You can apply for admission through the college admission process.",

    "materials":
        "Course materials can be found in the relevant course section of the LMS.",

    "support":
        "You can contact the college support team for further assistance.",

    "lms":
        "LMS stands for Learning Management System. "
        "It is used to provide learning materials, course information, "
        "assessments and other educational resources.",

    "assignments":
        "You can find your assignments inside the relevant course section of the LMS."
}


# 8. HOME PAGE


@app.route("/")
def home():
    return render_template("chatbot.html")

# 9. CHAT API

@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data.get("message", "").strip()

    # Check empty input
    if not user_message:
        return jsonify({
            "response": "Please enter a question."
        })


    # Use machine learning model to predict intent
    predicted_intent = model.predict([user_message])[0]


    # Find response based on predicted intent
    bot_response = responses.get(
        predicted_intent,
        "Sorry, I don't understand that question."

    )

    return jsonify({
        "response": bot_response,
        "intent": predicted_intent
    })


# 10. DISPLAY SAMPLE QUESTIONS


@app.route("/questions", methods=["GET"])
def get_questions():

    sample_questions = [
        "What courses are available?",
        "How long is the course?",
        "How can I apply?",
        "Where can I find course materials?",
        "How can I contact support?",
        "What is an LMS?",
        "Where can I find my assignments?"
    ]

    return jsonify({
        "questions": sample_questions
    })


# 11. RUN FLASK APPLICATION

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )