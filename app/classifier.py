import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


class SymptomClassifier:

    def __init__(self):

        with open("data/symptoms.json") as f:
            data = json.load(f)

        self.texts = []
        self.labels = []

        for category, symptoms in data.items():
            for symptom in symptoms:
                self.texts.append(symptom)
                self.labels.append(category)

        self.vectorizer = TfidfVectorizer()
        X = self.vectorizer.fit_transform(self.texts)

        self.model = LogisticRegression()
        self.model.fit(X, self.labels)

    def predict(self, text):

        X = self.vectorizer.transform([text])
        prediction = self.model.predict(X)[0]

        return prediction