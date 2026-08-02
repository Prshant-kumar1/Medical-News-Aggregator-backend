from typing import Dict, List

CATEGORY_KEYWORDS = {
    "Cardiology": [
        "heart", "cardiac", "cardiovascular", "arrhythmia", "hypertension", 
        "cholesterol", "blood pressure", "myocardial", "coronary", "stroke",
        "atrial fibrillation", "heart attack", "heart failure", "pacemaker"
    ],
    "Neurology": [
        "brain", "neural", "neurological", "alzheimer", "parkinson", "dementia",
        "migraine", "epilepsy", "seizure", "multiple sclerosis", "stroke",
        "neurodegenerative", "cognitive", "nervous system"
    ],
    "Oncology": [
        "cancer", "tumor", "malignant", "chemotherapy", "radiation", "immunotherapy",
        "leukemia", "lymphoma", "carcinoma", "melanoma", "metastasis", "oncology",
        "breast cancer", "lung cancer", "prostate cancer", "colon cancer"
    ],
    "Mental Health": [
        "depression", "anxiety", "bipolar", "schizophrenia", "ptsd", "mental health",
        "psychological", "therapy", "psychiatry", "stress", "burnout", "suicide",
        "addiction", "substance abuse", "eating disorder"
    ],
    "Nutrition": [
        "diet", "nutrition", "vitamin", "supplement", "obesity", "weight loss",
        "food", "calorie", "protein", "carbohydrate", "fat", "nutrient",
        "mediterranean diet", "keto", "intermittent fasting"
    ],
    "Genetics": [
        "gene", "genetic", "dna", "genome", "mutation", "crispr", "hereditary",
        "chromosome", "genomics", "genetic disorder", "inherited", "gene therapy"
    ],
    "Clinical Trials": [
        "clinical trial", "study", "research", "fda approval", "investigational",
        "phase", "randomized", "placebo", "efficacy", "clinical study"
    ],
    "Infectious Diseases": [
        "virus", "bacteria", "infection", "covid", "influenza", "hiv", "aids",
        "malaria", "tuberculosis", "pandemic", "epidemic", "antibiotic",
        "antiviral", "vaccine", "pathogen", "outbreak"
    ],
    "AI in Healthcare": [
        "artificial intelligence", "ai", "machine learning", "deep learning",
        "neural network", "algorithm", "automation", "robotic", "digital health",
        "health tech", "medical ai", "diagnostic ai"
    ],
    "Pharmaceuticals": [
        "drug", "pharmaceutical", "medication", "fda", "approval", "side effect",
        "dosage", "prescription", "generic", "biologic", "pharma"
    ],
    "Public Health": [
        "public health", "epidemiology", "health policy", "healthcare access",
        "prevention", "screening", "health equity", "global health", "population"
    ]
}

def categorize_article(title: str, summary: str = "") -> str:
    """
    Categorize an article based on keyword matching in title and summary.
    Returns the category with the most keyword matches.
    """
    text = f"{title} {summary}".lower()
    
    category_scores = {}
    
    for category, keywords in CATEGORY_KEYWORDS.items():
        score = 0
        for keyword in keywords:
            if keyword.lower() in text:
                score += 1
        if score > 0:
            category_scores[category] = score
    
    if not category_scores:
        return "General Medicine"
    
    # Return category with highest score
    return max(category_scores.items(), key=lambda x: x[1])[0]

def get_all_categories() -> List[str]:
    """Return list of all available categories."""
    return list(CATEGORY_KEYWORDS.keys()) + ["General Medicine"]
