from flask import Flask, render_template, request
from transformers import BertTokenizer, BertForSequenceClassification
import torch

app = Flask(__name__)

model = BertForSequenceClassification.from_pretrained("fake_news_model")
tokenizer = BertTokenizer.from_pretrained("fake_news_model")

@app.route('/', methods=['GET', 'POST'])
def home():

    result = ""

    if request.method == 'POST':

        news = request.form['news']

        inputs = tokenizer(
            news,
            return_tensors="pt",
            truncation=True,
            padding=True,
            max_length=64
        )

        with torch.no_grad():
            outputs = model(**inputs)

        prediction = torch.argmax(outputs.logits)

        if prediction == 0:
            result = "Fake News Detected"
        else:
            result = "Real News Detected"

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)