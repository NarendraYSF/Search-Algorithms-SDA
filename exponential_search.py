"""
Exponential Search Algorithm Implementation
Time Complexity: O(log n)
Space Complexity: O(1)
"""

import time
import random
import math
from typing import List, Tuple, Optional

class ExponentialSearch:
    def __init__(self):
        self.comparisons = 0
        self.range_expansions = 0
    
    def binary_search(self, arr: List[int], target: int, left: int, right: int) -> Optional[int]:
        """Binary search helper function for the identified range"""
        while left <= right:
            mid = (left + right) // 2
            self.comparisons += 1
            
            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return None
    
    def search(self, arr: List[int], target: int) -> Tuple[Optional[int], int, int]:
        """
        Perform exponential search on sorted array
        Returns: (index, number_of_comparisons, number_of_range_expansions)
        """
        self.comparisons = 0
        self.range_expansions = 0
        n = len(arr)
        
        # If the target is at the first position
        self.comparisons += 1
        if arr[0] == target:
            return 0, self.comparisons, self.range_expansions
        
        # Find range for binary search by repeated doubling
        i = 1
        while i < n and arr[i] <= target:
            self.comparisons += 1
            self.range_expansions += 1
            if arr[i] == target:
                return i, self.comparisons, self.range_expansions
            i = i * 2
        
        # Call binary search for the found range
        left = i // 2
        right = min(i, n - 1)
        
        result = self.binary_search(arr, target, left, right)
        return result, self.comparisons, self.range_expansions
    
    def visualize_range_expansion(self, arr: List[int], target: int):
        """Visualize how the search range expands exponentially"""
        print("=" * 60)
        print(f"EXPONENTIAL SEARCH VISUALIZATION - Searching for {target}")
        print("=" * 60)
        
        n = len(arr)
        print(f"Array: {arr}")
        print()
        
        # Check first element
        print("Step 1: Check first element")
        print(f"arr[0] = {arr[0]}")
        if arr[0] == target:
            print(f"✓ Found {target} at index 0!")
            return
        print(f"{arr[0]} != {target}, continue expanding...")
        print()
        
        # Exponential expansion phase
        print("EXPONENTIAL EXPANSION PHASE:")
        i = 1
        step = 1
        
        while i < n and arr[i] <= target:
            # Create visual representation
            visual = [' '] * n
            for j in range(0, min(i + 1, n)):
                visual[j] = '▢'
            visual[i] = '●'
            
            print(f"Expansion {step}:")
            print(f"  Check position {i}: arr[{i}] = {arr[i]}")
            print(f"  Range size: 2^{step-1} = {i}")
            print(f"  Visual: {''.join(visual)}")
            print(f"  Array:  {' '.join(f'{x:2}' for x in arr)}")
            
            if arr[i] == target:
                print(f"  ✓ Found {target} at index {i}!")
                return
            elif arr[i] < target:
                print(f"  {arr[i]} < {target}, expand range")
            else:
                print(f"  {arr[i]} > {target}, range found!")
                break
            
            print()
            i = i * 2
            step += 1
        
        # Binary search phase
        left = i // 2
        right = min(i, n - 1)
        
        print(f"\nBINARY SEARCH PHASE:")
        print(f"Search in range [{left}, {right}]:")
        
        visual = [' '] * n
        for j in range(left, right + 1):
            visual[j] = '▢'
        
        print(f"Visual: {''.join(visual)}")
        print(f"Array:  {' '.join(f'{x:2}' for x in arr)}")
        print()
        
        # Perform binary search with visualization
        step = 1
        while left <= right:
            mid = (left + right) // 2
            
            visual = [' '] * n
            for j in range(left, right + 1):
                visual[j] = '▢'
            visual[mid] = '●'
            
            print(f"Binary Step {step}:")
            print(f"  Range: [{left}, {right}]")
            print(f"  Middle: {mid}, arr[{mid}] = {arr[mid]}")
            print(f"  Visual: {''.join(visual)}")
            
            if arr[mid] == target:
                print(f"  ✓ Found {target} at index {mid}!")
                return
            elif arr[mid] < target:
                print(f"  {arr[mid]} < {target}, search right half")
                left = mid + 1
            else:
                print(f"  {arr[mid]} > {target}, search left half")
                right = mid - 1
            
            print()
            step += 1
        
        print(f"✗ {target} not found in array")
    
    def simulate_large_array(self, size: int = 1000000):
        """Demonstrate exponential search on large arrays"""
        print("=" * 60)
        print("EXPONENTIAL SEARCH - LARGE ARRAY SIMULATION")
        print("=" * 60)
        
        # Create large sorted array
        arr = list(range(0, size * 2, 2))  # Even numbers
        
        # Test cases at different positions
        test_cases = [
            ("Near beginning", arr[5]),
            ("Early position", arr[100]),
            ("Medium position", arr[size // 4]),
            ("Large position", arr[size // 2]),
            ("Very large position", arr[3 * size // 4]),
            ("Near end", arr[-10]),
            ("Non-existent", size * 2 + 1)
        ]
        
        print(f"Array size: {size:,} elements")
        print(f"Range: [0, {size*2-2}] (even numbers)")
        print()
        print("Target Position | Comparisons | Range Expansions | Total Ops | Time (ms)")
        print("-" * 75)
        
        for case_name, target in test_cases:
            start_time = time.perf_counter()
            index, comparisons, expansions = self.search(arr, target)
            end_time = time.perf_counter()
            
            total_ops = comparisons + expansions
            execution_time = (end_time - start_time) * 1000
            
            position = f"Index {index}" if index is not None else "Not found"
            print(f"{case_name:15} | {comparisons:11} | {expansions:14} | {total_ops:9} | {execution_time:8.4f}")
        
        print(f"\nPerformance insights:")
        print(f"- Even for {size:,} elements, maximum operations ≈ 2*log₂({size}) ≈ {2*math.log2(size):.0f}")
        print(f"- Range expansion finds the correct boundary quickly")
        print(f"- Binary search then efficiently searches within that range")
    
    def compare_with_binary_search(self, size: int = 100000):
        """Compare exponential search with pure binary search"""
        print("=" * 60)
        print("EXPONENTIAL vs BINARY SEARCH COMPARISON")
        print("=" * 60)
        
        arr = list(range(size))
        
        # Test different positions
        positions = [1, 10, 100, 1000, size//4, size//2, 3*size//4, size-1]
        
        print("Position | Exp.Comparisons | Bin.Comparisons | Exp.Expansions | Advantage")
        print("-" * 75)
        
        for pos in positions:
            if pos >= size:
                continue
                
            target = arr[pos]
            
            # Exponential search
            exp_index, exp_comparisons, exp_expansions = self.search(arr, target)
            
            # Binary search simulation
            left, right = 0, size - 1
            bin_comparisons = 0
            while left <= right:
                mid = (left + right) // 2
                bin_comparisons += 1
                if arr[mid] == target:
                    break
                elif arr[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            
            advantage = "Exponential" if exp_comparisons < bin_comparisons else "Binary"
            if exp_comparisons == bin_comparisons:
                advantage = "Equal"
            
            print(f"{pos:8} | {exp_comparisons:13} | {bin_comparisons:13} | {exp_expansions:12} | {advantage}")
        
        print(f"\nWhen Exponential Search is Better:")
        print(f"- When target is closer to the beginning of array")
        print(f"- When you don't know the array size in advance")
        print(f"- When dealing with infinite or very large datasets")
        print(f"- Exponential search adapts to target position")
    
    def analyze_range_growth(self, target_position: int, array_size: int):
        """Analyze how the search range grows to find the target"""
        print("=" * 60)
        print(f"RANGE GROWTH ANALYSIS - Target at position {target_position}")
        print("=" * 60)
        
        print("Step | Range Size | Range End | 2^step | Found Target Range?")
        print("-" * 60)
        
        i = 1
        step = 0
        while i < array_size:
            step += 1
            range_size = i
            found_range = i >= target_position
            
            print(f"{step:4} | {range_size:10} | {i:9} | {2**(step-1):6} | {'Yes' if found_range else 'No'}")
            
            if found_range:
                print(f"\nTarget found in range [{i//2}, {min(i, array_size-1)}]")
                print(f"Binary search will need ≈ log₂({min(i, array_size-1) - i//2 + 1}) more comparisons")
                break
            
            i = i * 2
        
        total_exponential_steps = step
        binary_search_range = min(i, array_size-1) - i//2 + 1
        binary_search_steps = math.ceil(math.log2(binary_search_range))
        total_steps = total_exponential_steps + binary_search_steps
        
        print(f"\nSummary:")
        print(f"- Exponential expansion steps: {total_exponential_steps}")
        print(f"- Binary search steps: ≈ {binary_search_steps}")
        print(f"- Total steps: ≈ {total_steps}")
        print(f"- Pure binary search would need: ≈ {math.ceil(math.log2(array_size))}")
    
    def complexity_analysis(self):
        """Analyze time complexity with different array sizes"""
        print("=" * 60)
        print("EXPONENTIAL SEARCH - COMPLEXITY ANALYSIS")
        print("=" * 60)
        
        sizes = [1000, 5000, 10000, 50000, 100000]
        
        print("Array Size | Avg Comparisons | Max Comparisons | Avg Expansions | Time (ms)")
        print("-" * 75)
        
        for size in sizes:
            arr = list(range(size))
            total_comparisons = 0
            max_comparisons = 0
            total_expansions = 0
            total_time = 0
            
            # Test multiple searches with bias toward early positions
            for _ in range(100):
                # Bias toward smaller positions to show exponential search advantage
                if random.random() < 0.7:
                    target = random.randint(0, size // 10)
                else:
                    target = random.randint(0, size - 1)
                
                start_time = time.perf_counter()
                _, comparisons, expansions = self.search(arr, target)
                end_time = time.perf_counter()
                
                total_comparisons += comparisons
                max_comparisons = max(max_comparisons, comparisons)
                total_expansions += expansions
                total_time += (end_time - start_time)
            
            avg_comparisons = total_comparisons / 100
            avg_expansions = total_expansions / 100
            avg_time = (total_time / 100) * 1000
            
            print(f"{size:10} | {avg_comparisons:13.1f} | {max_comparisons:13} | {avg_expansions:12.1f} | {avg_time:8.4f}")
        
        print("\nComplexity Analysis:")
        print("- Best Case: O(1) - Element found at first position")
        print("- Average Case: O(log n) - Exponential expansion + Binary search")
        print("- Worst Case: O(log n) - Element at end or not found")
        print("- Space Complexity: O(1) - Constant space usage")
        print("- Prerequisite: Array must be sorted")
        print("- Advantage: Better than binary search for elements near beginning")

def main():
    exponential_search = ExponentialSearch()
    
    # Run simulations
    test_array = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40]
    exponential_search.visualize_range_expansion(test_array, 18)
    print("\n")
    exponential_search.visualize_range_expansion(test_array, 25)
    print("\n")
    
    exponential_search.simulate_large_array()
    print("\n")
    exponential_search.compare_with_binary_search()
    print("\n")
    exponential_search.analyze_range_growth(150, 1000)
    print("\n")
    exponential_search.complexity_analysis()

if __name__ == "__main__":
    main()
