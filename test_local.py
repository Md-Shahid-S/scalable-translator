from src.inference import translate_text
import time

# Test 1: Cold start (Should take a few seconds to download/load)
start = time.time()
print("Translating 'Hello world'...")
print("Result:", translate_text("Hello world, this is a scalable system."))
print(f"Time taken: {time.time() - start:.2f}s")

print("-" * 20)

# Test 2: Warm start (Should be instant because of caching)
start = time.time()
print("Translating 'Machine learning is fun'...")
print("Result:", translate_text("Machine learning is fun when it works."))
print(f"Time taken: {time.time() - start:.2f}s")