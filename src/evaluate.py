from sklearn.metrics import r2_score

def evaluate(model,X,y):
    preds=model.predict(X)
    return r2_score(y,preds)


