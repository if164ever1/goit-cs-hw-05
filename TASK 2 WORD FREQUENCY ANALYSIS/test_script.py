#!/usr/bin/env python3
"""
Test script for MapReduce word frequency analysis.
This script demonstrates the functionality with sample text data.
"""

from word_frequency_analyzer import MapReduce, filter_common_words, visualize_top_words


def test_mapreduce():
    """Test the MapReduce functionality with sample text."""
    print("Testing MapReduce Word Frequency Analysis")
    print("=" * 50)
    
    # Sample text for testing
    sample_text = """
    Python is a high-level programming language. Python was created by Guido van Rossum.
    Python is known for its simplicity and readability. Python supports multiple programming paradigms.
    Python has a large standard library. Python is widely used in data science and machine learning.
    Python is popular for web development. Python is excellent for beginners.
    """
    
    print(f"Sample text length: {len(sample_text)} characters")
    
    # Initialize MapReduce with 2 workers
    mapreduce = MapReduce(num_workers=2)
    
    # Process the text
    print("\nProcessing text with MapReduce...")
    word_counts = mapreduce.process_text(sample_text)
    
    print(f"Raw word counts: {word_counts}")
    
    # Filter common words
    filtered_counts = filter_common_words(word_counts)
    print(f"Filtered word counts: {filtered_counts}")
    
    # Display top words
    if filtered_counts:
        top_words = sorted(filtered_counts.items(), key=lambda x: x[1], reverse=True)
        print("\nTop words by frequency:")
        for i, (word, count) in enumerate(top_words, 1):
            print(f"{i:2d}. {word:15s}: {count:6d}")
        
        # Create visualization
        print("\nGenerating visualization...")
        visualize_top_words(filtered_counts, top_n=5, 
                          title="Top 5 Most Frequent Words (Test Data)")
    else:
        print("No words found after filtering.")


def test_with_larger_text():
    """Test with a larger text sample."""
    print("\n" + "=" * 50)
    print("Testing with larger text sample")
    print("=" * 50)
    
    # Larger sample text
    larger_text = """
    The quick brown fox jumps over the lazy dog. This pangram contains every letter of the alphabet.
    Python programming is fun and educational. Learning Python helps develop problem-solving skills.
    Data analysis with Python is powerful. Machine learning algorithms can be implemented in Python.
    Web development using Django or Flask is straightforward with Python. Python's syntax is clean and readable.
    The Python community is large and supportive. Many libraries and frameworks are available for Python developers.
    """
    
    print(f"Larger text length: {len(larger_text)} characters")
    
    # Process with more workers
    mapreduce = MapReduce(num_workers=4)
    word_counts = mapreduce.process_text(larger_text)
    
    # Filter and display
    filtered_counts = filter_common_words(word_counts)
    
    if filtered_counts:
        top_words = sorted(filtered_counts.items(), key=lambda x: x[1], reverse=True)
        print("\nTop words from larger text:")
        for i, (word, count) in enumerate(top_words, 1):
            print(f"{i:2d}. {word:15s}: {count:6d}")
        
        # Create visualization
        print("\nGenerating visualization for larger text...")
        visualize_top_words(filtered_counts, top_n=8, 
                          title="Top 8 Most Frequent Words (Larger Sample)")


if __name__ == "__main__":
    try:
        test_mapreduce()
        test_with_larger_text()
        print("\nAll tests completed successfully!")
    except Exception as e:
        print(f"Error during testing: {e}")
        print("Make sure all dependencies are installed:")
        print("pip install -r requirements.txt")
