"""Διάλεξη 11: τι γίνεται όταν το κείμενο δεν χωράει στο context του τοπικού μοντέλου.

Στέλνουμε όλο τον κατάλογο (~12.000 tokens για το gemma3) στο Ollama,
σε κομμάτια, σαν μια μεγάλη συνομιλία, και ρωτάμε για το ΠΡΩΤΟ προϊόν του.
Αν δεν χωράει, το Ollama πετά σιωπηλά τα πρώτα μηνύματα (εκεί είναι η ΜΠ-001)
και το μοντέλο απαντά λάθος, ΧΩΡΙΣ σφάλμα. Με --ctx 16384 χωράει και απαντά σωστά.
(Αν όλος ο κατάλογος πήγαινε σε ΕΝΑ μήνυμα, το Ollama δεν μπορεί να το κόψει και βγάζει σφάλμα.)

Χρήση:  python context_limit.py
        python context_limit.py --ctx 16384     (μεγαλύτερο context: θέλει περισσότερη μνήμη RAM)
        python context_limit.py --model <μοντέλο>
"""
import os
import sys
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv("settings.env"))
load_dotenv(override=True)
from litellm import completion
import litellm
litellm.suppress_debug_info = True

args = sys.argv[1:]
model = os.getenv("MODEL_LOCAL", "ollama_chat/gemma3:4b")
if "--model" in args:
    model = args[args.index("--model") + 1]
extra = {}
if "--ctx" in args:
    extra["num_ctx"] = int(args[args.index("--ctx") + 1])

catalog = open("katalogos.txt", encoding="utf-8").read()
question = "Πόσο κοστίζει το προϊόν με κωδικό ΜΠ-001; Απάντησε μόνο με την τιμή."
lines = catalog.splitlines()
messages = []
for start in range(0, len(lines), 15):
    part = "\n".join(lines[start:start + 15])
    messages.append({"role": "user", "content": "Μέρος του καταλόγου:\n" + part})
    messages.append({"role": "assistant", "content": "Το κράτησα."})
messages.append({"role": "user", "content": question})

limit = extra.get("num_ctx", "η προεπιλογή του Ollama")
print(f"Μοντέλο: {model} · context: {limit}")

try:
    resp = completion(model=model, messages=messages, **extra)
except Exception as e:
    print("Σφάλμα:", str(e).splitlines()[0])
    print("→ Το κείμενο δεν χώρεσε και το Ollama το είπε. Δοκιμάστε --ctx 16384.")
    sys.exit()

read = resp.usage.prompt_tokens
answer = resp.choices[0].message.content.strip()
print(f"Το μοντέλο διάβασε {read}.")
print(f"Απάντηση: {answer}   (σωστό: 349.00 €)")
if "349" not in answer:
    print("→ Το κείμενο δεν χώρεσε. Η αρχή του κόπηκε ΧΩΡΙΣ σφάλμα, άρα το μοντέλο δεν είδε την ΜΠ-001.")
