"""
Fibonacci Search Algorithm Implementation
Time Complexity: O(log n)
Space Complexity: O(1)
"""

import time
import random
from typing import List, Tuple, Optional

class FibonacciSearch:
    def __init__(self):
        self.comparisons = 0
        self.fibonacci_calculations = 0
    
    def generate_fibonacci_numbers(self, n: int) -> Tuple[int, int, int]:
        """
        Generate fibonacci numbers for array size n
        Returns: (fib_m_minus_2, fib_m_minus_1, fib_m) where fib_m >= n
        """
        self.fibonacci_calculations += 1
        
        if n <= 0:
            return 0, 1, 1
        
        fib_m_minus_2 = 0
        fib_m_minus_1 = 1
        fib_m = fib_m_minus_2 + fib_m_minus_1
        
        while fib_m < n:
            fib_m_minus_2 = fib_m_minus_1
            fib_m_minus_1 = fib_m
            fib_m = fib_m_minus_2 + fib_m_minus_1
            self.fibonacci_calculations += 1
        
        return fib_m_minus_2, fib_m_minus_1, fib_m
    
    def search(self, arr: List[int], target: int) -> Tuple[Optional[int], int, int]:
        """
        Perform fibonacci search on sorted array
        Returns: (index, number_of_comparisons, fibonacci_calculations)
        """
        self.comparisons = 0
        self.fibonacci_calculations = 0
        n = len(arr)
        
        # Generate fibonacci numbers
        fib_m_minus_2, fib_m_minus_1, fib_m = self.generate_fibonacci_numbers(n)
        
        # Marks the eliminated range from front
        offset = -1
        
        # While there are elements to be inspected
        while fib_m > 1:
            # Check if fib_m_minus_2 is a valid location
            i = min(offset + fib_m_minus_2, n - 1)
            
            self.comparisons += 1
            
            # If target is greater than the value at index fib_m_minus_2, cut the subarray from offset to i
            if arr[i] < target:
                fib_m = fib_m_minus_1
                fib_m_minus_1 = fib_m_minus_2
                fib_m_minus_2 = fib_m - fib_m_minus_1
                offset = i
            
            # If target is smaller than the value at index fib_m_minus_2, cut the subarray after i+1
            elif arr[i] > target:
                fib_m = fib_m_minus_2
                fib_m_minus_1 = fib_m_minus_1 - fib_m_minus_2
                fib_m_minus_2 = fib_m - fib_m_minus_1
            
            # Element found
            else:
                return i, self.comparisons, self.fibonacci_calculations
        
        # Comparing the last element with target
        if fib_m_minus_1 and offset + 1 < n:
            self.comparisons += 1
            if arr[offset + 1] == target:
                return offset + 1, self.comparisons, self.fibonacci_calculations
        
        return None, self.comparisons, self.fibonacci_calculations
    
    def visualize_fibonacci_division(self, arr: List[int], target: int):
        """Visualize how fibonacci search divides the array"""
        print("=" * 60)
        print(f"FIBONACCI SEARCH VISUALIZATION - Searching for {target}")
        print("=" * 60)
        
        n = len(arr)
        print(f"Array: {arr}")
        print(f"Array size: {n}")
        
        # Generate and display fibonacci sequence
        fib_sequence = []
        fib_m_minus_2, fib_m_minus_1, fib_m = 0, 1, 1
        
        while fib_m < n:
            fib_sequence.append(fib_m)
            fib_m_minus_2 = fib_m_minus_1
            fib_m_minus_1 = fib_m
            fib_m = fib_m_minus_2 + fib_m_minus_1
        
        fib_sequence.append(fib_m)
        print(f"Fibonacci sequence: {fib_sequence}")
        print(f"Using Fibonacci number: {fib_m} (>= {n})")
        print()
        
        # Reset for search
        fib_m_minus_2, fib_m_minus_1, fib_m = self.generate_fibonacci_numbers(n)
        offset = -1
        step = 1
        
        while fib_m > 1:
            i = min(offset + fib_m_minus_2, n - 1)
            
            # Create visual representation
            visual = [' '] * n
            
            # Mark the current range
            if offset >= 0:
                for j in range(0, offset + 1):
                    visual[j] = '×'  # Eliminated range
            
            # Mark current division point
            visual[i] = '●'
            
            # Mark remaining search space
            for j in range(max(0, offset + 1), n):
                if visual[j] != '●' and visual[j] != '×':
                    visual[j] = '▢'
            
            print(f"Step {step}:")
            print(f"  Fibonacci numbers: F(m-2)={fib_m_minus_2}, F(m-1)={fib_m_minus_1}, F(m)={fib_m}")
            print(f"  Check position: offset + F(m-2) = {offset} + {fib_m_minus_2} = {i}")
            print(f"  Check arr[{i}] = {arr[i]}")
            print(f"  Visual: {''.join(visual)}")
            print(f"  Array:  {' '.join(f'{x:2}' for x in arr)}")
            
            if arr[i] == target:
                print(f"  ✓ Found {target} at index {i}!")
                return
            elif arr[i] < target:
                print(f"  {arr[i]} < {target}, eliminate left part, move offset to {i}")
                fib_m = fib_m_minus_1
                fib_m_minus_1 = fib_m_minus_2
                fib_m_minus_2 = fib_m - fib_m_minus_1
                offset = i
            else:
                print(f"  {arr[i]} > {target}, eliminate right part")
                fib_m = fib_m_minus_2
                fib_m_minus_1 = fib_m_minus_1 - fib_m_minus_2
                fib_m_minus_2 = fib_m - fib_m_minus_1
            
            print()
            step += 1
        
        # Check last element
        if fib_m_minus_1 and offset + 1 < n:
            print(f"Final check: arr[{offset + 1}] = {arr[offset + 1]}")
            if arr[offset + 1] == target:
                print(f"✓ Found {target} at index {offset + 1}!")
            else:
                print(f"✗ {target} not found")
        else:
            print(f"✗ {target} not found")
    
    def demonstrate_fibonacci_sequence_usage(self, array_size: int):
        """Show how fibonacci numbers are used for different array sizes"""
        print("=" * 60)
        print("FIBONACCI SEARCH - SEQUENCE USAGE DEMONSTRATION")
        print("=" * 60)
        
        sizes = [5, 8, 13, 21, 34, array_size]
        
        print("Array Size | Fibonacci Number Used | Sequence Position | Efficiency")
        print("-" * 70)
        
        for size in sizes:
            # Find the fibonacci number to use
            fib_sequence = [0, 1]
            while fib_sequence[-1] < size:
                fib_sequence.append(fib_sequence[-1] + fib_sequence[-2])
            
            fib_used = fib_sequence[-1]
            sequence_pos = len(fib_sequence) - 1
            
            # Calculate theoretical comparisons
            theoretical_comps = sequence_pos - 1  # Approximate
            
            efficiency = "Excellent" if size in fib_sequence else "Good"
            
            print(f"{size:10} | {fib_used:18} | {sequence_pos:15} | {efficiency}")
        
        print(f"\nFibonacci sequence: {fib_sequence}")
        print("\nOptimal performance when array size is a Fibonacci number!")
    
    def compare_with_binary_search(self, size: int = 1000):
        """Compare fibonacci search with binary search"""
        print("=" * 60)
        print("FIBONACCI vs BINARY SEARCH COMPARISON")
        print("=" * 60)
        
        arr = list(range(size))
        
        # Test different positions
        test_positions = [
            size // 8,    # Early
            size // 4,    # Early-mid
            size // 2,    # Middle
            3 * size // 4, # Late-mid
            7 * size // 8  # Late
        ]
        
        print("Position | Fib.Comparisons | Bin.Comparisons | Fib.Time(ms) | Bin.Time(ms)")
        print("-" * 75)
        
        for pos in test_positions:
            target = arr[pos]
            
            # Fibonacci search
            start_time = time.perf_counter()
            fib_index, fib_comparisons, _ = self.search(arr, target)
            fib_time = (time.perf_counter() - start_time) * 1000
            
            # Binary search simulation
            left, right = 0, size - 1
            bin_comparisons = 0
            start_time = time.perf_counter()
            while left <= right:
                mid = (left + right) // 2
                bin_comparisons += 1
                if arr[mid] == target:
                    break
                elif arr[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            bin_time = (time.perf_counter() - start_time) * 1000
            
            print(f"{pos:8} | {fib_comparisons:13} | {bin_comparisons:13} | {fib_time:10.4f} | {bin_time:10.4f}")
        
        print(f"\nComparison Summary:")
        print(f"- Fibonacci search has comparable performance to binary search")
        print(f"- Advantage: Uses only addition and subtraction (no division)")
        print(f"- Advantage: Better for systems where division is expensive")
        print(f"- Disadvantage: More complex implementation")
        print(f"- Both have O(log n) time complexity")
    
    def analyze_fibonacci_properties(self):
        """Analyze mathematical properties of fibonacci search"""
        print("=" * 60)
        print("FIBONACCI SEARCH - MATHEMATICAL PROPERTIES")
        print("=" * 60)
        
        # Generate fibonacci numbers
        fib_numbers = [0, 1]
        for i in range(2, 20):
            fib_numbers.append(fib_numbers[i-1] + fib_numbers[i-2])
        
        print("Fibonacci Sequence:")
        print(f"{fib_numbers}")
        print()
        
        print("Division Properties:")
        print("n  | F(n) | F(n-1) | F(n-2) | Golden Ratio Approx")
        print("-" * 55)
        
        for i in range(5, 15):
            fn = fib_numbers[i]
            fn_1 = fib_numbers[i-1]
            fn_2 = fib_numbers[i-2]
            golden_ratio = fn / fn_1 if fn_1 > 0 else 0
            
            print(f"{i:2} | {fn:4} | {fn_1:6} | {fn_2:6} | {golden_ratio:.6f}")
        
        print(f"\nGolden Ratio ≈ 1.618033988749...")
        print(f"Fibonacci search uses golden ratio properties for optimal division")
        
        print(f"\nKey Properties:")
        print(f"- F(n) = F(n-1) + F(n-2)")
        print(f"- Division points follow golden ratio")
        print(f"- Avoids integer division operations")
        print(f"- Maintains optimal search tree structure")
    
    def complexity_analysis(self):
        """Analyze time complexity with different array sizes"""
        print("=" * 60)
        print("FIBONACCI SEARCH - COMPLEXITY ANALYSIS")
        print("=" * 60)
        
        sizes = [100, 500, 1000, 5000, 10000]
        
        print("Array Size | Avg Comparisons | Max Comparisons | Fib Calcs | Time (ms)")
        print("-" * 70)
        
        for size in sizes:
            arr = list(range(size))
            total_comparisons = 0
            max_comparisons = 0
            total_fib_calcs = 0
            total_time = 0
            
            # Test multiple searches
            for _ in range(100):
                target = random.randint(0, size - 1)
                
                start_time = time.perf_counter()
                _, comparisons, fib_calcs = self.search(arr, target)
                end_time = time.perf_counter()
                
                total_comparisons += comparisons
                max_comparisons = max(max_comparisons, comparisons)
                total_fib_calcs += fib_calcs
                total_time += (end_time - start_time)
            
            avg_comparisons = total_comparisons / 100
            avg_fib_calcs = total_fib_calcs / 100
            avg_time = (total_time / 100) * 1000
            
            print(f"{size:10} | {avg_comparisons:13.1f} | {max_comparisons:13} | {avg_fib_calcs:7.1f} | {avg_time:8.4f}")
        
        print("\nComplexity Analysis:")
        print("- Best Case: O(1) - Element found at first fibonacci division")
        print("- Average Case: O(log n) - Logarithmic number of divisions")
        print("- Worst Case: O(log n) - Element not found or at extreme position")
        print("- Space Complexity: O(1) - Constant space usage")
        print("- Fibonacci calculation: O(log n) - Generate sequence up to array size")
        print("- Prerequisite: Array must be sorted")
    
    def educational_comparison(self):
        """Educational comparison of search algorithms"""
        print("=" * 60)
        print("SEARCH ALGORITHMS COMPARISON")
        print("=" * 60)
        
        size = 1000
        arr = list(range(size))
        target = arr[size // 3]  # Target at 1/3 position
        
        # Fibonacci search
        fib_index, fib_comparisons, fib_calcs = self.search(arr, target)
        
        # Simulate other searches for comparison
        # Linear search
        linear_comparisons = target + 1
        
        # Binary search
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
        
        print(f"Searching for {target} in array of {size} elements:")
        print()
        print("Algorithm        | Comparisons | Key Features")
        print("-" * 55)
        print(f"Linear Search    | {linear_comparisons:11} | O(n), works on unsorted arrays")
        print(f"Binary Search    | {binary_comparisons:11} | O(log n), uses division")
        print(f"Fibonacci Search | {fib_comparisons:11} | O(log n), avoids division")
        print()
        print("Fibonacci Search Advantages:")
        print("- No division operations (useful for some hardware)")
        print("- Golden ratio-based divisions")
        print("- Comparable performance to binary search")
        print("- Elegant mathematical foundation")

def main():
    fibonacci_search = FibonacciSearch()
    
    # Run simulations
    test_array = [2, 5, 8, 12, 16, 23, 38, 45, 67, 78, 89, 99]
    fibonacci_search.visualize_fibonacci_division(test_array, 23)
    print("\n")
    fibonacci_search.visualize_fibonacci_division(test_array, 50)
    print("\n")
    
    fibonacci_search.demonstrate_fibonacci_sequence_usage(100)
    print("\n")
    fibonacci_search.compare_with_binary_search()
    print("\n")
    fibonacci_search.analyze_fibonacci_properties()
    print("\n")
    fibonacci_search.complexity_analysis()
    print("\n")
    fibonacci_search.educational_comparison()

if __name__ == "__main__":
    main()
