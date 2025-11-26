import sys
from index import index
# from llama_index.core import QueryEngine
# from llama_index.core.query_engine import QueryEngine
# from llama_index.core.base.base_query_engine import BaseQueryEngine

if len(sys.argv) < 2:
    print("Usage: python query.py \"Your question here\"")
    sys.exit(1)

question = " ".join(sys.argv[1:])

query_engine = index.as_query_engine(similarity_top_k=4)
response = query_engine.query(question)

print("\nQUESTION:", question)
print("\nANSWER:")
print(response.response)
print("\nSOURCES:")
for node in response.source_nodes:
    print(f"  • {node.node.metadata['file_name']} (score: {node.score:.3f})")