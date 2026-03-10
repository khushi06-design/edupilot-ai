def generate_quiz(text):

    sentences = text.split(".")

    questions = []

    for sentence in sentences[:5]:

        sentence = sentence.strip()

        if sentence:

            question = "Explain this concept: " + sentence

            questions.append(question)

    return questions