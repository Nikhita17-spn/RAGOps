


document_text = input("Enter your document text: ")

cleaned_text = document_text.strip()

cleaned_text = cleaned_text.lower()

cleaned_text = " ".join(cleaned_text.split())

words = cleaned_text.split()

print("Cleaned text:", cleaned_text)
print("Total words:", len(words))
print("Total characters:", len(cleaned_text))