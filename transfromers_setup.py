"""
This file sets up Hugging Face transformers pipelines.
We separate it from models.py to show modular programming
(as required in the assignment).
"""

from transformers import pipeline


class TransformersSetup:
    def __init__(self):
        # Initialize two free HuggingFace pipelines
        try:
            self.text_classifier = pipeline("sentiment-analysis")
        except Exception as e:
            raise RuntimeError("Error loading sentiment-analysis pipeline") from e

        try:
            self.image_classifier = pipeline("image-classification", model="google/vit-base-patch16-224")
        except Exception as e:
            raise RuntimeError("Error loading image-classification pipeline") from e

    def classify_text(self, text: str):
        """Run sentiment analysis on a text string."""
        if not text:
            return "No text provided."
        return self.text_classifier(text)

    def classify_image(self, image_path: str):
        """Run image classification on an image file."""
        if not image_path:
            return "No image provided."
        return self.image_classifier(image_path)
