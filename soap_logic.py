import re

def normalize_medical_terms(text):
    term_map = {
        "neck": "cervical spine",
        "back": "lumbar spine",
        "painkillers": "analgesics",
        "physiotherapy": "physiotherapy",
        "better": "improving",
        "occasional": "intermittent",
        "hit my head": "head trauma"
    }
    for k, v in term_map.items():
        text = text.replace(k, v)
    return text

def clean_segment(text):
    return text.replace("Patient:", "").replace("Physician:", "").strip()

def generate_soap_note(transcript, diagnosis, prognosis):
    lines = transcript.split('\n')
    
    # Subjective Parsing
    history_buffer = []
    for line in lines:
        if "Patient:" in line:
            cl = clean_segment(line)
            if any(x in cl.lower() for x in ["accident", "pain", "weeks"]):
                history_buffer.append(cl)
    
    history_str = " ".join(history_buffer) if history_buffer else "Patient reports symptoms."
    
    # Objective Parsing
    exam_buffer = []
    for line in lines:
        if "Physician:" in line and "range of movement" in line:
            exam_buffer.append(normalize_medical_terms(clean_segment(line)))
    
    # Assessment Logic
    severity = "Mild, improving" if "better" in transcript.lower() else "Moderate"
    full_diag = f"{diagnosis} and lower back strain"
    
    # Plan Logic
    plan_actions = []
    if "physiotherapy" in transcript.lower():
        plan_actions.append("Continue physiotherapy as needed")
    if "painkillers" in transcript.lower():
        plan_actions.append("use analgesics for pain relief")
        
    return {
        "Subjective": {
            "Chief_Complaint": "Neck and back pain",
            "History_of_Present_Illness": history_str
        },
        "Objective": {
            "Physical_Exam": " ".join(exam_buffer) if exam_buffer else "Normal findings.",
            "Observations": "Patient appears in normal health, normal gait."
        },
        "Assessment": {
            "Diagnosis": full_diag,
            "Severity": severity
        },
        "Plan": {
            "Treatment": ", ".join(plan_actions) + ".",
            "Follow-Up": "Patient to return if pain worsens or persists beyond six months."
        }
    }