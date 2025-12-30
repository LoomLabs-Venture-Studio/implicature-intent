import json
import sys
import os

# Add package source to path for example running without install
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from implicature_intent import analyze_intent

with open(os.path.join(os.path.dirname(__file__), 'sample_conversations.json')) as f:
    conversations = json.load(f)

print("=== Heuristic Analysis ===")
for conv in conversations:
    result = analyze_intent(conv["response"], conv["context"])
    print(f'[{conv["id"]}] Resp: "{conv["response"]}" -> {result["orientation"]} ({result["intent_type"]})')
    print(f'    Confidence: {result["confidence"]}, Evidence: {", ".join(result["evidence_phrases"])}')
