from flask import Flask, render_template, request
from emotion import emotion_detector
app = Flask('Sentiment Analyzer')
@app.route("/sentimentAnalyzer")
def sent_analyzer():
    text_to_analyse = request.args.get('textToAnalyze')
    response = emotion_detector(text_to_analyse)
    if response['dominant_emotion'] is None:
        return "No emotion detected"
    return (
        f"'anger': {response['anger']}, 'disgust': {response['disgust']}, 'fear': {response['fear']}, 'joy': {response['joy']}, 'sadness': {response['sadness']}' "
    )

@app.route("/")
def render_index_page():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8000, debug=True)
        
