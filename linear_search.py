"""
Linear Search Algorithm Implementation
Time Complexity: O(n)
Space Complexity: O(1)
"""

import time
import random
from typing import List, Tuple, Optional

class LinearSearch:
    def __init__(self):
        self.comparisons = 0
    
    def search(self, arr: List[int], target: int) -> Tuple[Optional[int], int]:
        """
        Perform linear search on array
        Returns: (index, number_of_comparisons)
        """
        self.comparisons = 0
        
        for i in range(len(arr)):
            self.comparisons += 1
            if arr[i] == target:
                return i, self.comparisons
        
        return None, self.comparisons
    
    def simulate_sorted_array(self, size: int = 20):
        """Simulate linear search on sorted array"""
        print("=" * 60)
        print("LINEAR SEARCH - SORTED ARRAY SIMULATION")
        print("=" * 60)
        
        # Create sorted array
        arr = sorted([random.randint(1, 100) for _ in range(size)])
        print(f"Sorted Array ({size} elements): {arr}")
        
        # Test cases: beginning, middle, end, not found
        test_cases = [
            ("First element", arr[0]),
            ("Middle element", arr[size//2]),
            ("Last element", arr[-1]),
            ("Non-existent element", 999)
        ]
        
        print("\nSearch Results:")
        print("-" * 40)
        
        for case_name, target in test_cases:
            start_time = time.perf_counter()
            index, comparisons = self.search(arr, target)
            end_time = time.perf_counter()
            
            print(f"{case_name}: {target}")
            print(f"  Index: {index}")
            print(f"  Comparisons: {comparisons}")
            print(f"  Time: {(end_time - start_time) * 1000:.4f} ms")
            print()
    
    def simulate_unsorted_array(self, size: int = 20):
        """Simulate linear search on unsorted array"""
        print("=" * 60)
        print("LINEAR SEARCH - UNSORTED ARRAY SIMULATION")
        print("=" * 60)
        
        # Create unsorted array
        arr = [random.randint(1, 100) for _ in range(size)]
        print(f"Unsorted Array ({size} elements): {arr}")
        
        # Test cases
        test_cases = [
            ("First element", arr[0]),
            ("Random element", arr[random.randint(0, size-1)]),
            ("Last element", arr[-1]),
            ("Non-existent element", 999)
        ]
        
        print("\nSearch Results:")
        print("-" * 40)
        
        for case_name, target in test_cases:
            start_time = time.perf_counter()
            index, comparisons = self.search(arr, target)
            end_time = time.perf_counter()
            
            print(f"{case_name}: {target}")
            print(f"  Index: {index}")
            print(f"  Comparisons: {comparisons}")
            print(f"  Time: {(end_time - start_time) * 1000:.4f} ms")
            print()
    
    def complexity_analysis(self):
        """Analyze time complexity with different array sizes"""
        print("=" * 60)
        print("LINEAR SEARCH - COMPLEXITY ANALYSIS")
        print("=" * 60)
        
        sizes = [100, 500, 1000, 5000, 10000]
        
        print("Array Size | Avg Comparisons | Max Comparisons | Time (ms)")
        print("-" * 60)
        
        for size in sizes:
            arr = list(range(size))
            total_comparisons = 0
            max_comparisons = 0
            total_time = 0
            
            # Test multiple searches
            for _ in range(10):
                target = random.randint(0, size-1)
                start_time = time.perf_counter()
                _, comparisons = self.search(arr, target)
                end_time = time.perf_counter()
                
                total_comparisons += comparisons
                max_comparisons = max(max_comparisons, comparisons)
                total_time += (end_time - start_time)
            
            avg_comparisons = total_comparisons / 10
            avg_time = (total_time / 10) * 1000
            
            print(f"{size:10} | {avg_comparisons:13.1f} | {max_comparisons:13} | {avg_time:8.4f}")
        
        print("\nComplexity Analysis:")
        print("- Best Case: O(1) - Element found at first position")
        print("- Average Case: O(n/2) ≈ O(n) - Element found in middle")
        print("- Worst Case: O(n) - Element not found or at last position")
        print("- Space Complexity: O(1) - Constant space usage")

def main():
    linear_search = LinearSearch()
    
    # Run simulations
    linear_search.simulate_sorted_array()
    print("\n")
    linear_search.simulate_unsorted_array()
    print("\n")
    linear_search.complexity_analysis()

if __name__ == "__main__":
    main()
