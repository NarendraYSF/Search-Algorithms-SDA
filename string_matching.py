"""
String Matching Algorithms Implementation
KMP: O(m + n) - Knuth-Morris-Pratt Algorithm  
Rabin-Karp: O(n + m) average, O(nm) worst case
"""

import time
import random
from typing import List, Tuple, Optional

class KMPAlgorithm:
    def __init__(self):
        self.comparisons = 0
        self.pattern_shifts = 0
    
    def compute_lps_array(self, pattern: str) -> List[int]:
        """
        Compute Longest Proper Prefix which is also Suffix (LPS) array
        Returns: LPS array for the pattern
        """
        m = len(pattern)
        lps = [0] * m
        length = 0  # Length of previous longest prefix suffix
        i = 1
        
        while i < m:
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        
        return lps
    
    def search(self, text: str, pattern: str) -> Tuple[List[int], int, int]:
        """
        KMP pattern search
        Returns: (list_of_matches, comparisons, pattern_shifts)
        """
        self.comparisons = 0
        self.pattern_shifts = 0
        
        if not pattern:
            return [], 0, 0
        
        n = len(text)
        m = len(pattern)
        
        # Compute LPS array
        lps = self.compute_lps_array(pattern)
        
        matches = []
        i = 0  # Index for text
        j = 0  # Index for pattern
        
        while i < n:
            self.comparisons += 1
            
            if pattern[j] == text[i]:
                i += 1
                j += 1
            
            if j == m:
                matches.append(i - j)
                j = lps[j - 1]
                self.pattern_shifts += 1
            elif i < n and pattern[j] != text[i]:
                if j != 0:
                    j = lps[j - 1]
                    self.pattern_shifts += 1
                else:
                    i += 1
        
        return matches, self.comparisons, self.pattern_shifts
    
    def visualize_search_process(self, text: str, pattern: str):
        """Visualize KMP search process step by step"""
        print("=" * 60)
        print(f"KMP ALGORITHM VISUALIZATION")
        print("=" * 60)
        
        print(f"Text:    '{text}'")
        print(f"Pattern: '{pattern}'")
        
        if not pattern:
            print("Empty pattern!")
            return
        
        # Compute and display LPS array
        lps = self.compute_lps_array(pattern)
        print(f"LPS:     {lps}")
        print()
        
        n = len(text)
        m = len(pattern)
        i = 0  # Index for text
        j = 0  # Index for pattern
        step = 1
        
        while i < n:
            # Display current state
            print(f"Step {step}:")
            
            # Create visual representation
            text_visual = list(text)
            pattern_visual = [' '] * n
            
            # Position pattern
            pattern_start = i - j
            if pattern_start >= 0:
                for k in range(min(m, n - pattern_start)):
                    if pattern_start + k < n:
                        pattern_visual[pattern_start + k] = pattern[k]
            
            # Mark current comparison
            if i < n and j < m:
                if pattern_start + j == i:
                    text_visual[i] = f"[{text[i]}]"
                    pattern_visual[i] = f"[{pattern[j]}]"
            
            print(f"  Text:    {''.join(text_visual)}")
            print(f"  Pattern: {''.join(pattern_visual)}")
            print(f"  Compare: text[{i}]='{text[i] if i < n else '?'}' with pattern[{j}]='{pattern[j] if j < m else '?'}'")
            
            if pattern[j] == text[i]:
                print(f"  Match! Advance both pointers")
                i += 1
                j += 1
                
                if j == m:
                    print(f"  *** PATTERN FOUND at position {i - j} ***")
                    j = lps[j - 1]
                    if j > 0:
                        print(f"  Use LPS: reset j to {j}")
            else:
                print(f"  Mismatch!")
                if j != 0:
                    j = lps[j - 1]
                    print(f"  Use LPS: reset j to {j} (shift pattern)")
                else:
                    i += 1
                    print(f"  Advance text pointer to {i}")
            
            print()
            step += 1
            
            if step > 20:  # Prevent infinite loops in demo
                print("  ... (truncated for brevity)")
                break
        
        print("KMP Search Complete!")

