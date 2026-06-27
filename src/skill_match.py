AI_SKILLS = [
    "Python",
    "FAISS",
    "Milvus",
    "Pinecone",
    "Embeddings",
    "Fine-tuning LLMs",
    "LoRA",
    "PEFT",
    "NLP",
    "Vector Database",
    "OpenSearch"
]

def calculate_skill_score(candidate):

    skills = [
        skill["name"].lower()
        for skill in candidate.get("skills", [])
    ]

    matches = 0

    for skill in AI_SKILLS:
        if skill.lower() in skills:
            matches += 1

    return matches / len(AI_SKILLS)