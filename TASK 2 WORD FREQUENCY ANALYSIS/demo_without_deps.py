#!/usr/bin/env python3
"""
Demo script for MapReduce word frequency analysis (without external dependencies).
This script demonstrates the core functionality using only Python standard library.
"""

import re
import threading
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
import time


class MapReduce:
    """Implementation of MapReduce paradigm for word frequency analysis."""
    
    def __init__(self, num_workers=4):
        """Initialize MapReduce with specified number of worker threads."""
        self.num_workers = num_workers
        self.lock = threading.Lock()
    
    def map_function(self, text_chunk):
        """
        Map function: splits text into words and returns (word, 1) pairs.
        
        Args:
            text_chunk (str): A chunk of text to process
            
        Returns:
            list: List of (word, 1) tuples
        """
        # Clean and split text into words
        words = re.findall(r'\b[a-zA-Z]+\b', text_chunk.lower())
        return [(word, 1) for word in words]
    
    def reduce_function(self, word_counts):
        """
        Reduce function: aggregates word counts.
        
        Args:
            word_counts (list): List of (word, count) tuples
            
        Returns:
            dict: Dictionary with word as key and total count as value
        """
        result = defaultdict(int)
        for word, count in word_counts:
            result[word] += count
        return result
    
    def process_text(self, text):
        """
        Process text using MapReduce paradigm.
        
        Args:
            text (str): Input text to analyze
            
        Returns:
            dict: Word frequency dictionary
        """
        # Split text into chunks for parallel processing
        chunk_size = max(1, len(text) // self.num_workers)
        text_chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
        
        print(f"Split text into {len(text_chunks)} chunks for parallel processing")
        
        # Map phase: process chunks in parallel
        mapped_results = []
        with ThreadPoolExecutor(max_workers=self.num_workers) as executor:
            future_to_chunk = {executor.submit(self.map_function, chunk): chunk 
                             for chunk in text_chunks}
            
            for future in as_completed(future_to_chunk):
                chunk_result = future.result()
                mapped_results.extend(chunk_result)
                print(f"Processed chunk with {len(chunk_result)} word occurrences")
        
        # Reduce phase: aggregate results
        print("Aggregating results in reduce phase...")
        final_counts = self.reduce_function(mapped_results)
        
        return final_counts


def filter_common_words(word_counts, min_length=3, exclude_words=None):
    """
    Filter word counts to remove common words and short words.
    
    Args:
        word_counts (dict): Dictionary of word counts
        min_length (int): Minimum word length to include
        exclude_words (set): Set of words to exclude
        
    Returns:
        dict: Filtered word counts
    """
    if exclude_words is None:
        exclude_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
            'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
            'should', 'may', 'might', 'can', 'this', 'that', 'these', 'those',
            'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 'her',
            'us', 'them', 'my', 'your', 'his', 'her', 'its', 'our', 'their'
        }
    
    filtered_counts = {}
    for word, count in word_counts.items():
        if (len(word) >= min_length and 
            word.lower() not in exclude_words and
            not word.isdigit()):
            filtered_counts[word] = count
    
    return filtered_counts


def display_results(word_counts, filtered_counts):
    """Display analysis results in a formatted way."""
    print("\n" + "=" * 60)
    print("ANALYSIS RESULTS")
    print("=" * 60)
    
    print(f"Total unique words found: {len(word_counts):,}")
    print(f"Words after filtering: {len(filtered_counts):,}")
    
    if filtered_counts:
        # Display top words
        top_words = sorted(filtered_counts.items(), key=lambda x: x[1], reverse=True)[:10]
        print("\nTop 10 most frequent words:")
        print("-" * 40)
        for i, (word, count) in enumerate(top_words, 1):
            print(f"{i:2d}. {word:20s}: {count:6d}")
        
        # Show some statistics
        total_words = sum(filtered_counts.values())
        print(f"\nTotal word occurrences: {total_words:,}")
        if filtered_counts:
            avg_frequency = total_words / len(filtered_counts)
            print(f"Average frequency per word: {avg_frequency:.1f}")
    else:
        print("No words found after filtering.")


def demo_mapreduce():
    """Demonstrate MapReduce functionality with sample texts."""
    print("MapReduce Word Frequency Analysis Demo")
    print("=" * 50)
    print("This demo shows the core functionality without external dependencies.")
    print("For full functionality (URL download, visualization), install requirements.txt")
    print()
    
    # Sample texts for demonstration
    sample_texts = [
        ("Short text", "Python is a programming language. Python is popular."),
        ("Medium text", """
        The quick brown fox jumps over the lazy dog. This pangram contains every letter.
        Python programming is fun and educational. Learning Python helps develop skills.
        Data analysis with Python is powerful. Machine learning uses Python extensively.
        """),
        ("Long text", """
        Python is a high-level, interpreted programming language. Python was created by Guido van Rossum.
        Python is known for its simplicity and readability. Python supports multiple programming paradigms.
        Python has a large standard library. Python is widely used in data science and machine learning.
        Python is popular for web development. Python is excellent for beginners and experts alike.
        The Python community is large and supportive. Many libraries and frameworks are available.
        Python's syntax is clean and readable. Python emphasizes code readability and simplicity.
        Python is used by companies like Google, Facebook, and Netflix. Python is taught in schools worldwide.
        """ * 3)  # Repeat to make it longer
    ]
    
    for text_name, text in sample_texts:
        print(f"\n{'='*20} {text_name} {'='*20}")
        print(f"Text length: {len(text):,} characters")
        
        # Process with different numbers of workers
        for workers in [1, 2, 4]:
            print(f"\n--- Processing with {workers} worker(s) ---")
            start_time = time.time()
            
            mapreduce = MapReduce(num_workers=workers)
            word_counts = mapreduce.process_text(text)
            
            processing_time = time.time() - start_time
            print(f"Processing time: {processing_time:.3f} seconds")
            
            # Filter and display results
            filtered_counts = filter_common_words(word_counts)
            display_results(word_counts, filtered_counts)
            
            print(f"Performance: {len(text)/processing_time:.0f} chars/second")


def show_installation_instructions():
    """Show how to install dependencies for full functionality."""
    print("\n" + "=" * 60)
    print("INSTALLATION INSTRUCTIONS")
    print("=" * 60)
    print("To enable full functionality (URL download, visualization):")
    print()
    print("1. Install dependencies:")
    print("   pip install -r requirements.txt")
    print()
    print("2. Run the main script:")
    print("   python word_frequency_analyzer.py")
    print()
    print("3. Or run the test script:")
    print("   python test_script.py")
    print()
    print("Dependencies include:")
    print("  - requests: for downloading text from URLs")
    print("  - matplotlib: for creating visualizations")
    print("  - beautifulsoup4: for parsing HTML content")
    print("  - lxml: for fast XML/HTML parsing")


if __name__ == "__main__":
    try:
        demo_mapreduce()
        show_installation_instructions()
        print("\nDemo completed successfully!")
    except Exception as e:
        print(f"Error during demo: {e}")
        print("This demo uses only Python standard library and should work without issues.")
