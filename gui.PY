import tkinter as tk
from tkinter import filedialog, ttk, messagebox
from models import HuggingFaceModel
from oop_explanations import OOPExplanations
from model_info import model_descriptions
from utils import Utils


class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("AI Model Integration - HIT137 Assignment 3")
        self.root.geometry("850x650")
        self.root.configure(bg="#f2f2f2")

        self.model = HuggingFaceModel()
        self.input_file = None

        # Title Label
        title = tk.Label(self.root, text="HIT137 Assignment 3 - Tkinter + HuggingFace",
                         font=("Arial", 16, "bold"), bg="#f2f2f2", fg="#333")
        title.pack(pady=10)

        # Input selection
        frame_input = tk.Frame(self.root, bg="#f2f2f2")
        frame_input.pack(pady=10)

        self.input_label = tk.Label(frame_input, text="Select Input Type:", bg="#f2f2f2")
        self.input_label.grid(row=0, column=0, padx=5)

        self.input_var = tk.StringVar()
        self.input_dropdown = ttk.Combobox(frame_input, textvariable=self.input_var,
                                           values=["Text", "Image"], state="readonly")
        self.input_dropdown.grid(row=0, column=1, padx=5)

        # File selection button
        self.file_button = tk.Button(frame_input, text="Choose File", command=self.load_file)
        self.file_button.grid(row=0, column=2, padx=5)

        # Run model button
        self.run_button = tk.Button(self.root, text="Run Model", command=self.run_model,
                                    bg="#4CAF50", fg="white", font=("Arial", 12, "bold"))
        self.run_button.pack(pady=10)

        # Output display
        output_label = tk.Label(self.root, text="Output:", font=("Arial", 12, "bold"),
                                bg="#f2f2f2")
        output_label.pack()
        self.output_text = tk.Text(self.root, height=15, width=90, wrap="word")
        self.output_text.pack(pady=5)

        # Buttons for explanations and info
        frame_buttons = tk.Frame(self.root, bg="#f2f2f2")
        frame_buttons.pack(pady=10)

        self.exp_button = tk.Button(frame_buttons, text="View OOP Explanations",
                                    command=self.show_explanations, bg="#2196F3", fg="white")
        self.exp_button.grid(row=0, column=0, padx=10)

        self.info_button = tk.Button(frame_buttons, text="View Model Info",
                                     command=self.show_model_info, bg="#FF9800", fg="white")
        self.info_button.grid(row=0, column=1, padx=10)

        self.clear_button = tk.Button(frame_buttons, text="Clear Output",
                                      command=self.clear_output, bg="#9C27B0", fg="white")
        self.clear_button.grid(row=0, column=2, padx=10)

    def load_file(self):
        file_path = filedialog.askopenfilename()
        if file_path:
            self.input_file = file_path
            messagebox.showinfo("File Selected", f"Selected: {file_path}")

    def run_model(self):
        try:
            result = self.model.run_model(self.input_var.get(), self.input_file)
            formatted = Utils.format_result(result)
            self.output_text.insert(tk.END, f"\nResult:\n{formatted}\n")

            # Save to outputs folder
            filepath = Utils.save_output(formatted)
            self.output_text.insert(tk.END, f"✅ Saved result to: {filepath}\n")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def show_explanations(self):
        explanations = OOPExplanations().get_explanations()
        self.output_text.insert(tk.END, f"\n🔹 OOP Concepts:\n{explanations}\n")

    def show_model_info(self):
        self.output_text.insert(tk.END, f"\n📘 Model Info:\n{model_descriptions}\n")

    def clear_output(self):
        self.output_text.delete(1.0, tk.END)

    def run(self):
        self.root.mainloop()
