import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

class SpamClassifier:
    """
    A class to handle loading, training, and predicting spam emails using Naive Bayes.
    """
    def __init__(self, data_path, text_col='text', label_col='label_num'):
        self.data_path = data_path
        self.text_col = text_col
        self.label_col = label_col
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.model = MultinomialNB()

    def load_data(self):
        """Loads dataset and prepares columns. 
        Using spam_ham_dataset.csv which contains 'text' and 'label_num' (0=ham, 1=spam)."""
        print("Loading dataset...")
        df = pd.read_csv(self.data_path)
        self.df = df[[self.text_col, self.label_col]].copy()
        
    def prepare_features(self):
        """Splits the data into train/test sets and extracts features using TF-IDF."""
        print("Preparing features...")
        X_train, X_test, y_train, y_test = train_test_split(
            self.df[self.text_col], 
            self.df[self.label_col], 
            test_size=0.2, 
            random_state=42
        )
        
        self.X_train_vec = self.vectorizer.fit_transform(X_train)
        self.X_test_vec = self.vectorizer.transform(X_test)
        self.y_train = y_train
        self.y_test = y_test

    def train(self):
        """Trains the Multinomial Naive Bayes model."""
        print("Training model...")
        self.model.fit(self.X_train_vec, self.y_train)

    def evaluate(self):
        """Evaluates the model and prints accuracy & classification report."""
        print("Evaluating model...")
        predictions = self.model.predict(self.X_test_vec)
        print(f"\nAccuracy: {accuracy_score(self.y_test, predictions):.4f}")
        print("\nClassification Report:\n", classification_report(self.y_test, predictions))

    def predict(self, email_text):
        """Predicts whether a single text is spam or ham."""
        email_vec = self.vectorizer.transform([email_text])
        prediction = self.model.predict(email_vec)
        return "SPAM" if prediction[0] == 1 else "HAM (Legitimate)"

if __name__ == "__main__":
    # 1. Initialize classifier with correct path to the CSV file
    classifier = SpamClassifier(data_path="data/spam_ham_dataset.csv")
    
    # 2. Run the pipeline in distinct chunks
    classifier.load_data()
    classifier.prepare_features()
    classifier.train()
    classifier.evaluate()
    
    # 3. Predict a new specific email
    fake_email = "Congratulations! You've won a $1,000 gift card. Click here to claim your prize now!"
    result = classifier.predict(fake_email)
    print(f"Prediction for new email: This is a {result} email.")
