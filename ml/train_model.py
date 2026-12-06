from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression 
from sklearn.pipeline import Pipeline 
import pickle

codes = [
    "password = 'admin123",
    "eval(user_input)",
    "x = 10",
    "def add(a,b): return a+b",
    "for i in range(100): print(i)",
    "import os; os.system(command)"
]

labels = [
    "security",
    "security",
    "quality",
    "quality",
    "performance",
    "security"
]

model = Pipeline([
    ("vectorizer", TfidfVectorizer()),
    ("classifier", LogisticRegression())
])

model.fit(codes, labels)

with open("ml/model/code_model.pkl","wb") as file:
    pickle.dump(model, file)

print("ML model trained sucessfully")