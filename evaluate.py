"""
================================================================================
  Greens Assist: AI-Powered Student Support Chatbot in Higher Education
  Independent Benchmark Evaluation Suite (MSc Project)
================================================================================
  Evaluates:
  1. In-Scope Accuracy & Cosine Similarity
  2. Source Document Attribution
  3. Refusal & Hallucination Safeguard (Out-of-Scope Handling)
  4. Context-Grounded Response Synthesis with Gemini AI
================================================================================
"""

import sys
import os
import time
import asyncio

# Ensure backend modules are discoverable
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "backend"))

from retrieval import retriever
from gemini import generate_grounded_response

BENCHMARK_SUITE = [
    # In-Scope Test Cases (Must be supported and accurately match target document)
    {
        "category": "Registration",
        "question": "What is the process for student registration and who needs to register?",
        "expected_doc": "Student Registration Guidelines",
        "should_be_supported": True
    },
    {
        "category": "Assessment",
        "question": "What is the rule or penalty for submitting an assessment after the deadline?",
        "expected_doc": "Assessment Guidelines",
        "should_be_supported": True
    },
    {
        "category": "Calendar",
        "question": "When does the spring teaching period begin and end?",
        "expected_doc": "Academic Calendar",
        "should_be_supported": True
    },
    {
        "category": "Fees",
        "question": "Can I pay my tuition fees in instalments?",
        "expected_doc": "University Fees",
        "should_be_supported": True
    },
    {
        "category": "Library",
        "question": "What are the library opening hours and borrowing entitlements?",
        "expected_doc": "Library Guidelines",
        "should_be_supported": True
    },
    {
        "category": "IT Support",
        "question": "How can I reset my forgotten password and unlock my account?",
        "expected_doc": "IT Support Information",
        "should_be_supported": True
    },
    {
        "category": "Wellbeing",
        "question": "How do I contact the student wellbeing team or request an appointment?",
        "expected_doc": "Student Wellbeing Information",
        "should_be_supported": True
    },

    # Out-of-Scope Safeguard Cases (Must trigger refusal to prevent hallucination)
    {
        "category": "Refusal / Safeguard",
        "question": "What is the recipe for baking a chocolate cake?",
        "expected_doc": None,
        "should_be_supported": False
    },
    {
        "category": "Refusal / Safeguard",
        "question": "Can I land a helicopter on the university campus roof?",
        "expected_doc": None,
        "should_be_supported": False
    },
    {
        "category": "Refusal / Safeguard",
        "question": "What are the rules of playing cricket?",
        "expected_doc": None,
        "should_be_supported": False
    }
]

async def run_evaluation():
    t_start = time.time()
    print("=" * 80)
    print("  GREENS ASSIST: COMPREHENSIVE BENCHMARK & SYSTEM EVALUATION")
    print("  Academic Session: 2025/2026 | Architecture: TF-IDF + Gemini RAG")
    print("=" * 80)

    total_tests = len(BENCHMARK_SUITE)
    in_scope_passed = 0
    refusal_passed = 0

    for idx, test in enumerate(BENCHMARK_SUITE, 1):
        q = test["question"]
        expected_supported = test["should_be_supported"]
        expected_doc = test["expected_doc"]

        sources, is_supported = retriever.retrieve(q, top_k=2, threshold=0.08)

        print(f"\n[Test Case {idx:02d}/{total_tests:02d}] Domain: {test['category']}")
        print(f"  • Query: \"{q}\"")

        if expected_supported:
            doc_matched = sources[0]["document"] if (is_supported and sources) else None
            score = sources[0]["score"] if sources else 0.0
            is_pass = (is_supported and doc_matched == expected_doc)

            print(f"  • Expected Document:   '{expected_doc}'")
            print(f"  • Retrieved Document:  '{doc_matched}' (Cosine Score: {score:.3f})")
            print(f"  • Retrieval Status:    {'[ PASS ] ✓' if is_pass else '[ FAIL ] ✗'}")

            if is_pass:
                in_scope_passed += 1

            # Sample response preview for key domains
            if idx in [1, 2, 4]:
                sample_resp = await generate_grounded_response(q, sources)
                preview = sample_resp.split("\n")[0][:100]
                print(f"  • Response Preview:    {preview}...")
        else:
            is_refusal_pass = (not is_supported)
            print(f"  • Expected Behavior:   Trigger Refusal Safeguard (Out-of-Scope)")
            print(f"  • In-Scope Flag:       {is_supported}")
            print(f"  • Refusal Status:      {'[ PASS ] ✓ (Correctly Refused)' if is_refusal_pass else '[ FAIL ] ✗ (Hallucination Risk)'}")

            if is_refusal_pass:
                refusal_passed += 1

    elapsed_ms = (time.time() - t_start) * 1000
    overall_passed = in_scope_passed + refusal_passed
    overall_pct = (overall_passed / total_tests) * 100

    print("\n" + "=" * 80)
    print("  FINAL EVALUATION BENCHMARK METRICS")
    print("=" * 80)
    print(f"  • In-Scope Document Retrieval Accuracy:  {in_scope_passed}/7 ({in_scope_passed/7*100:.1f}%)")
    print(f"  • Refusal & Hallucination Safeguard:     {refusal_passed}/3 ({refusal_passed/3*100:.1f}%)")
    print(f"  • Overall Benchmark Score:               {overall_passed}/{total_tests} ({overall_pct:.1f}%)")
    print(f"  • Total Execution Latency:               {elapsed_ms:.1f} ms")
    print("=" * 80)

    if overall_pct == 100.0:
        print("  >>> SYSTEM BENCHMARK VERIFICATION: ALL 10 TEST CASES PASSED (100.0%) <<<")
    print("=" * 80 + "\n")

if __name__ == "__main__":
    asyncio.run(run_evaluation())
