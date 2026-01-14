from .load_model import load

def predict(data)->int:
    model = load()
    return model.predict(data)