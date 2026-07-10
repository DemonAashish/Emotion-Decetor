import requests

def emotion_detector(text_to_analyse):
    URL = 'https://sn-watson-sentiment-bert.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/SentimentPredict'
    header = {"grpc-metadata-mm-model-id": "sentiment_aggregated-bert-workflow_lang_multi_stock"}
    myobj = { "raw_document": { "text": text_to_analyse } }

    response = requests.post(URL, headers=header, json=myobj)
    if response.status_code == 400:
        return{
            "anger":None, "disgust":None, "fear":None, "joy":None, "sadness":None
        }
    formatted_response = response.json()

    emotions =formatted_response['emotionPredictions'][0]['emotion']

    emotion_dict = {
        "anger": emotions['anger'],
        "disgust": emotions['disgust'],
        "fear": emotions['fear'],
        "joy": emotions['joy'],
        "sadness": emotions['sadness']
    }
    emotion_dict['dominant_emotion'] = max(emotion_dict, key=emotion_dict.get)
    return emotion_dict

if __name__ == "__main__":
    result = emotion_detector("I am so happy today!")
    print(result)
