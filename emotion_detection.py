import requests
import json

def emotion_detector(text_to_analyze):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    my_obj = { "raw_document": { "text": text_to_analyze } }
    response = requests.post(url, headers=header, json=my_obj)
    if response.status_code == 200:
        formatted_response = json.loads(response.text)
        return formatted_response
    else:
        return "Error: Unable to analyze emotion."