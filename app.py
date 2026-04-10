from flask import Flask, render_template, request, jsonify
from main import SpamClassifier

app = Flask(__name__)

# Initialize and train classifier globally when the app starts
print("Initializing and training Spam Classifier...")
classifier = SpamClassifier(data_path="data/spam_ham_dataset.csv")
classifier.load_data()
classifier.prepare_features()
classifier.train()
print("Spam Classifier is ready for inference.")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    email_text = data.get("email", "").strip()
    if not email_text:
        return jsonify({"error": "No email text provided."}), 400
    
    result = classifier.predict(email_text)
    
    return jsonify({
        "prediction": result,
        "is_spam": "SPAM" in result 
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)
