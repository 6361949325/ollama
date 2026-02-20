from rag_logic import RAGBackend
import sys

try:
    print("Attempting to initialize RAGBackend...")
    backend = RAGBackend()
    print("Backend initialized successfully!")
    
    # Try a simple query without document (should fallback to direct LLM)
    print("Testing simple query (fallback mode)...")
    res = backend.query("Hi, are you working?")
    print(f"Response: {res}")
    
except Exception as e:
    print(f"Error occurred: {e}", file=sys.stderr)
    sys.exit(1)
