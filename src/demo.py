"""Explainable keyword baseline for routing support tickets."""
import re
RULES={"billing":{"refund","invoice","payment","charge"},"access":{"login","password","account","locked"},"technical":{"error","crash","bug","slow"}}
def classify(text):
    tokens=set(re.findall(r"[a-z]+", text.lower()))
    counts={label:len(tokens & words) for label,words in RULES.items()}
    label=max(counts,key=counts.get)
    return {"queue":label if counts[label] else "human_review","scores":counts,"confidence":round(counts[label]/max(sum(counts.values()),1),2)}
if __name__=="__main__":
    for t in ["I was charged twice for my invoice","I cannot log in to my account","The app crashes with an error"]: print(t, "->", classify(t))
