# LMS- Integrated-ChatBot

This project was developed as part of Computer Science project course.
The aim of the project is to develop and integrate a machine-learning
chatbot into a Learning Management System (LMS).

The chatbot provides automated responses to common student questions
related to courses, course duration, admission, learning materials,
technical support, LMS information and assignments.

# Technologies Used

ASP.NET Core, C#, Python, Flask, Scikit-learn library, TF-IDF, Linear Support Vector Machine (SVM), HTML, CSS and JavaScript

# Methodology Used

Main application LMS is developed using ASP.NET and C# language and the Chatbot will be developed separately in same project using 
Python machine learning library Scikit-Learn and Flask which will process user questions and provide response based on the intent 
category predicted using Linear SVM classification algorithm. 

Initially the text will be converted to numerical feature vector using TF-IDF feature extraction approach
and then provide response based on predicted intent. When a user enters a question, Chatbot sends request to Flask application and returns the appropriate response
to the user. Finally, Flask provides API which connects python chatbot with LMS.


# Intents Used

The chatbot currently supports questions related to:

- Available courses
- Course duration
- Admission
- Course materials
- Technical support
- LMS information
- Assignments

# Running the Chatbot

Install the required Python packages:

pip install flask
pip install scikit-learn

Run the Flask application:

python chatbot.py

The chatbot will run locally at:

http://127.0.0.1:5000

The ASP.NET Core LMS application can then be started from Visual Studio.


T
