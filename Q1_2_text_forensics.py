# Name: Mahboob Alam
# Roll Number: RU-25-10765
# Unit: 1
# Question Number: 1.2

import re
from collections import Counter

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
counts = {
    "Uppercase": sum(ch.isupper() for ch in paragraph),
    "Lowercase": sum(ch.islower() for ch in paragraph),
    "Digits": sum(ch.isdigit() for ch in paragraph),
    "Special symbols": sum(not ch.isalnum() and not ch.isspace() for ch in paragraph),
    "Spaces": sum(ch.isspace() for ch in paragraph),
}
palindromes = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
reversed_words = [w[::-1] for w in words]

def mask_sensitive(text):
    # Mask email addresses and phone-like digit sequences in the preview.
    text = re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
                  lambda m: m.group(0)[:2] + "***@" + m.group(0).split("@")[-1], text)
    return re.sub(r"\b\d{7,}\b", lambda m: "*" * (len(m.group(0)) - 2) + m.group(0)[-2:], text)

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password),
]

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Character count:", len(paragraph))
for label, value in counts.items():
    print(f"{label}: {value}")
print("Palindrome words:", palindromes or "None")
print("Reversed words:", reversed_words)
print("Masked preview:", mask_sensitive(paragraph[:160]))
print("\n--- PASSWORD AUDIT ---")
for i, passed in enumerate(rules, 1):
    print(f"Rule {i}: {'PASS' if passed else 'FAIL'}")
print(f"Password strength: {sum(rules)}/5")
