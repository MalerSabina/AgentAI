#!/usr/bin/env python3
"""
Test script for MagicList implementation.
Demonstrates the difference between regular Python lists and MagicList.
"""

from utils.magic_list import MagicList, AdvancedMagicList

def test_regular_list_limitations():
    """Show the limitations of regular Python lists."""
    print("🚫 Regular Python List Limitations:")
    print("=" * 50)
    
    try:
        # This will fail with regular lists
        regular_list = list()
        regular_list[0] = 5
        print("✅ Successfully assigned to index 0")
    except IndexError as e:
        print(f"❌ Failed: {e}")
    
    try:
        # This will also fail
        regular_list = [1, 2, 3]
        regular_list[5] = 10
        print("✅ Successfully assigned to index 5")
    except IndexError as e:
        print(f"❌ Failed: {e}")
    
    print()

def test_magic_list_basic():
    """Test basic MagicList functionality."""
    print("✨ MagicList Basic Functionality:")
    print("=" * 50)
    
    # Create empty MagicList
    a = MagicList()
    print(f"Empty MagicList: {a}")
    
    # Assign to any index
    a[0] = 5
    print(f"After a[0] = 5: {a}")
    
    a[5] = 10
    print(f"After a[5] = 10: {a}")
    
    a[-1] = 20
    print(f"After a[-1] = 20: {a}")
    
    a[2] = "hello"
    print(f"After a[2] = 'hello': {a}")
    
    print(f"Length: {len(a)}")
    print(f"Contains 10: {10 in a}")
    print()

def test_magic_list_operations():
    """Test MagicList operations."""
    print("🔧 MagicList Operations:")
    print("=" * 50)
    
    c = MagicList([1, 2, 3])
    print(f"Initial list: {c}")
    
    c.append(4)
    print(f"After append(4): {c}")
    
    c.extend([5, 6])
    print(f"After extend([5, 6]): {c}")
    
    c.insert(1, "inserted")
    print(f"After insert(1, 'inserted'): {c}")
    
    c.reverse()
    print(f"After reverse(): {c}")
    
    c.sort()
    print(f"After sort(): {c}")
    print()

def test_advanced_magic_list():
    """Test AdvancedMagicList features."""
    print("🚀 AdvancedMagicList Features:")
    print("=" * 50)
    
    # Auto-conversion and custom defaults
    b = AdvancedMagicList(default_value="EMPTY", auto_convert=True)
    print(f"Advanced list with defaults: {b}")
    
    b[0] = "42"
    print(f"After b[0] = '42': {b} (auto-converted to int)")
    
    b[10] = "3.14"
    print(f"After b[10] = '3.14': {b} (auto-converted to float)")
    
    b[100] = "test"
    print(f"After b[100] = 'test': {b}")
    
    print(f"Sparse info: {b.get_sparse_info()}")
    
    # Test default values
    print(f"Accessing undefined index 50: {b[50]}")
    print()

def test_edge_cases():
    """Test edge cases and unusual scenarios."""
    print("🎯 Edge Cases and Unusual Scenarios:")
    print("=" * 50)
    
    d = MagicList()
    
    # Negative indexing expansion
    d[-5] = "negative"
    print(f"After d[-5] = 'negative': {d}")
    
    # Large indices
    d[1000] = "far"
    print(f"After d[1000] = 'far': {d}")
    
    # Mixed operations
    d.append("appended")
    print(f"After append('appended'): {d}")
    
    d[500] = "middle"
    print(f"After d[500] = 'middle': {d}")
    
    print(f"Final length: {len(d)}")
    print(f"Contains 'far': {'far' in d}")
    print(f"Contains 'negative': {'negative' in d}")
    print()

def test_comparison_operations():
    """Test comparison and arithmetic operations."""
    print("⚖️ Comparison and Arithmetic Operations:")
    print("=" * 50)
    
    list1 = MagicList([1, 2, 3])
    list2 = MagicList([1, 2, 3])
    list3 = MagicList([4, 5, 6])
    
    print(f"list1: {list1}")
    print(f"list2: {list2}")
    print(f"list3: {list3}")
    
    print(f"list1 == list2: {list1 == list2}")
    print(f"list1 == list3: {list1 == list3}")
    print(f"list1 != list3: {list1 != list3}")
    
    # Arithmetic operations
    combined = list1 + list3
    print(f"list1 + list3: {combined}")
    
    repeated = list1 * 3
    print(f"list1 * 3: {repeated}")
    print()

def test_compact_operation():
    """Test the compact operation for AdvancedMagicList."""
    print("🗜️ Compact Operation Test:")
    print("=" * 50)
    
    # Create a sparse list
    sparse = AdvancedMagicList(default_value="EMPTY")
    sparse[0] = "first"
    sparse[100] = "last"
    sparse[50] = "middle"
    
    print(f"Before compact: {sparse}")
    print(f"Sparse info: {sparse.get_sparse_info()}")
    
    # Compact the list
    sparse.compact()
    print(f"After compact: {sparse}")
    print(f"New sparse info: {sparse.get_sparse_info()}")
    print()

def main():
    """Run all tests."""
    print("🧪 MagicList vs Regular List Comparison")
    print("=" * 60)
    
    test_regular_list_limitations()
    test_magic_list_basic()
    test_magic_list_operations()
    test_advanced_magic_list()
    test_edge_cases()
    test_comparison_operations()
    test_compact_operation()
    
    print("🎉 All tests completed!")
    print("\n💡 Key Differences:")
    print("   • Regular lists: IndexError when assigning to non-existent indices")
    print("   • MagicList: Automatically expands and fills with None")
    print("   • MagicList: Supports any index (positive or negative)")
    print("   • MagicList: Maintains all standard list operations")
    print("   • AdvancedMagicList: Auto-conversion, custom defaults, sparse mode")

if __name__ == "__main__":
    main()

