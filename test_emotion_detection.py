"""This is a unit test for the EmotionDetection Package"""

import unittest
from EmotionDetection.emotion_detection import emotion_detector

class TestEmotionDetection(unittest.TestCase):
    """The class implementation for testing the EmotionDetection Package"""
    def test_emotion_detector(self):
        """This functions test the emotion_detector function"""

        sentence = "I am glad this happened"
        result = emotion_detector(sentence)["dominant_emotion"]
        self.assertEqual(result, "joy")

        sentence = "I am really mad about this"
        result = emotion_detector(sentence)["dominant_emotion"]
        self.assertEqual(result, "anger")

        sentence = "I feel disgusted just hearing about this"
        result = emotion_detector(sentence)["dominant_emotion"]
        self.assertEqual(result, "disgust")

        sentence = "I am so sad about this"
        result = emotion_detector(sentence)["dominant_emotion"]
        self.assertEqual(result, "sadness")

        sentence = "I am really afraid that this will happen"
        result = emotion_detector(sentence)["dominant_emotion"]
        self.assertEqual(result, "fear")

if __name__ == "__main__":
    unittest.main()
