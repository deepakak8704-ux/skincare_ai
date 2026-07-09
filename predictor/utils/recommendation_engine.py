DISEASE_DATA = {
    "Acne": ["Salicylic Acid Cleanser", "Benzoyl Peroxide Gel"],
    "Rosacea": ["Azelaic Acid Cream", "Gentle Cleanser"],
    "Melasma": ["Vitamin C Serum", "Sunscreen SPF50"],
    "Eczema": ["Ceramide Moisturizer", "Hydrocortisone Cream"],
    "Dandruff": ["Ketoconazole Shampoo", "Zinc Shampoo"],
    "Alopecia": ["Minoxidil 5%", "Biotin Supplement"],
    "Scalp_Psoriasis": ["Coal Tar Shampoo", "Salicylic Treatment"],
    "Healthy_Face": ["Gentle Cleanser", "Moisturizer", "Sunscreen"]
}

def get_recommendation(disease):
    return DISEASE_DATA.get(disease, [])