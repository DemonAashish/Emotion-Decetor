import unittest
from emotion import emotion_detector

class TestEmotionDetector(unittest.TestCase):
    def test_emotion_detector(self):
        reults = emotion_detector("I am so happy today")
        self.assertEqual(reults['dominant_emotion'], "joy")

        results = emotion_detector("I am so sad today")
        self.assertEqual(results['dominant_emotion'], "sadness")

        results = emotion_detector("I am so angry today")
        self.assertEqual(results['dominant_emotion'], "anger")

        results = emotion_detector("I am so disgusted today")
        self.assertEqual(results['dominant_emotion'], "disgust")

        results = emotion_detector("I am so scared today")
        self.assertEqual(results['dominant_emotion'], "fear")

if __name__ == "__main__":
    unittest.main()

