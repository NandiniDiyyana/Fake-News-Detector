Fake News Detection Using BERT

Project Overview

The Fake News Detection System is a Natural Language Processing (NLP) application developed to classify news articles as Fake or Real. The project utilizes the BERT (Bidirectional Encoder Representations from Transformers) model, which is fine-tuned on a news dataset to achieve accurate text classification.

Objectives

- Detect fake news articles automatically.
- Reduce the spread of misinformation.
- Apply NLP and Deep Learning techniques to real-world problems.
- Provide an easy-to-use web interface for predictions.

Technologies Used

- Python
- PyTorch
- Hugging Face Transformers
- Flask
- Pandas
- Scikit-learn

Project Structure

- app.py – Flask web application
- templates/index.html – User interface
- fake_news_detector.ipynb – Model training notebook
- fake_news_model/ – Saved BERT model and tokenizer files
- Fake.csv and True.csv – Dataset files

Working

The user enters news content through the web interface. The text is processed using the BERT tokenizer and passed to the trained BERT model. Based on the prediction, the system displays whether the news is Fake or Real.

Outcome

The project demonstrates the practical use of NLP and Deep Learning techniques for fake news classification and provides a simple deployment using Flask.