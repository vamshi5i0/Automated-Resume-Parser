"""In-memory candidate store and search helpers."""

# Simple in-memory store. In production replace with a database.
CANDIDATES = []


def add_candidate(candidate_dict):
    # normalize skills to lowercase list
    skills = candidate_dict.get('skills') or []
    candidate = {
        'name': candidate_dict.get('name') or '',
        'email': candidate_dict.get('email'),
        'phone': candidate_dict.get('phone'),
        'skills': [s.lower() for s in skills],
        'education': candidate_dict.get('education') or [],
        'experience': candidate_dict.get('experience') or [],
    }
    CANDIDATES.append(candidate)
    return candidate


def search_candidates(name=None, skills=None):
    results = []
    name_q = name.lower() if name else None
    skills_q = [s.strip().lower() for s in skills.split(',')] if skills else []

    for cand in CANDIDATES:
        matched = True
        if name_q:
            if name_q not in cand['name'].lower():
                matched = False
        if skills_q:
            # require that any of the requested skills are in candidate skills
            if not any(skill in cand['skills'] for skill in skills_q):
                matched = False
        if matched:
            results.append(cand)
    return results