"""Διάλεξη 11, άνοιγμα: το μοντέλο δεν θυμάται τίποτα. Η «μνήμη» είναι δική μας δουλειά.

Πληκτρολογείτε δύο μηνύματα. Π.χ. πρώτο: «Γεια, με λένε Μαρία και έχω τη μηχανή ΜΠ-001.»
και δεύτερο: «Πώς με λένε και ποια μηχανή έχω;»

Χρήση:  python forget.py                              (χωρίς μνήμη: η δεύτερη ερώτηση πάει μόνη της)
        python forget.py --use_memory                 (με μνήμη: στέλνουμε και την πρώτη ερώτηση με την απάντησή της)
        python forget.py --model_local                (το τοπικό μοντέλο του Ollama)
        python forget.py --model_local --use_memory   (τοπικό μοντέλο, με μνήμη)
        python forget.py --model gemini/gemini-2.5-flash   (οποιοδήποτε άλλο μοντέλο)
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
use_memory = "--use_memory" in args
model = os.getenv("MODEL", "anthropic/claude-haiku-5-5")
if "--model_local" in args:
    model = os.getenv("MODEL_LOCAL", "ollama_chat/gemma3:4b")
if "--model" in args:
    model = args[args.index("--model") + 1]

system = {"role": "system", "content": "Είσαι η Πυθία, βοηθός του e-shop «Μπρίκι». Απαντάς σύντομα, σε 2-3 προτάσεις, στα ελληνικά."}


def send(messages):
    resp = completion(model=model, messages=messages, num_retries=3)
    answer = resp.choices[0].message.content.strip()
    print("Πυθία:", answer, f"   [είσοδος {resp.usage.prompt_tokens} tokens]\n")
    return answer


print(f"Μοντέλο: {model} · μνήμη: {'ναι' if use_memory else 'όχι'}\n")
first = {"role": "user", "content": input("Εσύ:  ")}
reply = send([system, first])
second = {"role": "user", "content": input("Εσύ:  ")}
if use_memory:
    messages = [system, first, {"role": "assistant", "content": reply}, second]
else:
    messages = [system, second]
send(messages)
