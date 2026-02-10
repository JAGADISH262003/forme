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
        with open("docs/os.txt", "w") as f:
            f.write("An operating system (OS) is system software that manages computer hardware, software resources, and provides common services for computer programs.\n")

    rag = LowBitRAG(model="bitnet")
    rag.add_documents("docs/")

    print("Querying...")
    response = rag.query("Explain deadlock in operating systems")

    print("Answer:")
    print(response.answer)

    print("\nSources:")
    for s in response.sources:
        print(f"- {s.strip()}")

if __name__ == "__main__":
    main()
