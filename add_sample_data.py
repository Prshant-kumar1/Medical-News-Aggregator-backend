from app.database import SessionLocal, engine
from app.models import Base, Article
from datetime import datetime, timedelta

# Create tables
Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Sample articles with real URLs from reputable medical news sources
sample_articles = [
    {
        "title": "New Study Shows Benefits of Mediterranean Diet for Heart Health",
        "summary": "Researchers tracked 25,315 women for 25 years and found that those who closely followed a Mediterranean diet were up to 23% less likely to die during the study period, with favorable changes in metabolism, inflammation, and cardiovascular lipids.",
        "image_url": "https://images.unsplash.com/photo-1498837167922-ddd27525d352?w=800",
        "source": "Harvard Health Publishing",
        "source_url": "https://www.health.harvard.edu",
        "article_url": "https://www.health.harvard.edu/heart-health/mediterranean-diet-linked-to-longer-life-in-large-study-of-us-women",
        "author": "Harvard Health Editorial Team",
        "category": "Cardiology",
        "published_at": datetime.now() - timedelta(hours=2),
        "tags": "diet,heart health,cardiovascular"
    },
    {
        "title": "Breakthrough in Alzheimer's Research: Lecanemab and Donanemab Show Promise",
        "summary": "FDA-approved anti-amyloid monoclonal antibodies lecanemab and donanemab have demonstrated efficacy in slowing cognitive decline in early-stage Alzheimer's disease. As of 2025, 138 novel drugs across 182 clinical trials are in the pipeline targeting 15 different disease processes.",
        "image_url": "https://images.unsplash.com/photo-1559757175-5700dde675bc?w=800",
        "source": "NIH National Institute on Aging",
        "source_url": "https://www.nia.nih.gov",
        "article_url": "https://www.nia.nih.gov/health/alzheimers-treatment/alzheimers-disease-drug-development-pipeline-2025",
        "author": "NIA Research Team",
        "category": "Neurology",
        "published_at": datetime.now() - timedelta(hours=5),
        "tags": "alzheimer,neurology,drug research"
    },
    {
        "title": "CDC Updates Guidelines for 2024–2025 COVID-19 Vaccinations",
        "summary": "The CDC recommends all persons aged 6 months and older receive the 2024–2025 COVID-19 vaccine. Adults 65+ and immunocompromised individuals are advised to receive a second dose six months after the first to protect against circulating variants and reduce Long COVID risk.",
        "image_url": "https://images.unsplash.com/photo-1584036561566-baf8f5f1b144?w=800",
        "source": "CDC",
        "source_url": "https://www.cdc.gov",
        "article_url": "https://www.cdc.gov/covid/vaccines/index.html",
        "author": "CDC Health Team",
        "category": "Infectious Diseases",
        "published_at": datetime.now() - timedelta(hours=8),
        "tags": "covid,vaccination,cdc"
    },
    {
        "title": "Mental Health Apps: Which Ones Actually Help?",
        "summary": "A comprehensive review of mental health apps reveals that evidence-based tools like Headspace, Calm, and MindShift CBT incorporate cognitive behavioral therapy and mindfulness techniques. Experts emphasize apps work best as complements to—not replacements for—professional care.",
        "image_url": "https://images.unsplash.com/photo-1493836512294-502baa1986e2?w=800",
        "source": "Healthline",
        "source_url": "https://www.healthline.com",
        "article_url": "https://www.healthline.com/health/best-mental-health-apps",
        "author": "Healthline Editorial Team",
        "category": "Mental Health",
        "published_at": datetime.now() - timedelta(hours=12),
        "tags": "mental health,apps,technology"
    },
    {
        "title": "Exercise Reduces Cancer Recurrence Risk by 28%, New England Journal Study Finds",
        "summary": "A 2025 study published in The New England Journal of Medicine found that a structured exercise program for colon cancer patients after surgery and chemotherapy reduced cancer recurrence by 28% and risk of death from any cause by 37%.",
        "image_url": "https://images.unsplash.com/photo-1571019614242-c5c5dee9f50b?w=800",
        "source": "Medical News Today",
        "source_url": "https://www.medicalnewstoday.com",
        "article_url": "https://www.medicalnewstoday.com/articles/exercise-reduces-colon-cancer-recurrence-risk-study",
        "author": "Medical News Today Editorial",
        "category": "Oncology",
        "published_at": datetime.now() - timedelta(hours=24),
        "tags": "exercise,cancer,prevention"
    },
    {
        "title": "American Diabetes Association Releases 2024 Standards of Care for Type 2 Diabetes",
        "summary": "The ADA's 2024 guidelines emphasize personalized, patient-centered care for type 2 diabetes, including new screening recommendations for adults over 35, updated pharmacological frameworks, expanded guidance on bone health, and updated immunization recommendations.",
        "image_url": "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?w=800",
        "source": "Mayo Clinic",
        "source_url": "https://www.mayoclinic.org",
        "article_url": "https://www.mayoclinic.org/diseases-conditions/type-2-diabetes/diagnosis-treatment/drc-20351199",
        "author": "Mayo Clinic Staff",
        "category": "Nutrition",
        "published_at": datetime.now() - timedelta(days=2),
        "tags": "diabetes,nutrition,guidelines"
    },
    {
        "title": "AI in Healthcare: Machine Learning Predicts Alzheimer's Risk Years Before Symptoms",
        "summary": "Machine learning models can now identify early risk factors for Alzheimer's disease years before clinical symptoms appear, analyze MRI scans with high accuracy, and classify Parkinson's disease into distinct subgroups—enabling proactive interventions and personalized treatment.",
        "image_url": "https://images.unsplash.com/photo-1576091160550-2173dba999ef?w=800",
        "source": "Medical News Today",
        "source_url": "https://www.medicalnewstoday.com",
        "article_url": "https://www.medicalnewstoday.com/articles/ai-predicts-alzheimers-disease-risk-years-before-symptoms",
        "author": "Medical News Today Editorial",
        "category": "AI in Healthcare",
        "published_at": datetime.now() - timedelta(days=3),
        "tags": "ai,machine learning,healthcare"
    },
    {
        "title": "WHO Declares Mpox a Public Health Emergency of International Concern",
        "summary": "On August 14, 2024, the WHO Director-General declared the mpox upsurge in the Democratic Republic of the Congo and neighboring countries a Public Health Emergency of International Concern, mobilizing global resources to contain the outbreak.",
        "image_url": "https://images.unsplash.com/photo-1584036561566-baf8f5f1b144?w=800",
        "source": "WHO",
        "source_url": "https://www.who.int",
        "article_url": "https://www.who.int/news/item/14-08-2024-who-director-general-declares-mpox-outbreak-a-public-health-emergency-of-international-concern",
        "author": "WHO Press Office",
        "category": "Public Health",
        "published_at": datetime.now() - timedelta(days=4),
        "tags": "who,public health,emergency"
    },
    {
        "title": "Personalized mRNA Cancer Vaccine Cuts Melanoma Recurrence Risk by 59%",
        "summary": "Phase 2b trial results presented at the 2026 ASCO Annual Meeting showed a personalized mRNA cancer vaccine combined with pembrolizumab (Keytruda) reduced the risk of distant metastasis in melanoma by 59% over 5 years compared to Keytruda alone.",
        "image_url": "https://images.unsplash.com/photo-1579154204601-01588f351e67?w=800",
        "source": "BMJ Oncology",
        "source_url": "https://www.bmj.com",
        "article_url": "https://jitc.bmj.com/content/12/8/e009940",
        "author": "BMJ Editorial Team",
        "category": "Clinical Trials",
        "published_at": datetime.now() - timedelta(days=5),
        "tags": "clinical trial,cancer,immunotherapy"
    },
    {
        "title": "The Critical Role of Sleep in Brain Health and Alzheimer's Prevention",
        "summary": "Research shows that during sleep the brain clears beta-amyloid plaques associated with Alzheimer's. Adults in their 50s and 60s who sleep fewer than seven hours have a higher risk of dementia. Seven to eight hours nightly is recommended for optimal cognitive health.",
        "image_url": "https://images.unsplash.com/photo-1541781774459-bb2af2f05b55?w=800",
        "source": "Harvard Health Publishing",
        "source_url": "https://www.health.harvard.edu",
        "article_url": "https://www.health.harvard.edu/mind-and-mood/sleep-and-mental-health",
        "author": "Harvard Health Editorial Team",
        "category": "Neurology",
        "published_at": datetime.now() - timedelta(days=6),
        "tags": "sleep,brain health,neurology"
    },
    {
        "title": "FDA Approves First Treatment for Niemann-Pick Disease Type C",
        "summary": "In September 2024, the FDA granted approval to Miplyffa (arimoclomol), the first-ever FDA-approved treatment for Niemann-Pick Disease Type C, offering new hope to patients with this rare lysosomal storage disease. A second drug, Aqneursa, was also authorized days later.",
        "image_url": "https://images.unsplash.com/photo-1579154204601-01588f351e67?w=800",
        "source": "U.S. Food & Drug Administration",
        "source_url": "https://www.fda.gov",
        "article_url": "https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-first-treatment-niemann-pick-disease-type-c",
        "author": "FDA Press Release",
        "category": "Genetics",
        "published_at": datetime.now() - timedelta(days=7),
        "tags": "genetics,drug approval,rare disease"
    },
    {
        "title": "Telemedicine Transforms Rural Healthcare Access: What's Next?",
        "summary": "Telemedicine has expanded access to specialists for rural populations, with teletherapy proving as effective as in-person therapy. Medicare telehealth coverage extended through 2024, and future integration of wearable monitoring devices promises to further bridge care gaps.",
        "image_url": "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?w=800",
        "source": "Medical News Today",
        "source_url": "https://www.medicalnewstoday.com",
        "article_url": "https://www.medicalnewstoday.com/articles/telehealth",
        "author": "Medical News Today Editorial",
        "category": "General Medicine",
        "published_at": datetime.now() - timedelta(days=8),
        "tags": "telemedicine,healthcare,technology"
    }
]

# Clear existing articles
db.query(Article).delete()

# Add sample articles
for article_data in sample_articles:
    article = Article(**article_data)
    db.add(article)

db.commit()
db.close()

print(f"Added {len(sample_articles)} sample articles to the database")
