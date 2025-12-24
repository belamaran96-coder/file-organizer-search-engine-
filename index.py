import os
import pickle
from collections import defaultdict
from utils import tokenize, file_hash

class Indexer:
    def __init__(self):
        # The main map: term -> { doc_id: frequency }
        self.inverted_index = defaultdict(dict)
        # Keeps track of how many docs contain a term (for math later)
        self.doc_freq = defaultdict(int)
        # Maps ID (0, 1, 2) back to file path "docs/file.txt"
        self.documents = {}
        # Stores file hashes to avoid re-indexing unchanged files
        self.file_hashes = {}

    def index_directory(self, directory):
        print(f"Scanning directory: {directory}...")
        
        doc_id = len(self.documents)

        for root, _, files in os.walk(directory):
            for name in files:
                if name.endswith(".txt"):
                    path = os.path.join(root, name)
                    
                    # Optimization: Skip file if it hasn't changed
                    current_hash = file_hash(path)
                    if path in self.file_hashes and self.file_hashes[path] == current_hash:
                        continue 

                    self.file_hashes[path] = current_hash
                    self.documents[doc_id] = path

                    # Read the file
                    try:
                        with open(path, "r", encoding="utf-8") as f:
                            tokens = tokenize(f.read())
                    except UnicodeDecodeError:
                        print(f"Skipping {name} (encoding error)")
                        continue

                    # Count word frequency in this file
                    tf = defaultdict(int)
                    for t in tokens:
                        tf[t] += 1

                    # Add to the global index
                    for term, freq in tf.items():
                        self.inverted_index[term][doc_id] = freq
                        self.doc_freq[term] += 1

                    doc_id += 1
        
        print(f"Indexing complete. Total documents: {len(self.documents)}")

    def save(self, path="index.pkl"):
        """Saves the index to disk so we don't lose it."""
        with open(path, "wb") as f:
            pickle.dump(self, f)

    @staticmethod
    def load(path="index.pkl"):
        """Loads the index from disk."""
        with open(path, "rb") as f:
            return pickle.load(f)