class RabinKarpAlgorithm:
    def __init__(self):
        self.comparisons = 0
        self.hash_calculations = 0
        self.prime = 101  # A prime number for hashing
        self.base = 256   # Number of characters in ASCII
    
    def calculate_hash(self, string: str, length: int) -> int:
        """Calculate hash value for a string"""
        self.hash_calculations += 1
        hash_value = 0
        for i in range(length):
            hash_value = (hash_value * self.base + ord(string[i])) % self.prime
        return hash_value
    
    def recalculate_hash(self, old_hash: int, old_char: str, new_char: str, length: int, h: int) -> int:
        """Recalculate hash using rolling hash technique"""
        self.hash_calculations += 1
        new_hash = (self.base * (old_hash - ord(old_char) * h) + ord(new_char)) % self.prime
        return new_hash if new_hash >= 0 else new_hash + self.prime
    
    def search(self, text: str, pattern: str) -> Tuple[List[int], int, int]:
        """
        Rabin-Karp pattern search
        Returns: (list_of_matches, comparisons, hash_calculations)
        """
        self.comparisons = 0
        self.hash_calculations = 0
        
        if not pattern:
            return [], 0, 0
        
        n = len(text)
        m = len(pattern)
        
        if m > n:
            return [], 0, 0
        
        # Calculate h = base^(m-1) % prime
        h = 1
        for i in range(m - 1):
            h = (h * self.base) % self.prime
        
        # Calculate hash for pattern and first window of text
        pattern_hash = self.calculate_hash(pattern, m)
        text_hash = self.calculate_hash(text, m)
        
        matches = []
        
        # Slide pattern over text
        for i in range(n - m + 1):
            # Check if hash values match
            if pattern_hash == text_hash:
                # Verify character by character
                match = True
                for j in range(m):
                    self.comparisons += 1
                    if text[i + j] != pattern[j]:
                        match = False
                        break
                
                if match:
                    matches.append(i)
            
            # Calculate hash for next window
            if i < n - m:
                text_hash = self.recalculate_hash(
                    text_hash, text[i], text[i + m], m, h
                )
        
        return matches, self.comparisons, self.hash_calculations
    
    def visualize_search_process(self, text: str, pattern: str):
        """Visualize Rabin-Karp search process"""
        print("=" * 60)
        print(f"RABIN-KARP ALGORITHM VISUALIZATION")
        print("=" * 60)
        
        print(f"Text:    '{text}'")
        print(f"Pattern: '{pattern}'")
        print(f"Prime:   {self.prime}")
        print(f"Base:    {self.base}")
        
        if not pattern or len(pattern) > len(text):
            print("Invalid pattern!")
            return
        
        n = len(text)
        m = len(pattern)
        
        # Calculate h = base^(m-1) % prime
        h = 1
        for i in range(m - 1):
            h = (h * self.base) % self.prime
        
        # Calculate pattern hash
        pattern_hash = self.calculate_hash(pattern, m)
        print(f"Pattern hash: {pattern_hash}")
        print()
        
        # Calculate first window hash
        text_hash = self.calculate_hash(text[:m], m)
        
        step = 1
        for i in range(n - m + 1):
            print(f"Step {step} - Window [{i}:{i + m}]:")
            
            window = text[i:i + m]
            print(f"  Text window: '{window}'")
            print(f"  Window hash: {text_hash}")
            print(f"  Pattern hash: {pattern_hash}")
            
            if pattern_hash == text_hash:
                print(f"  Hash match! Verifying characters...")
                
                match = True
                for j in range(m):
                    char_match = text[i + j] == pattern[j]
                    print(f"    '{text[i + j]}' == '{pattern[j]}': {char_match}")
                    if not char_match:
                        match = False
                        break
                
                if match:
                    print(f"  *** PATTERN FOUND at position {i} ***")
                else:
                    print(f"  False positive (hash collision)")
            else:
                print(f"  Hash mismatch, continue")
            
            # Calculate next hash
            if i < n - m:
                old_hash = text_hash
                text_hash = self.recalculate_hash(
                    text_hash, text[i], text[i + m], m, h
                )
                print(f"  Rolling hash: {old_hash} -> {text_hash}")
            
            print()
            step += 1
        
        print("Rabin-Karp Search Complete!")

