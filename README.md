# 🩺 Physician Notetaker AI

**Physician Notetaker** is an NLP-based system designed to transcribe, summarize, and analyze patient-physician conversations. It uses a **Hybrid AI approach** combining Deep Learning models (Transformers) with Rule-Based Logic to ensure high accuracy in medical data extraction.

## 📂 Project Structure

* **`main.py`**: The entry point. Runs the full analysis pipeline.
* **`medical_engine.py`**: The "Brain" of the system. Handles Question-Answering (QA), NER, and Sentiment Analysis using Hugging Face Transformers & Spacy.
* **`soap_logic.py`**: A specialized module that translates raw text into professional **SOAP Note** format (Subjective, Objective, Assessment, Plan).
* **`answers.txt`**: Contains the theoretical answers to the assignment questions.
* **`requirements.txt`**: List of dependencies.

## 🛠️ Prerequisites & Installation

1.  **Install Dependencies**
    Open your terminal/command prompt in this folder and run:
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: This installs `transformers`, `torch`, `spacy`, and `scipy`.)*

2.  **Download Spacy Model**
    The code attempts to download this automatically, but you can install it manually if needed:
    ```bash
    python -m spacy download en_core_web_sm
    ```

## 🚀 How to Run

1.  Open the project folder in VS Code or Terminal.
2.  Run the main script:
    ```bash
    python main.py
    ```
3.  **First Run Note:** The system will download the required AI models (DistilBERT, Bio-NER) from Hugging Face. This may take 1-2 minutes depending on your internet connection.

## 📄 Output Files

After running the script, three JSON files will be generated in the same folder:

1.  **`medical_summary.json`**: Contains extracted details like Symptoms, Diagnosis, and Current Status.
2.  **`soap_note.json`**: A structured clinical note properly formatted into SOAP sections.
3.  **`sentiment_analysis.json`**: Analysis of the patient's emotional state and intent.

## 🧠 Methodology

This project uses a **Hybrid NLP Architecture**:
* **Extraction:** Uses `d4data/biomedical-ner-all` for identifying drugs and diseases.
* **Context Understanding:** Uses `distilbert-base-cased-distilled-squad` (QA Model) to answer specific questions like *"How is the patient feeling now?"* rather than relying on generic summarization.
* **Standardization:** Uses Rule-Based Logic to map colloquial terms (e.g., "painkillers") to clinical terminology (e.g., "analgesics").

---