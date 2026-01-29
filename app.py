from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI(title="Sentiment Analysis API")

model_id = "tomatosauce-hg/sentiment-analysis-for-psychological-profiling"

sentiment_pipeline = pipeline(
    "text-classification",
    model=model_id,
    tokenizer=model_id,
    truncation=True,
    top_k=1,          # return only top label
    return_all_scores=False
)

class TextInput(BaseModel):
    text: str

@app.post("/analyze")
def analyze_sentiment(data: TextInput):
    try:
        result = sentiment_pipeline(data.text)
        if isinstance(result, list) and len(result) > 0:
            if isinstance(result[0], list):
                result = result[0][0]
            else:
                result = result[0]
        return {
            "label": result["label"],
            "score": round(result["score"], 4)
        }
    except Exception as e:
        return {"error": str(e)}
