"""
Ternary Search Algorithm Implementation
Time Complexity: O(log₃ n) ≈ O(log n)
Space Complexity: O(1) iterative, O(log n) recursive
"""

import time
import random
import math
from typing import List, Tuple, Optional

class TernarySearch:
    def __init__(self):
        self.comparisons = 0
    
    def search_iterative(self, arr: List[int], target: int) -> Tuple[Optional[int], int]:
        """
        Iterative ternary search implementation
        Returns: (index, number_of_comparisons)
        """
        self.comparisons = 0
        left = 0
        right = len(arr) - 1
        
        while left <= right:
            # Divide the array into three parts
            mid1 = left + (right - left) // 3
            mid2 = right - (right - left) // 3
            
            self.comparisons += 1
            if arr[mid1] == target:
                return mid1, self.comparisons
            
            self.comparisons += 1
            if arr[mid2] == target:
                return mid2, self.comparisons
            
            # Determine which third contains the target
            self.comparisons += 1
            if target < arr[mid1]:
                right = mid1 - 1
            elif target > arr[mid2]:
                self.comparisons += 1  # We already compared with mid2
                left = mid2 + 1
            else:
                left = mid1 + 1
                right = mid2 - 1
        
        return None, self.comparisons
    
    def search_recursive(self, arr: List[int], target: int, left: int = 0, right: int = None) -> Tuple[Optional[int], int]:
        """
        Recursive ternary search implementation
        Returns: (index, number_of_comparisons)
        """
        if right is None:
            right = len(arr) - 1
            self.comparisons = 0
        
        if left > right:
            return None, self.comparisons
        
        # Divide the array into three parts
        mid1 = left + (right - left) // 3
        mid2 = right - (right - left) // 3
        
        self.comparisons += 1
        if arr[mid1] == target:
            return mid1, self.comparisons
        
        self.comparisons += 1
        if arr[mid2] == target:
            return mid2, self.comparisons
        
        # Recursively search the appropriate third
        self.comparisons += 1
        if target < arr[mid1]:
            return self.search_recursive(arr, target, left, mid1 - 1)
        elif target > arr[mid2]:
            self.comparisons += 1  # Additional comparison for mid2
            return self.search_recursive(arr, target, mid2 + 1, right)
        else:
            return self.search_recursive(arr, target, mid1 + 1, mid2 - 1)
    
    def visualize_search_process(self, arr: List[int], target: int):
        """Visualize the ternary search process step by step"""
        print("=" * 60)
        print(f"TERNARY SEARCH VISUALIZATION - Searching for {target}")
        print("=" * 60)
        
        left = 0
        right = len(arr) - 1
        step = 1
        
        print(f"Array: {arr}")
        print()
        
        while left <= right:
            mid1 = left + (right - left) // 3
            mid2 = right - (right - left) // 3
            
            # Create visual representation
            visual = [' '] * len(arr)
            for i in range(left, right + 1):
                visual[i] = '▢'
            visual[mid1] = '①'
            visual[mid2] = '②'
            
            print(f"Step {step}:")
            print(f"  Range: [{left}, {right}]")
            print(f"  Mid1: {mid1}, arr[{mid1}] = {arr[mid1]}")
            print(f"  Mid2: {mid2}, arr[{mid2}] = {arr[mid2]}")
            print(f"  Visual: {''.join(visual)}")
            print(f"  Array:  {' '.join(f'{x:2}' for x in arr)}")
            
            if arr[mid1] == target:
                print(f"  ✓ Found {target} at index {mid1}!")
                break
            elif arr[mid2] == target:
                print(f"  ✓ Found {target} at index {mid2}!")
                break
            elif target < arr[mid1]:
                print(f"  {target} < {arr[mid1]}, search left third")
                right = mid1 - 1
            elif target > arr[mid2]:
                print(f"  {target} > {arr[mid2]}, search right third")
                left = mid2 + 1
            else:
                print(f"  {arr[mid1]} < {target} < {arr[mid2]}, search middle third")
                left = mid1 + 1
                right = mid2 - 1
            
            print()
            step += 1
        
        if left > right:
            print(f"  ✗ {target} not found in array")
    
    def compare_division_strategies(self, size: int = 27):
        """Compare ternary vs binary division strategies"""
        print("=" * 60)
        print("TERNARY vs BINARY DIVISION COMPARISON")
        print("=" * 60)
        
        arr = list(range(size))
        target = arr[size * 2 // 3]  # Target at 2/3 position
        
        # Ternary search
        ternary_index, ternary_comparisons = self.search_iterative(arr, target)
        
        # Binary search simulation
        left, right = 0, size - 1
        binary_comparisons = 0
        while left <= right:
            mid = (left + right) // 2
            binary_comparisons += 1
            if arr[mid] == target:
                break
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        # Theoretical calculations
        ternary_theoretical = math.ceil(math.log(size, 3))
        binary_theoretical = math.ceil(math.log(size, 2))
        
        print(f"Array size: {size}")
        print(f"Target: {target} at index {ternary_index}")
        print()
        print("Algorithm | Actual Comparisons | Theoretical Max | Base")
        print("-" * 55)
        print(f"Ternary   | {ternary_comparisons:16} | {ternary_theoretical:13} | log₃({size})")
        print(f"Binary    | {binary_comparisons:16} | {binary_theoretical:13} | log₂({size})")
        
        print(f"\nAnalysis:")
        print(f"- Ternary uses base-3 logarithm: log₃({size}) ≈ {math.log(size, 3):.2f}")
        print(f"- Binary uses base-2 logarithm: log₂({size}) ≈ {math.log(size, 2):.2f}")
        print(f"- Ternary may use fewer iterations but more comparisons per iteration")
        print(f"- Binary is generally more efficient due to fewer comparisons per step")
    
    def analyze_comparison_overhead(self, size: int = 100):
        """Analyze the comparison overhead of ternary vs binary search"""
        print("=" * 60)
        print("COMPARISON OVERHEAD ANALYSIS")
        print("=" * 60)
        
        arr = list(range(size))
        
        # Test multiple targets
        test_positions = [size//8, size//4, size//2, 3*size//4, 7*size//8]
        
        print("Position | Ternary Comps | Binary Comps | Ternary Steps | Binary Steps")
        print("-" * 70)
        
        for pos in test_positions:
            target = arr[pos]
            
            # Ternary search with step counting
            left, right = 0, size - 1
            ternary_comparisons = 0
            ternary_steps = 0
            
            while left <= right:
                ternary_steps += 1
                mid1 = left + (right - left) // 3
                mid2 = right - (right - left) // 3
                
                ternary_comparisons += 1
                if arr[mid1] == target:
                    break
                
                ternary_comparisons += 1
                if arr[mid2] == target:
                    break
                
                ternary_comparisons += 1
                if target < arr[mid1]:
                    right = mid1 - 1
                elif target > arr[mid2]:
                    ternary_comparisons += 1
                    left = mid2 + 1
                else:
                    left = mid1 + 1
                    right = mid2 - 1
            
            # Binary search with step counting
            left, right = 0, size - 1
            binary_comparisons = 0
            binary_steps = 0
            
            while left <= right:
                binary_steps += 1
                mid = (left + right) // 2
                binary_comparisons += 1
                if arr[mid] == target:
                    break
                elif arr[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            
            print(f"{pos:8} | {ternary_comparisons:11} | {binary_comparisons:10} | {ternary_steps:11} | {binary_steps:10}")
        
        print(f"\nKey Insights:")
        print(f"- Ternary search may use fewer steps but more comparisons per step")
        print(f"- Binary search is more efficient in total comparisons")
        print(f"- The constant factor matters more than the logarithmic base")
    
    def performance_analysis_detailed(self):
        """Detailed performance analysis with timing"""
        print("=" * 60)
        print("TERNARY SEARCH - DETAILED PERFORMANCE ANALYSIS")
        print("=" * 60)
        
        sizes = [100, 500, 1000, 5000, 10000]
        
        print("Array Size | Avg Comparisons | Max Comparisons | Avg Steps | Time (ms)")
        print("-" * 70)
        
        for size in sizes:
            arr = list(range(size))
            total_comparisons = 0
            max_comparisons = 0
            total_steps = 0
            total_time = 0
            
            # Test multiple searches
            for _ in range(100):
                target = random.randint(0, size - 1)
                
                start_time = time.perf_counter()
                _, comparisons = self.search_iterative(arr, target)
                end_time = time.perf_counter()
                
                total_comparisons += comparisons
                max_comparisons = max(max_comparisons, comparisons)
                total_time += (end_time - start_time)
                
                # Count steps manually
                left, right = 0, size - 1
                steps = 0
                while left <= right:
                    steps += 1
                    mid1 = left + (right - left) // 3
                    mid2 = right - (right - left) // 3
                    
                    if arr[mid1] == target or arr[mid2] == target:
                        break
                    elif target < arr[mid1]:
                        right = mid1 - 1
                    elif target > arr[mid2]:
                        left = mid2 + 1
                    else:
                        left = mid1 + 1
                        right = mid2 - 1
                
                total_steps += steps
            
            avg_comparisons = total_comparisons / 100
            avg_steps = total_steps / 100
            avg_time = (total_time / 100) * 1000
            
            print(f"{size:10} | {avg_comparisons:13.1f} | {max_comparisons:13} | {avg_steps:7.1f} | {avg_time:8.4f}")
        
        print("\nComplexity Analysis:")
        print("- Best Case: O(1) - Element found at first mid point")
        print("- Average Case: O(log₃ n) ≈ O(log n)")
        print("- Worst Case: O(log₃ n) ≈ O(log n)")
        print("- Space Complexity: O(1) iterative, O(log n) recursive")
        print("- Prerequisite: Array must be sorted")
    
    def educational_comparison_with_binary(self):
        """Educational comparison explaining when to use ternary vs binary"""
        print("=" * 60)
        print("TERNARY vs BINARY SEARCH - EDUCATIONAL COMPARISON")
        print("=" * 60)
        
        print("Mathematical Analysis:")
        print("- Binary Search: T(n) = T(n/2) + 1 = O(log₂ n)")
        print("- Ternary Search: T(n) = T(n/3) + 2 = O(log₃ n)")
        print()
        
        print("Comparison Count Analysis:")
        print("- Binary: 1 comparison per step")
        print("- Ternary: 2-4 comparisons per step")
        print()
        
        sizes = [9, 27, 81, 243, 729]
        
        print("Size | log₂(n) | log₃(n) | Binary Efficiency | Ternary Efficiency")
        print("-" * 65)
        
        for size in sizes:
            log2_n = math.log2(size)
            log3_n = math.log(size, 3)
            binary_eff = log2_n
            ternary_eff = log3_n * 2.5  # Average comparisons per step
            
            print(f"{size:4} | {log2_n:6.2f} | {log3_n:6.2f} | {binary_eff:15.2f} | {ternary_eff:16.2f}")
        
        print(f"\nConclusion:")
        print(f"- Binary search is generally more efficient")
        print(f"- Ternary search may be useful in specific hardware contexts")
        print(f"- The constant factor (comparisons per step) is crucial")
        print(f"- Binary search wins due to fewer comparisons per iteration")
    
    def use_cases_and_applications(self):
        """Discuss practical use cases for ternary search"""
        print("=" * 60)
        print("TERNARY SEARCH - USE CASES AND APPLICATIONS")
        print("=" * 60)
        
        print("When Ternary Search is Useful:")
        print("1. Unimodal Function Optimization:")
        print("   - Finding maximum/minimum of unimodal functions")
        print("   - Golden section search variant")
        print()
        
        print("2. Specialized Hardware:")
        print("   - Systems where comparison cost varies")
        print("   - Parallel processing scenarios")
        print()
        
        print("3. Educational Purposes:")
        print("   - Demonstrating divide-and-conquer variations")
        print("   - Algorithm analysis and comparison")
        print()
        
        print("4. Theoretical Interest:")
        print("   - Exploring optimal division strategies")
        print("   - Research in comparison-based algorithms")
        print()
        
        print("Practical Recommendation:")
        print("- Use Binary Search for general array searching")
        print("- Consider Ternary Search for unimodal function optimization")
        print("- Binary Search is the industry standard for good reasons")

def main():
    ternary_search = TernarySearch()
    
    # Run simulations
    test_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39]
    ternary_search.visualize_search_process(test_array, 23)
    print("\n")
    ternary_search.visualize_search_process(test_array, 24)
    print("\n")
    
    ternary_search.compare_division_strategies()
    print("\n")
    ternary_search.analyze_comparison_overhead()
    print("\n")
    ternary_search.performance_analysis_detailed()
    print("\n")
    ternary_search.educational_comparison_with_binary()
    print("\n")
    ternary_search.use_cases_and_applications()

if __name__ == "__main__":
    main()
