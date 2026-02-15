import re

def count_specific_word(text, search_word):
   
    if not text or not search_word:
        return 0

    pattern = r"\b" + re.escape(search_word.lower()) + r"\b"
    matches = re.findall(pattern, text.lower())
    return len(matches)


def identify_most_common_word(text):
    
    if not text:
        return None

    words = re.findall(r"[A-Za-z']+", text.lower())
    if not words:
        return None

    freq = {}
    for w in words:
        if w in freq:
            freq[w] += 1
        else:
            freq[w] = 1

    most_common = max(freq, key=freq.get)
    return most_common


def calculate_average_word_length(text):
   
    if not text:
        return 0

    words = re.findall(r"[A-Za-z']+", text)
    if not words:
        return 0

    total_length = sum(len(w) for w in words)
    average = total_length / len(words)
    return float(average)


def count_paragraphs(text):
   
    if text == "":
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())

    paragraphs = [p for p in paragraphs if p.strip()]

    return len(paragraphs) if paragraphs else 1


def count_sentences(text):
  
    if text == "":
        return 1

    parts = re.split(r"[.!?]+", text)

    sentences = [s for s in parts if s.strip()]

    return len(sentences) if sentences else 1


def main():
   
    file_name = "news_article.txt"  

    try:
        with open(file_name, "r", encoding="utf-8") as f:
            article_text = f.read()
    except FileNotFoundError:
        print("Could not find the article file. Please check the file name.")
        return


    if article_text.strip() == "":
        print("The article text is empty.")
    else:
        print("Article loaded successfully.\n")


    while True:
        search_word = input("Enter a word to count (or 'q' to quit): ").strip()
        if search_word.lower() == "q":
            break

        count = count_specific_word(article_text, search_word)
        print(f"The word '{search_word}' appears {count} time(s) in the article.\n")


    most_common = identify_most_common_word(article_text)
    print(f"Most common word in the article: {most_common}")

  
    avg_length = calculate_average_word_length(article_text)
    print(f"Average word length in the article: {avg_length:.2f}")

 
    paragraph_count = count_paragraphs(article_text)
    print(f"Number of paragraphs in the article: {paragraph_count}")

 
 
    sentence_count = count_sentences(article_text)
    print(f"Number of sentences in the article: {sentence_count}")


if __name__ == "__main__":
    main()
