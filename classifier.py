import re

def classify_question(question: str) -> str:
    # Check for math expressions (digits and operators)
    if re.search(r'\d+\s*[\+\-\*/]\s*\d+', question):
        return "math"
    # Check for opinion-type keywords
    elif any(word in question.lower() for word in ["think", "feel", "believe", "better", "worse", "prefer"]):
        return "opinion"
    else:
        return "factual"

def main():
    while True:
        user_input = input("Ask me something (or type 'quit'): ")
        if user_input.lower() == "quit":
            break
        category = classify_question(user_input)
        print(f"Category: {category}\n")

if __name__ == "__main__":
    main()
