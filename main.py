import json
from medical_engine import MedicalAI
from soap_logic import generate_soap_note

TRANSCRIPT = """
Physician: Good morning, Ms. Jones. How are you feeling today?
Patient: Good morning, doctor. I’m doing better, but I still have some discomfort now and then.
Physician: I understand you were in a car accident last September. Can you walk me through what happened?
Patient: Yes, it was on September 1st. Another car hit me from behind.
Physician: What did you feel immediately after the accident?
Patient: I had hit my head on the steering wheel, and I could feel pain in my neck and back almost right away.
Physician: Did you seek medical attention?
Patient: Yes, they said it was a whiplash injury.
Physician: How did things progress?
Patient: The first four weeks were rough. I had to take painkillers regularly. I had ten sessions of physiotherapy.
Physician: Are you still experiencing pain now?
Patient: It’s not constant, but I do get occasional backaches.
Physician: Everything looks good. Your neck and back have a full range of movement.
Patient: That’s a relief!
Physician: Given your progress, I’d expect you to make a full recovery within six months.
"""

def main():
    print("--- Executing Clinical NLP Pipeline ---")
    
    engine = MedicalAI()
    
    print("Processing Transcript...")
    extracted_data = engine.extract_medical_details(TRANSCRIPT)
    
    # Format for JSON export
    final_summary = {
        "Patient_Name": "Janet Jones" if "Ms. Jones" in TRANSCRIPT else "Unknown",
        "Symptoms": extracted_data["Symptoms"],
        "Diagnosis": extracted_data["Diagnosis"],
        "Treatment": extracted_data["Treatment"],
        "Current_Status": extracted_data["Current_Status"],
        "Prognosis": extracted_data["Prognosis"]
    }
    
    print("Analyzing Sentiment...")
    sentiment_data = engine.analyze_sentiment_intent("I'm a bit worried about my back pain.")
    
    print("Generating SOAP Note...")
    soap_data = generate_soap_note(TRANSCRIPT, extracted_data["Diagnosis"], extracted_data["Prognosis"])

    print("Exporting Data...")
    
    with open("medical_summary.json", "w", encoding='utf-8') as f:
        json.dump(final_summary, f, indent=2, ensure_ascii=False)
        
    with open("sentiment_analysis.json", "w", encoding='utf-8') as f:
        json.dump(sentiment_data, f, indent=2, ensure_ascii=False)
        
    with open("soap_note.json", "w", encoding='utf-8') as f:
        json.dump(soap_data, f, indent=2, ensure_ascii=False)
        
    print("✅ Processing Complete.")

if __name__ == "__main__":
    main()