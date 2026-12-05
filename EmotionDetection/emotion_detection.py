"""This module implements the function for communicating text to the Watson module."""

import json
import requests

def emotion_detector(text_to_analyze):
    """
    This function takes the text to analyze, sends it to the watson module, then
    returns the emotion prediction of the sentence.
    """
    #Initialize request arguments
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/' \
    + 'EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    input_json = {"raw_document": {"text": text_to_analyze}}
    timeout = 10

    #Send POST request and format response into json
    response = requests.post(url, headers=headers, json=input_json, timeout=timeout)

    if response.status_code == 400:
        emotion = {}
        emotion['anger'] = None
        emotion['disgust'] = None
        emotion['fear'] = None
        emotion['joy'] = None
        emotion['sadness'] = None
        emotion['dominant_emotion'] = None
    else:
        emotion = json.loads(response.text)["emotionPredictions"][0]["emotion"]

        #Get the name of the emotion with the highest score
        dominant_emotion = max(emotion, key=emotion.get)

        #Add the dominant emotion to the emotion dictionary
        emotion["dominant_emotion"] = dominant_emotion

    return emotion
