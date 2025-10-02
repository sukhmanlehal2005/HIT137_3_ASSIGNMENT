from transformers_setup import TransformersSetup


class HuggingFaceModel:
    def __init__(self):
        # Composition: Using TransformersSetup inside this class
        self.transformers = TransformersSetup()

    def run_model(self, input_type, file_path=None):
        if input_type == "Text":
            return self.transformers.classify_text("I love studying cybersecurity and data science!")
        elif input_type == "Image":
            if not file_path:
                raise ValueError("No image selected")
            return self.transformers.classify_image(file_path)
        else:
            return "Invalid input type"

