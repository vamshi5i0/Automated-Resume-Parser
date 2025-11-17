import re
import os


def extract_text_from_pdf(pdf_path):
    import pdfplumber
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            text += page_text + "\n"
    return text.strip()


def extract_text_from_docx(docx_path):
    from docx import Document
    text = ""
    doc = Document(docx_path)
    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"
    return text.strip()


def _find_email(text):
    m = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    return m.group(0) if m else None


def _find_phone(text):
    m = re.search(r"(\+?\d[\d\s\-\(\)]{6,}\d)", text)
    return m.group(0) if m else None


def parse_candidate_info(text):
    import spacy
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)

    candidate_info = {
        "name": None,
        "email": None,
        "phone": None,
        "skills": [],
        "education": [],
        "experience": []
    }

    # Name: first PERSON entity
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            candidate_info["name"] = ent.text
            break

    candidate_info["email"] = _find_email(text)
    candidate_info["phone"] = _find_phone(text)

    # Very basic skills extraction: look for a 'Skills' section
    skills = []
    lowered = text.lower()
    if 'skills' in lowered:
        # find 'skills' and take the following 200 chars as candidate list
        idx = lowered.find('skills')
        snippet = text[idx: idx + 200]
        # split on commas or newlines
        parts = re.split('[,\n\r]', snippet)
        for p in parts[1:6]:
            token = p.strip()
            if token:
                skills.append(token)

    candidate_info['skills'] = skills

    # education & experience: look for headers
    edu = []
    exp = []
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    for i, line in enumerate(lines):
        low = line.lower()
        if 'education' in low:
            # grab next 5 lines
            edu.extend(lines[i+1:i+6])
        if 'experience' in low or 'work experience' in low:
            exp.extend(lines[i+1:i+8])

    candidate_info['education'] = edu
    candidate_info['experience'] = exp

    return candidate_info


def parse_resume(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    if ext == '.pdf':
        text = extract_text_from_pdf(file_path)
    elif ext in ('.docx', '.doc'):
        text = extract_text_from_docx(file_path)
    else:
        raise ValueError("Unsupported file format")

    return parse_candidate_info(text)