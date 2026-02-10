import os
import sys

# Ensure we can import lowbitragg if running from examples/ directory without installation
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from lowbitragg import LowBitRAG

def main():
    # Setup dummy docs if not present (for demonstration)
    if not os.path.exists("docs"):
        print("Creating dummy docs directory...")
        os.makedirs("docs")
        with open("docs/deadlock.txt", "w") as f:
            f.write("Deadlock describes a situation where two or more threads are blocked forever, waiting for each other.\n")
            f.write("The four necessary conditions for deadlock are mutual exclusion, hold and wait, no preemption, and circular wait.\n")
            # Add some "noise" (short, repetitive text) to test filtering
            f.write("Block. Wait. Block. Wait.\n")
        with open("docs/os.txt", "w") as f:
            f.write("An operating system (OS) is system software that manages computer hardware, software resources, and provides common services for computer programs.\n")
            f.write("The kernel is the core component of an OS.\n")

    rag = LowBitRAG(model="bitnet")
    rag.add_documents("docs/")

    question = "Explain deadlock conditions"
    print(f"User Query: {question}")
    print("-" * 40)

    # Demonstrate standard query
    print("Strategy: Direct")
    response_direct = rag.query(question, strategy="direct")
    print(f"Answer:\n{response_direct.answer}\n")
    print(f"Sources Used: {len(response_direct.sources)}")
    print(f"Latency: {response_direct.latency_ms:.2f}ms | Memory: {response_direct.memory_mb:.2f}MB")

    print("-" * 40)

    # Demonstrate Chain of Thought
    print("Strategy: Chain of Thought (CoT)")
    response_cot = rag.query(question, strategy="cot")
    print(f"Answer:\n{response_cot.answer}\n")
    print(f"Sources Used: {len(response_cot.sources)}")
    print(f"Latency: {response_cot.latency_ms:.2f}ms | Memory: {response_cot.memory_mb:.2f}MB")

if __name__ == "__main__":
    main()
