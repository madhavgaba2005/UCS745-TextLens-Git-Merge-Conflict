"""
TextLens - Command Line Text Analyzer
UCS 745 Cloud & DevOps Lab Project | Madhav Gaba (102316028)
"""
import re
import sys


# --- Core Analysis Operations ---
def word_count(text: str) -> int:
    return len(re.findall(r"\b\w+\b", text))


def char_count(text: str, include_spaces: bool = True) -> int:
    return len(text) if include_spaces else len(re.sub(r"\s", "", text))


def sentence_count(text: str) -> int:
    return len([s for s in re.split(r"[.!?]+", text) if s.strip()])


# --- Insight Operations (feature/text-insights) ---
def top_word(text: str) -> str:
    words = re.findall(r"\b\w+\b", text.lower())
    if not words:
        raise ValueError("Error: Text contains no words.")
    return max(set(words), key=lambda w: (words.count(w), w))


def reading_time(text: str, wpm: int = 200) -> float:
    return round(word_count(text) / wpm, 2)


# Dispatcher: maps a command name to its analysis function
def analyze(command: str, text: str):
    if command == "words": return word_count(text)
    elif command == "chars": return char_count(text)
    elif command == "sentences": return sentence_count(text)
    elif command == "topword": return top_word(text)
    elif command == "readtime": return reading_time(text)
    raise ValueError(f"Unknown command: {command}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python textlens.py <command> \"<text>\"")
        sys.exit(1)
    print(analyze(sys.argv[1], sys.argv[2]))
