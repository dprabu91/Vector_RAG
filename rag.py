import re
from langchain_openai import OpenAI, OpenAIEmbeddings
from langchain_chroma import Chroma
from scoring import final_match_score

DB_DIR = "vector_db"

def extract(text, field):
    match = re.search(f"{field}:\s*(.*)", text)
    return match.group(1).strip() if match else ""

def find_matches(user, k=3):
    embeddings = OpenAIEmbeddings()

    db = Chroma(
        persist_directory=DB_DIR,
        embedding_function=embeddings
    )

    # Build query from user interests + looking for
    query = f"Interests: {user['interests']}\nLooking for: {user['looking_for']}"

    results = db.similarity_search_with_score(query, k=k)

    llm = OpenAI(
        model="gpt-4o-mini",
        temperature=0.7
    )

    matches = []

    for doc, distance in results:
        semantic = (1 - distance) * 100

        p_age = int(extract(doc.page_content, "Age") or 25)
        p_loc = extract(doc.page_content, "Location")
        p_intent = extract(doc.page_content, "Looking for")

        score = final_match_score(
            semantic,
            user["age"],
            p_age,
            user["location"],
            p_loc,
            user["looking_for"],
            p_intent
        )

        prompt = f"""
                User Profile:
                {user}

                Candidate Profile:
                {doc.page_content}

                Explain why they are compatible romantically.
                """

        # ✅ Correct LLM usage
        response = llm.generate([prompt])
        explanation_text = response.generations[0][0].text

        matches.append({
            "score": score,
            "profile": doc.page_content,
            "explanation": explanation_text
        })

    return sorted(matches, key=lambda x: x["score"], reverse=True)
