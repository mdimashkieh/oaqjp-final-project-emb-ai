"""This is the server module for the emotion detection web app."""

from flask import Flask, request, render_template
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Final Project")

@app.route("/")
def render_index():
    """This function renders the index template"""
    return render_template("index.html")

@app.route("/emotionDetector")
def detect_emotion():
    """
    This function takes the text to analyze, processes it
    for emotion detection, then returns the analysis in a
    user-friendly format.
    """
    text_to_analyze = request.args.get("textToAnalyze")
    emotion = emotion_detector(text_to_analyze)
    
    dominant_emotion = emotion.pop("dominant_emotion")

    if dominant_emotion is None:
        return "Invalid text! Please try again!"

    # Remove encapsuling {}
    emotion = str(emotion)[1:-1]

    # Find the index for sadness
    i = emotion.find("'s")
    
    # Replace ',' between the values of joy and sadness with 'and'
    return f"{emotion[:i-2]} and {emotion[i:]}. The dominant emotion is {dominant_emotion}"

app.run("localhost", 5000)
