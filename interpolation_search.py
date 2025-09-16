"""
Interpolation Search Algorithm Implementation
Time Complexity: O(log log n) average case, O(n) worst case
Space Complexity: O(1)
"""

import time
import random
import math
from typing import List, Tuple, Optional

class InterpolationSearch:
    def __init__(self):
        self.comparisons = 0
        self.position_calculations = 0
    
    def search(self, arr: List[int], target: int) -> Tuple[Optional[int], int, int]:
        """
        Perform interpolation search on sorted array
        Returns: (index, number_of_comparisons, number_of_position_calculations)
        """
        self.comparisons = 0
        self.position_calculations = 0
        
        left = 0
        right = len(arr) - 1
        
        while left <= right and target >= arr[left] and target <= arr[right]:
            # If we have only one element
            if left == right:
                self.comparisons += 1
                if arr[left] == target:
                    return left, self.comparisons, self.position_calculations
                return None, self.comparisons, self.position_calculations
            
            # Calculate interpolated position
            self.position_calculations += 1
            
            # Avoid division by zero
            if arr[right] == arr[left]:
                pos = left
            else:
                pos = left + int(((target - arr[left]) / (arr[right] - arr[left])) * (right - left))
            
            # Ensure pos is within bounds
            pos = max(left, min(pos, right))
            
            self.comparisons += 1
            if arr[pos] == target:
                return pos, self.comparisons, self.position_calculations
            
            self.comparisons += 1
            if arr[pos] < target:
                left = pos + 1
            else:
                right = pos - 1
        
        return None, self.comparisons, self.position_calculations
    
    def visualize_position_prediction(self, arr: List[int], target: int):
        """Visualize how interpolation search predicts positions"""
        print("=" * 60)
        print(f"INTERPOLATION SEARCH VISUALIZATION - Searching for {target}")
        print("=" * 60)
        
        print(f"Array: {arr}")
        print()
        
        left = 0
        right = len(arr) - 1
        step = 1
        
        while left <= right and target >= arr[left] and target <= arr[right]:
            if left == right:
                print(f"Step {step}: Single element check")
                print(f"arr[{left}] = {arr[left]}")
                if arr[left] == target:
                    print(f"✓ Found {target} at index {left}!")
                else:
                    print(f"✗ {target} not found")
                return
            
            # Calculate interpolated position
            if arr[right] == arr[left]:
                pos = left
                interpolation_factor = "N/A (equal values)"
            else:
                interpolation_factor = (target - arr[left]) / (arr[right] - arr[left])
                pos = left + int(interpolation_factor * (right - left))
                pos = max(left, min(pos, right))
            
            # Create visual representation
            visual = [' '] * len(arr)
            for i in range(left, right + 1):
                visual[i] = '▢'
            visual[pos] = '●'
            if left != pos:
                visual[left] = 'L'
            if right != pos and right < len(visual):
                visual[right] = 'R'
            
            print(f"Step {step}:")
            print(f"  Range: [{left}, {right}] = [{arr[left]}, {arr[right]}]")
            print(f"  Target: {target}")
            
            if isinstance(interpolation_factor, str):
                print(f"  Interpolation: {interpolation_factor}")
            else:
                print(f"  Interpolation factor: ({target} - {arr[left]}) / ({arr[right]} - {arr[left]}) = {interpolation_factor:.3f}")
                print(f"  Predicted position: {left} + {interpolation_factor:.3f} × ({right} - {left}) = {pos}")
            
            print(f"  Check arr[{pos}] = {arr[pos]}")
            print(f"  Visual: {''.join(visual)}")
            print(f"  Array:  {' '.join(f'{x:2}' for x in arr)}")
            
            if arr[pos] == target:
                print(f"  ✓ Found {target} at index {pos}!")
                return
            elif arr[pos] < target:
                print(f"  {arr[pos]} < {target}, search right half")
                left = pos + 1
            else:
                print(f"  {arr[pos]} > {target}, search left half")
                right = pos - 1
            
            print()
            step += 1
        
        print(f"✗ {target} not found (outside array bounds)")
    
    def simulate_uniform_distribution(self, size: int = 20):
        """Simulate on uniformly distributed data (best case)"""
        print("=" * 60)
        print("INTERPOLATION SEARCH - UNIFORM DISTRIBUTION")
        print("=" * 60)
        
        # Create uniformly distributed array
        arr = list(range(0, size * 10, 10))  # [0, 10, 20, 30, ...]
        print(f"Uniform Array: {arr}")
        
        test_cases = [
            ("Beginning", arr[1]),
            ("Early", arr[size//4]),
            ("Middle", arr[size//2]),
            ("Late", arr[3*size//4]),
            ("End", arr[-2]),
            ("Non-existent", 25)  # Between 20 and 30
        ]
        
        print("\nTarget | Position | Comparisons | Predictions | Efficiency")
        print("-" * 60)
        
        for case_name, target in test_cases:
            index, comparisons, predictions = self.search(arr, target)
            efficiency = "Perfect" if comparisons == 1 and index is not None else "Good" if comparisons <= 3 else "Average"
            
            pos_str = f"{index}" if index is not None else "Not found"
            print(f"{target:6} | {pos_str:8} | {comparisons:11} | {predictions:11} | {efficiency}")
        
        print("\nUniform distribution allows for excellent position prediction!")
    
    def simulate_non_uniform_distribution(self, size: int = 20):
        """Simulate on non-uniformly distributed data (worse case)"""
        print("=" * 60)
        print("INTERPOLATION SEARCH - NON-UNIFORM DISTRIBUTION")
        print("=" * 60)
        
        # Create non-uniform array (exponential growth)
        arr = [2**i for i in range(size)]
        print(f"Non-uniform Array: {arr}")
        
        test_cases = [
            ("Small value", arr[5]),
            ("Medium value", arr[10]),
            ("Large value", arr[15]),
            ("Very large", arr[-1]),
            ("Non-existent", arr[10] + 1)
        ]
        
        print("\nTarget | Position | Comparisons | Predictions | Notes")
        print("-" * 65)
        
        for case_name, target in test_cases:
            index, comparisons, predictions = self.search(arr, target)
            
            pos_str = f"{index}" if index is not None else "Not found"
            note = "Poor prediction" if comparisons > size//2 else "Reasonable"
            
            print(f"{target:6} | {pos_str:8} | {comparisons:11} | {predictions:11} | {note}")
        
        print("\nNon-uniform distribution leads to poor position predictions!")
    
    def compare_with_binary_search(self, size: int = 1000):
        """Compare interpolation search with binary search"""
        print("=" * 60)
        print("INTERPOLATION vs BINARY SEARCH COMPARISON")
        print("=" * 60)
        
        # Test on different data distributions
        distributions = [
            ("Uniform", list(range(0, size * 2, 2))),
            ("Linear growth", [i**1 for i in range(size)]),
            ("Square growth", [i**2 for i in range(size)]),
            ("Exponential", [2**i for i in range(min(size, 20))])  # Limit exponential to prevent overflow
        ]
        
        for dist_name, arr in distributions:
            if len(arr) < 100:  # Skip if array too small
                continue
                
            print(f"\n{dist_name} Distribution ({len(arr)} elements):")
            print("Search Type | Avg Comparisons | Max Comparisons | Time (ms)")
            print("-" * 60)
            
            # Test multiple searches
            interpolation_comps = []
            binary_comps = []
            interp_time = 0
            binary_time = 0
            
            for _ in range(50):
                target_idx = random.randint(0, len(arr) - 1)
                target = arr[target_idx]
                
                # Interpolation search
                start_time = time.perf_counter()
                _, comps, _ = self.search(arr, target)
                interp_time += time.perf_counter() - start_time
                interpolation_comps.append(comps)
                
                # Binary search simulation
                left, right = 0, len(arr) - 1
                binary_comp = 0
                start_time = time.perf_counter()
                while left <= right:
                    mid = (left + right) // 2
                    binary_comp += 1
                    if arr[mid] == target:
                        break
                    elif arr[mid] < target:
                        left = mid + 1
                    else:
                        right = mid - 1
                binary_time += time.perf_counter() - start_time
                binary_comps.append(binary_comp)
            
            avg_interp = sum(interpolation_comps) / len(interpolation_comps)
            max_interp = max(interpolation_comps)
            avg_binary = sum(binary_comps) / len(binary_comps)
            max_binary = max(binary_comps)
            
            print(f"Interpolation | {avg_interp:13.1f} | {max_interp:13} | {interp_time*1000/50:8.4f}")
            print(f"Binary        | {avg_binary:13.1f} | {max_binary:13} | {binary_time*1000/50:8.4f}")
            
            winner = "Interpolation" if avg_interp < avg_binary else "Binary"
            print(f"Winner: {winner}")
    
    def analyze_worst_case_scenario(self):
        """Demonstrate worst-case behavior of interpolation search"""
        print("=" * 60)
        print("INTERPOLATION SEARCH - WORST CASE ANALYSIS")
        print("=" * 60)
        
        # Create a malicious array that causes poor interpolation
        # Array with most values at the beginning and end
        arr = [1] * 10 + list(range(2, 12)) + [100] * 10
        target = 5
        
        print(f"Malicious Array: {arr}")
        print(f"Target: {target}")
        print()
        
        self.visualize_position_prediction(arr, target)
        
        print("\nWorst Case Characteristics:")
        print("- Non-uniform distribution")
        print("- Clustered values at extremes")
        print("- Interpolation formula gives poor predictions")
        print("- Can degrade to O(n) performance")
        print("- Binary search would be more consistent")
    
    def complexity_analysis(self):
        """Analyze time complexity with different data distributions"""
        print("=" * 60)
        print("INTERPOLATION SEARCH - COMPLEXITY ANALYSIS")
        print("=" * 60)
        
        sizes = [100, 500, 1000, 5000, 10000]
        
        for distribution in ["Uniform", "Quadratic", "Exponential"]:
            print(f"\n{distribution} Distribution:")
            print("Array Size | Avg Comparisons | Max Comparisons | Theoretical | Time (ms)")
            print("-" * 75)
            
            for size in sizes:
                if distribution == "Uniform":
                    arr = list(range(0, size * 2, 2))
                elif distribution == "Quadratic":
                    arr = [i**2 for i in range(size)]
                else:  # Exponential
                    arr = [2**i for i in range(min(size, 20))]
                    if len(arr) < size:
                        continue
                
                total_comparisons = 0
                max_comparisons = 0
                total_time = 0
                
                # Test multiple searches
                for _ in range(50):
                    target_idx = random.randint(0, len(arr) - 1)
                    target = arr[target_idx]
                    
                    start_time = time.perf_counter()
                    _, comparisons, _ = self.search(arr, target)
                    end_time = time.perf_counter()
                    
                    total_comparisons += comparisons
                    max_comparisons = max(max_comparisons, comparisons)
                    total_time += (end_time - start_time)
                
                avg_comparisons = total_comparisons / 50
                avg_time = (total_time / 50) * 1000
                
                if distribution == "Uniform":
                    theoretical = f"O(log log {size})"
                else:
                    theoretical = f"O(log {size}) to O({size})"
                
                print(f"{len(arr):10} | {avg_comparisons:13.1f} | {max_comparisons:13} | {theoretical:11} | {avg_time:8.4f}")
        
        print("\nComplexity Summary:")
        print("- Best Case: O(1) - Direct hit on first prediction")
        print("- Average Case (uniform): O(log log n)")
        print("- Average Case (non-uniform): O(log n)")
        print("- Worst Case: O(n) - Poor distribution causes linear degradation")
        print("- Space Complexity: O(1)")
        print("- Works best with uniformly distributed data")

def main():
    interpolation_search = InterpolationSearch()
    
    # Run simulations
    test_array = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
    interpolation_search.visualize_position_prediction(test_array, 70)
    print("\n")
    interpolation_search.visualize_position_prediction(test_array, 35)
    print("\n")
    
    interpolation_search.simulate_uniform_distribution()
    print("\n")
    interpolation_search.simulate_non_uniform_distribution()
    print("\n")
    interpolation_search.compare_with_binary_search()
    print("\n")
    interpolation_search.analyze_worst_case_scenario()
    print("\n")
    interpolation_search.complexity_analysis()

if __name__ == "__main__":
    main()
