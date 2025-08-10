#!/usr/bin/env python3
"""
Word Frequency Analyzer using MapReduce

This script downloads text from a given URL, analyzes word frequency using
the MapReduce paradigm with multithreading, and visualizes the top words.
"""

import requests
import re
import threading
from collections import defaultdict, Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import matplotlib.pyplot as plt
from urllib.parse import urlparse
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
        
        # Map phase: process chunks in parallel
        mapped_results = []
        with ThreadPoolExecutor(max_workers=self.num_workers) as executor:
            future_to_chunk = {executor.submit(self.map_function, chunk): chunk 
                             for chunk in text_chunks}
            
            for future in as_completed(future_to_chunk):
                mapped_results.extend(future.result())
        
        # Reduce phase: aggregate results
        final_counts = self.reduce_function(mapped_results)
        
        return final_counts


def download_text_from_url(url):
    """
    Download text content from a given URL.
    
    Args:
        url (str): URL to download text from
        
    Returns:
        str: Downloaded text content
        
    Raises:
        requests.RequestException: If download fails
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        
        # Try to extract text content
        content_type = response.headers.get('content-type', '').lower()
        
        if 'text/html' in content_type:
            # For HTML content, extract text from body
            import bs4
            soup = bs4.BeautifulSoup(response.content, 'html.parser')
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            text = soup.get_text()
        else:
            # For plain text content
            text = response.text
        
        return text
        
    except requests.RequestException as e:
        raise requests.RequestException(f"Failed to download from {url}: {e}")
    except Exception as e:
        raise Exception(f"Unexpected error downloading from {url}: {e}")


def clean_text(text):
    """
    Clean and preprocess text for analysis.
    
    Args:
        text (str): Raw text to clean
        
    Returns:
        str: Cleaned text
    """
    # Remove extra whitespace and normalize
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    return text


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


def visualize_top_words(word_counts, top_n=10, title="Top Words by Frequency"):
    """
    Create a horizontal bar chart of the top N most frequent words.
    
    Args:
        word_counts (dict): Dictionary of word counts
        top_n (int): Number of top words to display
        title (str): Chart title
    """
    # Get top N words
    top_words = sorted(word_counts.items(), key=lambda x: x[1], reverse=True)[:top_n]
    
    if not top_words:
        print("No words found to visualize.")
        return
    
    words, counts = zip(*top_words)
    
    # Create the plot
    plt.figure(figsize=(12, 8))
    bars = plt.barh(range(len(words)), counts, color='lightblue', edgecolor='navy')
    
    # Customize the plot
    plt.yticks(range(len(words)), words)
    plt.xlabel('Frequency')
    plt.ylabel('Words')
    plt.title(title, fontsize=16, fontweight='bold')
    plt.grid(axis='x', alpha=0.3)
    
    # Add value labels on bars
    for i, (bar, count) in enumerate(zip(bars, counts)):
        plt.text(bar.get_width() + max(counts) * 0.01, 
                bar.get_y() + bar.get_height()/2, 
                str(count), 
                va='center', 
                fontweight='bold')
    
    # Adjust layout and display
    plt.tight_layout()
    plt.show()


def main():
    """Main function to run the word frequency analysis."""
    print("Word Frequency Analyzer using MapReduce")
    print("=" * 50)
    
    # Get URL from user or use default
    default_url = "https://www.gutenberg.org/files/1342/1342-0.txt"  # Pride and Prejudice
    url = input(f"Enter URL to analyze (or press Enter for default: {default_url}): ").strip()
    
    if not url:
        url = default_url
        print(f"Using default URL: {url}")
    
    try:
        print(f"\nDownloading text from: {url}")
        start_time = time.time()
        
        # Download text
        text = download_text_from_url(url)
        download_time = time.time() - start_time
        
        print(f"Download completed in {download_time:.2f} seconds")
        print(f"Text length: {len(text):,} characters")
        
        # Clean text
        text = clean_text(text)
        print(f"Cleaned text length: {len(text):,} characters")
        
        # Analyze word frequency using MapReduce
        print("\nAnalyzing word frequency using MapReduce...")
        analysis_start = time.time()
        
        mapreduce = MapReduce(num_workers=4)
        word_counts = mapreduce.process_text(text)
        
        analysis_time = time.time() - analysis_start
        print(f"Analysis completed in {analysis_time:.2f} seconds")
        print(f"Total unique words found: {len(word_counts):,}")
        
        # Filter common words
        filtered_counts = filter_common_words(word_counts)
        print(f"Words after filtering: {len(filtered_counts):,}")
        
        if not filtered_counts:
            print("No words found after filtering. Try a different URL or adjust filtering criteria.")
            return
        
        # Display top words
        top_words = sorted(filtered_counts.items(), key=lambda x: x[1], reverse=True)[:10]
        print("\nTop 10 most frequent words:")
        print("-" * 30)
        for i, (word, count) in enumerate(top_words, 1):
            print(f"{i:2d}. {word:15s}: {count:6d}")
        
        # Visualize results
        print("\nGenerating visualization...")
        visualize_top_words(filtered_counts, top_n=10, 
                          title="Top 10 Most Frequent Words")
        
        total_time = time.time() - start_time
        print(f"\nTotal execution time: {total_time:.2f} seconds")
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
    except Exception as e:
        print(f"\nError: {e}")
        print("Please check the URL and try again.")


if __name__ == "__main__":
    main()
