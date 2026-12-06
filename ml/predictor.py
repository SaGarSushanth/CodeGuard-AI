import pickle

def predict_issue(code):
    with open("ml/model/code_model.pkl","rb") as file:
        model = pickle.load(file)

    return model.predict([code])[0]