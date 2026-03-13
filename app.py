from flask import Flask, render_template, request
import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

app = Flask(__name__)

lemmatizer = WordNetLemmatizer()

# College enquiry responses (No JSON used)
responses = {
    "admission": "Admissions usually start in June. You can apply online through the college website or visit the admission office.",
    "courses": "Our college offers B.Tech, B.Sc, BBA, MBA, MCA and several diploma programs.",
    "fees": "The fee structure varies by course. For example B.Tech fees are approximately 80,000 per year.",
    "hostel": "Yes, hostel facilities are available for both boys and girls with mess and WiFi.",
    "library": "Our college library has more than 50,000 books along with digital resources and journals.",
    "placement": "Our placement cell works with many companies like TCS, Infosys and Wipro.",
    "location": "The college is located in the main city area and is well connected by bus and metro.",
    "contact": "You can contact the college at 9876543210 or email info@college.edu",
    "default": "Sorry, I did not understand. Please ask about admissions, courses, fees, hostel, placements or library."
}

# Keywords for NLP matching
keywords = {
    "admission": ["admission", "apply", "enroll", "join"],
    "courses": ["course", "program", "degree", "study"],
    "fees": ["fee", "fees", "cost", "payment"],
    "hostel": ["hostel", "accommodation", "stay", "room"],
    "library": ["library", "books", "study room"],
    "placement": ["placement", "job", "company", "recruitment"],
    "location": ["location", "address", "where"],
    "contact": ["contact", "phone", "email", "number"]
}

def get_response(user_input):
    tokens = word_tokenize(user_input.lower())
    tokens = [lemmatizer.lemmatize(word) for word in tokens]

    for key in keywords:
        for word in tokens:
            if word in keywords[key]:
                return responses[key]

    return responses["default"]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get")
def chatbot_response():
    user_input = request.args.get('msg')
    return get_response(user_input)


if __name__ == "__main__":
    app.run(debug=True)