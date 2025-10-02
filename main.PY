from transformers import pipeline

class HuggingFaceModel:
    def __init__(self):
        # Example: Using two free Hugging Face models
        self.text_classifier = pipeline("sentiment-analysis")
        self.image_classifier = pipeline("image-classification", model="google/vit-base-patch16-224")

    def run_model(self, input_type, file_path=None):
        if input_type == "Text":
            return self.text_classifier("I love studying cybersecurity and data science!")
        elif input_type == "Image":
            if not file_path:
                raise ValueError("No image selected")
            return self.image_classifier(file_path)
        else:
            return "Invalid input type"
