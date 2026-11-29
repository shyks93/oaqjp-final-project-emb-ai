import requests
import json

def emotion_detector(text_to_analyze):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    my_obj = { "raw_document": { "text": text_to_analyze } }
    response = requests.post(url, headers=header, json=my_obj)
    if response.status_code == 200:
        formatted_response = json.loads(response.text)
        # Formatted response: {'emotionPredictions': [{'emotion': {'anger': 0.12478006, 'disgust': 0.04740844, 'fear': 0.27557483, 'joy': 0.03790623, 'sadness': 0.5155236}, 'target': '', 'emotionMentions': [{'span': {'begin': 0, 'end': 15, 'text': 'I dont like you'}, 'emotion': {'anger': 0.12478006, 'disgust': 0.04740844, 'fear': 0.27557483, 'joy': 0.03790623, 'sadness': 0.5155236}}]}], 'producerId': {'name': 'Ensemble Aggregated Emotion Workflow', 'version': '0.0.1'}}
        anger_score = formatted_response['emotionPredictions'][0]['emotion']['anger']
        disgust_score = formatted_response['emotionPredictions'][0]['emotion']['disgust']
        fear_score = formatted_response['emotionPredictions'][0]['emotion']['fear']
        joy_score = formatted_response['emotionPredictions'][0]['emotion']['joy']
        sadness_score = formatted_response['emotionPredictions'][0]['emotion']['sadness']
        dominant_emotion = max(anger_score, disgust_score, fear_score, joy_score, sadness_score)
        if dominant_emotion == anger_score:
            formatted_response['dominant_emotion'] = 'anger'
        elif dominant_emotion == disgust_score:
            formatted_response['dominant_emotion'] = 'disgust'
        elif dominant_emotion == fear_score:
            formatted_response['dominant_emotion'] = 'fear'
        elif dominant_emotion == joy_score:
            formatted_response['dominant_emotion'] = 'joy'
        else:
            formatted_response['dominant_emotion'] = 'sadness'
    elif response.status_code == 400:
        anger_score = None
        disgust_score = None
        fear_score = None
        joy_score = None
        sadness_score = None
        dominant_emotion = None
    else:
        anger_score = None
        disgust_score = None
        fear_score = None
        joy_score = None
        sadness_score = None
        dominant_emotion = None
    final_response = {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score,
        'dominant_emotion': formatted_response['dominant_emotion'] if 'dominant_emotion' in formatted_response else None
    }

    return final_response