class StringMatchingComparison:
    def __init__(self):
        self.kmp = KMPAlgorithm()
        self.rabin_karp = RabinKarpAlgorithm()
    
    def compare_algorithms(self, text: str, pattern: str):
        """Compare KMP and Rabin-Karp performance"""
        print("=" * 60)
        print("KMP vs RABIN-KARP COMPARISON")
        print("=" * 60)
        
        print(f"Text length: {len(text)}")
        print(f"Pattern length: {len(pattern)}")
        print(f"Text: '{text[:50]}{'...' if len(text) > 50 else ''}'")
        print(f"Pattern: '{pattern}'")
        print()
        
        # KMP Search
        start_time = time.perf_counter()
        kmp_matches, kmp_comparisons, kmp_shifts = self.kmp.search(text, pattern)
        kmp_time = (time.perf_counter() - start_time) * 1000
        
        # Rabin-Karp Search
        start_time = time.perf_counter()
        rk_matches, rk_comparisons, rk_hashes = self.rabin_karp.search(text, pattern)
        rk_time = (time.perf_counter() - start_time) * 1000
        
        print("Algorithm    | Matches | Comparisons | Special Ops | Time (ms)")
        print("-" * 65)
        print(f"KMP          | {len(kmp_matches):7} | {kmp_comparisons:11} | {kmp_shifts:11} | {kmp_time:8.4f}")
        print(f"Rabin-Karp   | {len(rk_matches):7} | {rk_comparisons:11} | {rk_hashes:11} | {rk_time:8.4f}")
        
        print(f"\nMatches found:")
        print(f"KMP: {kmp_matches}")
        print(f"Rabin-Karp: {rk_matches}")
        
        if kmp_matches == rk_matches:
            print("✓ Both algorithms found same matches")
        else:
            print("✗ Different results - algorithm error!")
    
    def performance_analysis(self):
        """Analyze performance with different text and pattern sizes"""
        print("=" * 60)
        print("PERFORMANCE ANALYSIS")
        print("=" * 60)
        
        test_cases = [
            (1000, 5, "Small pattern, medium text"),
            (10000, 10, "Medium pattern, large text"),
            (10000, 50, "Large pattern, large text"),
            (10000, 100, "Very large pattern, large text")
        ]
        
        print("Text Size | Pattern Size | KMP (ms) | RK (ms) | Description")
        print("-" * 70)
        
        for text_size, pattern_size, description in test_cases:
            # Generate random text and pattern
            text = ''.join(random.choices('ABCD', k=text_size))
            pattern = ''.join(random.choices('ABCD', k=pattern_size))
            
            # Add pattern to text to ensure at least one match
            text = text[:text_size//2] + pattern + text[text_size//2 + pattern_size:]
            
            # KMP timing
            start_time = time.perf_counter()
            kmp_matches, _, _ = self.kmp.search(text, pattern)
            kmp_time = (time.perf_counter() - start_time) * 1000
            
            # Rabin-Karp timing
            start_time = time.perf_counter()
            rk_matches, _, _ = self.rabin_karp.search(text, pattern)
            rk_time = (time.perf_counter() - start_time) * 1000
            
            print(f"{text_size:9} | {pattern_size:12} | {kmp_time:8.3f} | {rk_time:7.3f} | {description}")
        
        print("\nComplexity Analysis:")
        print("KMP Algorithm:")
        print("- Time: O(n + m) - Linear in text and pattern length")
        print("- Space: O(m) - For LPS array")
        print("- Best for: Multiple searches with same pattern")
        print()
        
        print("Rabin-Karp Algorithm:")
        print("- Time: O(n + m) average, O(nm) worst case")
        print("- Space: O(1) - Constant space")
        print("- Best for: Multiple pattern search, large alphabets")
    
    def demonstrate_worst_cases(self):
        """Demonstrate worst-case scenarios for both algorithms"""
        print("=" * 60)
        print("WORST CASE SCENARIOS")
        print("=" * 60)
        
        # KMP worst case: pattern with many self-similarities
        print("KMP Challenging Case:")
        text_kmp = "AAAAAAAAAAAAAAAAAAAAAB"
        pattern_kmp = "AAAAB"
        
        print(f"Text: '{text_kmp}'")
        print(f"Pattern: '{pattern_kmp}'")
        
        kmp_matches, kmp_comparisons, kmp_shifts = self.kmp.search(text_kmp, pattern_kmp)
        print(f"KMP: {len(kmp_matches)} matches, {kmp_comparisons} comparisons, {kmp_shifts} shifts")
        print()
        
        # Rabin-Karp worst case: many hash collisions
        print("Rabin-Karp Challenging Case (Hash Collisions):")
        # Create strings with same hash but different content
        text_rk = "abcdefghijklmnopqrstuvwxyz" * 10
        pattern_rk = "xyz"
        
        print(f"Text: '{text_rk[:50]}...'")
        print(f"Pattern: '{pattern_rk}'")
        
        rk_matches, rk_comparisons, rk_hashes = self.rabin_karp.search(text_rk, pattern_rk)
        print(f"Rabin-Karp: {len(rk_matches)} matches, {rk_comparisons} comparisons, {rk_hashes} hash calculations")
    
    def practical_applications(self):
        """Discuss practical applications of string matching"""
        print("=" * 60)
        print("PRACTICAL APPLICATIONS")
        print("=" * 60)
        
        print("KMP Algorithm Applications:")
        print("1. Text Editors:")
        print("   - Find and replace operations")
        print("   - Syntax highlighting")
        print("   - Code navigation")
        print()
        
        print("2. DNA Sequence Analysis:")
        print("   - Gene pattern matching")
        print("   - Sequence alignment")
        print("   - Mutation detection")
        print()
        
        print("3. Network Security:")
        print("   - Intrusion detection")
        print("   - Virus signature matching")
        print("   - Protocol analysis")
        print()
        
        print("Rabin-Karp Algorithm Applications:")
        print("1. Plagiarism Detection:")
        print("   - Document similarity")
        print("   - Multiple pattern search")
        print("   - Content comparison")
        print()
        
        print("2. Web Search:")
        print("   - Multiple keyword search")
        print("   - Content indexing")
        print("   - Pattern discovery")
        print()
        
        print("3. Data Deduplication:")
        print("   - Chunk identification")
        print("   - File similarity")
        print("   - Storage optimization")

def main():
    kmp = KMPAlgorithm()
    rabin_karp = RabinKarpAlgorithm()
    comparison = StringMatchingComparison()
    
    # Demonstration texts
    text1 = "ABABDABACDABABCABCABCABCABC"
    pattern1 = "ABABCAB"
    
    text2 = "The quick brown fox jumps over the lazy dog"
    pattern2 = "fox"
    
    # KMP visualization
    kmp.visualize_search_process(text1, pattern1)
    print("\n")
    
    # Rabin-Karp visualization
    rabin_karp.visualize_search_process(text2, pattern2)
    print("\n")
    
    # Comparisons
    comparison.compare_algorithms(text1, pattern1)
    print("\n")
    comparison.performance_analysis()
    print("\n")
    comparison.demonstrate_worst_cases()
    print("\n")
    comparison.practical_applications()

if __name__ == "__main__":
    main()
