def extract_candidate_info(doc):
    candidate_info = {}
    
    # Extract name
    candidate_info['name'] = doc.ents[0].text if doc.ents else None
    
    # Extract email
    email = [ent.text for ent in doc.ents if ent.label_ == "EMAIL"]
    candidate_info['email'] = email[0] if email else None
    
    # Extract phone
    phone = [ent.text for ent in doc.ents if ent.label_ == "PHONE"]
    candidate_info['phone'] = phone[0] if phone else None
    
    # Extract skills (assuming skills are labeled as 'SKILL')
    skills = [ent.text for ent in doc.ents if ent.label_ == "SKILL"]
    candidate_info['skills'] = skills if skills else []
    
    # Extract education (assuming education is labeled as 'EDUCATION')
    education = [ent.text for ent in doc.ents if ent.label_ == "EDUCATION"]
    candidate_info['education'] = education if education else []
    
    # Extract experience (assuming experience is labeled as 'EXPERIENCE')
    experience = [ent.text for ent in doc.ents if ent.label_ == "EXPERIENCE"]
    candidate_info['experience'] = experience if experience else []
    
    return candidate_info

def process_text_with_spacy(text):
    import spacy
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)
    return extract_candidate_info(doc)