"""Διάλεξη 11: πόσο μεγαλώνει το κόστος μιας συνομιλίας, γύρο-γύρο.

Γράφετε ερωτήσεις και η Πυθία απαντά. Σε κάθε γύρο στέλνουμε ΟΛΟ το ιστορικό.
Με «τέλος» βγαίνει ο πίνακας: πόσα tokens εισόδου θα στέλναμε σε κάθε γύρο με τρεις στρατηγικές μνήμης.
  full    = όλο το ιστορικό (αυτό που κάνουμε εδώ)
  window  = οι οδηγίες και μόνο τα 6 τελευταία μηνύματα
  summary = οι οδηγίες, τα 4 τελευταία μηνύματα και μια σύνοψη των παλιών (~100 tokens)
Τα window και summary δεν στέλνονται: τα μετράμε μόνο, για σύγκριση.

Χρήση:  python growth.py                    (το βασικό μοντέλο)
        python growth.py --local            (το τοπικό μοντέλο του Ollama)
        python growth.py --model <μοντέλο>  (οποιοδήποτε άλλο μοντέλο)
"""
import os
import sys
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv("settings.env"))
load_dotenv(override=True)
from litellm import completion, token_counter, get_model_info
import litellm
litellm.suppress_debug_info = True

args = sys.argv[1:]
model = os.getenv("MODEL", "anthropic/claude-haiku-5-5")
if "--local" in args:
    model = os.getenv("MODEL_LOCAL", "ollama_chat/gemma3:4b")
if "--model" in args:
    model = args[args.index("--model") + 1]

history = [{"role": "system", "content": "Είσαι η Πυθία, βοηθός του e-shop «Μπρίκι». Απαντάς σύντομα, σε 2-3 προτάσεις, στα ελληνικά."}]
rows = []

print(f"Μοντέλο: {model} · γράψτε «τέλος» για τα αποτελέσματα.\n")
while True:
    question = input("Εσύ:  ")
    if question.lower().strip() in ("τέλος", "τελος", "end", "exit", "quit"):
        break
    history.append({"role": "user", "content": question})
    full = token_counter(model=model, messages=history)
    window = token_counter(model=model, messages=[history[0]] + history[1:][-6:])
    summary = token_counter(model=model, messages=[history[0]] + history[-4:]) + 100 if len(rows) >= 4 else full
    rows.append((full, window, summary))
    resp = completion(model=model, messages=history, num_retries=3)
    answer = resp.choices[0].message.content
    history.append({"role": "assistant", "content": answer})
    print(f"Πυθία: {answer}\n   [γύρος {len(rows)} · είσοδος {resp.usage.prompt_tokens} tokens]\n")

if not rows:
    sys.exit()
print(f"\n{'Γύρος':>5} {'full':>8} {'window':>8} {'summary':>8}   (tokens εισόδου ανά γύρο)")
for turn, (full, window, summary) in enumerate(rows, 1):
    if turn <= 10 or turn % 10 == 0 or turn == len(rows):
        print(f"{turn:>5} {full:>8} {window:>8} {summary:>8}")
totals = [sum(column) for column in zip(*rows)]
print(f"\n{'Σύνολο':>5} {totals[0]:>8} {totals[1]:>8} {totals[2]:>8}")
try:
    price = 0 if model.startswith("ollama") else get_model_info(model)["input_cost_per_token"]
except Exception:
    price = 0
print(f"$ ανά 1.000 συνομιλίες: full {totals[0] * price * 1000:.2f} | window {totals[1] * price * 1000:.2f} | summary {totals[2] * price * 1000:.2f}")
