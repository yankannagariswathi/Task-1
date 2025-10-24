import re
import PyPDF2
import docx
from skills_dictionary import load_skills
from difflib import SequenceMatcher  # For optional fuzzy matching if needed

skills_db = load_skills()

# Category weights (unchanged, but scoring formula adjusted below for higher averages)
category_weights = {
    "basic": 5,
    "intermediate": 10,
    "advanced": 15,
    "soft": 5
}
preferred_skill_bonus = 15  # same as advanced

def extract_text_from_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ''
    for page in pdf_reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text.lower()

def extract_text_from_docx(file):
    doc = docx.Document(file)
    return ' '.join([p.text for p in doc.paragraphs]).lower()

def similarity(a, b):
    """Simple fuzzy similarity ratio."""
    return SequenceMatcher(None, a, b).ratio()

def calculate_resume_score(text, sector=None, preferred_skills=[]):
    sectors_to_check = [sector] if sector else skills_db.keys()
    sector_scores = {}

    for sec in sectors_to_check:
        sec_skills = skills_db.get(sec, {})
        total_score = 0
        max_score = 0
        matched = {"basic": [], "intermediate": [], "advanced": [], "soft": [], "preferred": []}

        # Check normal skills with looser matching (substring instead of exact word boundary)
        # This is the "another way to score": allows partial/substring matches to increase hit rate for average CVs
        for cat, skill_list in sec_skills.items():
            weight = category_weights.get(cat, 5)
            max_score += len(skill_list) * weight
            for skill in skill_list:
                # New matching: substring match (looser than \b word boundary)
                # Boosts scores by catching variations like "javascript" for "java"
                if re.search(re.escape(skill.lower()), text):
                    total_score += weight
                    matched[cat].append(skill)
                # Optional fuzzy boost: if exact substring fails, try fuzzy on words (uncomment if needed for even higher scores)
                # else:
                #     words = re.findall(r'\b\w+\b', text)
                #     if any(similarity(skill.lower(), word) > 0.8 for word in words):
                #         total_score += weight * 0.5  # Partial credit for fuzzy matches
                #         matched[cat].append(skill + " (fuzzy)")

        # Check preferred skills (extra points, also with looser matching)
        for pref in preferred_skills:
            if re.search(re.escape(pref.lower()), text):
                total_score += preferred_skill_bonus
                matched["preferred"].append(pref)

        # New scoring formula: Still percentage-based, but scale it up slightly to target average ~24
        # Assuming current strict matching gives low scores (e.g., avg 10-15%), we multiply by 1.6 to shift average toward 24
        # Adjust the multiplier (1.6) based on your testing with sample CVs
        base_percentage = (total_score / max_score) * 100 if max_score > 0 else 0
        final_score = round(min(base_percentage * 1.6, 100), 2)  # Cap at 100, scaled for higher averages
        sector_scores[sec] = {"score": final_score, "matched_skills": matched}

    # Best sector
    best_sector = max(sector_scores, key=lambda x: sector_scores[x]["score"])
    best_data = sector_scores[best_sector]

    # Adjusted rating thresholds to align with target average of 24 (lowers bars for "Average")
    if best_data["score"] >= 60:
        rating = "Excellent"
    elif best_data["score"] >= 40:
        rating = "Good"
    elif best_data["score"] >= 24:
        rating = "Average"
    else:
        rating = "Needs Improvement"

    return {
        "best_sector": best_sector,
        "score": best_data["score"],
        "rating": rating,
        "matched_skills": best_data["matched_skills"]
    }
