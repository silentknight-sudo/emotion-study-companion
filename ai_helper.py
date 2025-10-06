try:
    from transformers import pipeline
    transformer_available = True
except ImportError:
    transformer_available = False

# Simple rule-based notes system fallback
notes_db = {
    "math": {
        "pythagorean theorem": "In a right triangle, the square of the hypotenuse is equal to the sum of the squares of the other two sides.",
        "quadratic formula": "The solutions to ax^2 + bx + c = 0 are given by (-b ± sqrt(b^2 - 4ac)) / 2a."
    },
    "science": {
        "photosynthesis": "Photosynthesis is the process by which green plants use sunlight to synthesize foods from carbon dioxide and water.",
        "gravity": "Gravity is a force that attracts two bodies toward each other."
    }
}

def get_answer(query):
    if transformer_available:
        try:
            nlp = pipeline("question-answering")
            # For demo, use a fixed context
            context = "Math: Pythagorean theorem states that in a right triangle, the square of the hypotenuse is equal to the sum of the squares of the other two sides. Quadratic formula: (-b ± sqrt(b^2 - 4ac)) / 2a. Science: Photosynthesis is the process by which green plants use sunlight to synthesize foods from carbon dioxide and water. Gravity is a force that attracts two bodies toward each other."
            result = nlp(question=query, context=context)
            return result['answer']
        except Exception as e:
            print(f"Error in transformer QA: {e}")
            return "Sorry, I am unable to answer that question right now."
    else:
        # Rule-based fallback
        query_lower = query.lower()
        for subject in notes_db:
            for topic in notes_db[subject]:
                if topic in query_lower:
                    return notes_db[subject][topic]
        return "Sorry, I don't have information on that topic. Try asking about Math or Science basics."
