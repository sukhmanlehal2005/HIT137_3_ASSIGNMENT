import os
import datetime

class Utils:
    @staticmethod
    def save_output(result, output_dir="outputs", file_prefix="result"):
        """Save model result to a timestamped text file inside outputs/ folder."""
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{file_prefix}_{timestamp}.txt"
        filepath = os.path.join(output_dir, filename)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(str(result))

        return filepath

    @staticmethod
    def read_file(file_path):
        """Read content from a text file safely."""
        if not os.path.exists(file_path):
            raise FileNotFoundError("File not found: " + file_path)
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    @staticmethod
    def format_result(result):
        """Format model results nicely for GUI display."""
        if isinstance(result, list):
            return "\n".join([str(r) for r in result])
        return str(result)
