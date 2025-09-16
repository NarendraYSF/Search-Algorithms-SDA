"""
Binary Search Algorithm Implementation
Time Complexity: O(log n)
Space Complexity: O(1) iterative, O(log n) recursive
"""

import time
import random
import math
from typing import List, Tuple, Optional

class BinarySearch:
    def __init__(self):
        self.comparisons = 0
    
    def search_iterative(self, arr: List[int], target: int) -> Tuple[Optional[int], int]:
        """
        Iterative binary search implementation
        Returns: (index, number_of_comparisons)
        """
        self.comparisons = 0
        left, right = 0, len(arr) - 1
        
        while left <= right:
            mid = (left + right) // 2
            self.comparisons += 1
            
            if arr[mid] == target:
                return mid, self.comparisons
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return None, self.comparisons
    
    def search_recursive(self, arr: List[int], target: int, left: int = 0, right: int = None) -> Tuple[Optional[int], int]:
        """
        Recursive binary search implementation
        Returns: (index, number_of_comparisons)
        """
        if right is None:
            right = len(arr) - 1
            self.comparisons = 0
        
        if left > right:
            return None, self.comparisons
        
        mid = (left + right) // 2
        self.comparisons += 1
        
        if arr[mid] == target:
            return mid, self.comparisons
        elif arr[mid] < target:
            return self.search_recursive(arr, target, mid + 1, right)
        else:
            return self.search_recursive(arr, target, left, mid - 1)
    
    def simulate_positions(self, size: int = 31):
        """Simulate binary search for different element positions"""
        print("=" * 60)
        print("BINARY SEARCH - POSITION SIMULATION")
        print("=" * 60)
        
        # Create sorted array
        arr = list(range(1, size + 1))
        print(f"Sorted Array ({size} elements): {arr}")
        
        # Calculate positions
        left_pos = 0
        middle_pos = size // 2
        right_pos = size - 1
        
        test_cases = [
            ("Left element", arr[left_pos], left_pos),
            ("Middle element", arr[middle_pos], middle_pos),
            ("Right element", arr[right_pos], right_pos),
            ("Non-existent (too small)", 0, -1),
            ("Non-existent (too large)", size + 1, -1)
        ]
        
        print("\nIterative Binary Search Results:")
        print("-" * 50)
        
        for case_name, target, expected_pos in test_cases:
            start_time = time.perf_counter()
            index, comparisons = self.search_iterative(arr, target)
            end_time = time.perf_counter()
            
            print(f"{case_name}: {target}")
            print(f"  Expected Index: {expected_pos if expected_pos >= 0 else 'Not Found'}")
            print(f"  Found Index: {index}")
            print(f"  Comparisons: {comparisons}")
            print(f"  Time: {(end_time - start_time) * 1000:.4f} ms")
            print()
        
        print("\nRecursive Binary Search Results:")
        print("-" * 50)
        
        for case_name, target, expected_pos in test_cases:
            start_time = time.perf_counter()
            index, comparisons = self.search_recursive(arr, target)
            end_time = time.perf_counter()
            
            print(f"{case_name}: {target}")
            print(f"  Expected Index: {expected_pos if expected_pos >= 0 else 'Not Found'}")
            print(f"  Found Index: {index}")
            print(f"  Comparisons: {comparisons}")
            print(f"  Time: {(end_time - start_time) * 1000:.4f} ms")
            print()
    
    def visualize_search_process(self, arr: List[int], target: int):
        """Visualize the binary search process step by step"""
        print("=" * 60)
        print(f"BINARY SEARCH VISUALIZATION - Searching for {target}")
        print("=" * 60)
        
        left, right = 0, len(arr) - 1
        step = 1
        
        print(f"Array: {arr}")
        print()
        
        while left <= right:
            mid = (left + right) // 2
            
            # Create visual representation
            visual = [' '] * len(arr)
            for i in range(left, right + 1):
                visual[i] = '▢'
            visual[mid] = '●'
            
            print(f"Step {step}:")
            print(f"  Range: [{left}, {right}]")
            print(f"  Middle index: {mid}")
            print(f"  Middle value: {arr[mid]}")
            print(f"  Visual: {''.join(visual)}")
            print(f"  Array:  {' '.join(str(x) for x in arr)}")
            
            if arr[mid] == target:
                print(f"  ✓ Found {target} at index {mid}!")
                break
            elif arr[mid] < target:
                print(f"  {arr[mid]} < {target}, search right half")
                left = mid + 1
            else:
                print(f"  {arr[mid]} > {target}, search left half")
                right = mid - 1
            
            print()
            step += 1
        
        if left > right:
            print(f"  ✗ {target} not found in array")
    
    def complexity_analysis(self):
        """Analyze time complexity with different array sizes"""
        print("=" * 60)
        print("BINARY SEARCH - COMPLEXITY ANALYSIS")
        print("=" * 60)
        
        sizes = [100, 500, 1000, 5000, 10000, 50000, 100000]
        
        print("Array Size | Avg Comparisons | Max Comparisons | Theoretical Max | Time (ms)")
        print("-" * 80)
        
        for size in sizes:
            arr = list(range(size))
            total_comparisons = 0
            max_comparisons = 0
            total_time = 0
            theoretical_max = math.ceil(math.log2(size))
            
            # Test multiple searches
            for _ in range(100):
                target = random.randint(0, size-1)
                start_time = time.perf_counter()
                _, comparisons = self.search_iterative(arr, target)
                end_time = time.perf_counter()
                
                total_comparisons += comparisons
                max_comparisons = max(max_comparisons, comparisons)
                total_time += (end_time - start_time)
            
            avg_comparisons = total_comparisons / 100
            avg_time = (total_time / 100) * 1000
            
            print(f"{size:10} | {avg_comparisons:13.1f} | {max_comparisons:13} | {theoretical_max:13} | {avg_time:8.4f}")
        
        print("\nComplexity Analysis:")
        print("- Best Case: O(1) - Element found at middle position")
        print("- Average Case: O(log n) - Element found after log₂(n) comparisons")
        print("- Worst Case: O(log n) - Element not found or at extreme positions")
        print("- Space Complexity: O(1) iterative, O(log n) recursive")
        print("- Prerequisite: Array must be sorted")
    
    def compare_with_linear_search(self, size: int = 10000):
        """Compare binary search performance with linear search"""
        print("=" * 60)
        print("BINARY vs LINEAR SEARCH COMPARISON")
        print("=" * 60)
        
        arr = list(range(size))
        target = random.randint(0, size-1)
        
        # Binary search
        start_time = time.perf_counter()
        binary_index, binary_comparisons = self.search_iterative(arr, target)
        binary_time = time.perf_counter() - start_time
        
        # Linear search simulation
        linear_comparisons = 0
        start_time = time.perf_counter()
        linear_index = None
        for i in range(len(arr)):
            linear_comparisons += 1
            if arr[i] == target:
                linear_index = i
                break
        linear_time = time.perf_counter() - start_time
        
        print(f"Array size: {size}")
        print(f"Target: {target} at index {binary_index}")
        print()
        print("Binary Search:")
        print(f"  Comparisons: {binary_comparisons}")
        print(f"  Time: {binary_time * 1000:.4f} ms")
        print()
        print("Linear Search:")
        print(f"  Comparisons: {linear_comparisons}")
        print(f"  Time: {linear_time * 1000:.4f} ms")
        print()
        print("Performance Improvement:")
        print(f"  Comparisons: {linear_comparisons / binary_comparisons:.1f}x fewer")
        print(f"  Time: {linear_time / binary_time:.1f}x faster")

def main():
    binary_search = BinarySearch()
    
    # Run simulations
    binary_search.simulate_positions()
    print("\n")
    
    # Visualize search process
    test_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25]
    binary_search.visualize_search_process(test_array, 15)
    print("\n")
    binary_search.visualize_search_process(test_array, 8)
    print("\n")
    
    binary_search.complexity_analysis()
    print("\n")
    binary_search.compare_with_linear_search()

if __name__ == "__main__":
    main()
