from src.data_preprocessing import preprocess,load_data
from src.train import train_model
from src.evaluate import evaluate

def run_pipeline():
    df=load_data("data\\amazon.csv")
    X,y=preprocess(df)
    model=train_model(X,y)
    score=evaluate(model,X,y)

    print("Model R2 score ",score)

if __name__=="__main__":
    run_pipeline()
    