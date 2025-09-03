class MagicList:
    """
    A simplified list implementation that automatically expands to accommodate any index assignment.
    
    Unlike Python's built-in list, MagicList allows assignment to any index without raising
    IndexError. The list automatically grows and fills missing positions with None.
    
    Features:
    - Automatic expansion for any index
    - Fills missing positions with None
    - Supports both positive and negative indexing
    - Maintains list-like behavior for valid operations
    
    Examples:
        >>> a = MagicList()
        >>> a[0] = 5
        >>> print(a)  # [5]
        
        >>> a[5] = 10
        >>> print(a)  # [5, None, None, None, None, 10]
        
        >>> a[-1] = 20
        >>> print(a)  # [5, None, None, None, None, 20]
    """
    
    def __init__(self, initial_data=None):
        """
        Initialize the MagicList.
        
        Args:
            initial_data: Optional initial data (list, tuple, or other iterable)
        """
        if initial_data is None:
            self._data = []
        else:
            self._data = list(initial_data)
    
    def __getitem__(self, index):
        """
        Get item at the specified index.
        
        Args:
            index: Index to access (supports negative indexing)
            
        Returns:
            Item at the specified index
            
        Raises:
            IndexError: If index is out of bounds
        """
        return self._data[index]
    
    def __setitem__(self, index, value):
        """
        Set item at the specified index, expanding the list if necessary.
        
        Args:
            index: Index to set (supports negative indexing)
            value: Value to assign
        """
        # Handle negative indexing
        if index < 0:
            # Convert negative index to positive
            actual_index = len(self._data) + index
            if actual_index < 0:
                # If still negative, we need to expand from the beginning
                self._expand_from_beginning(abs(actual_index))
                actual_index = 0
            index = actual_index
        
        # Expand list if index is beyond current size
        if index >= len(self._data):
            self._expand_to_index(index)
        
        # Set the value
        self._data[index] = value
    
    def _expand_to_index(self, index):
        """
        Expand the list to accommodate the given index by filling with None.
        
        Args:
            index: Target index to expand to
        """
        while len(self._data) <= index:
            self._data.append(None)
    
    def _expand_from_beginning(self, count):
        """
        Expand the list from the beginning by prepending None values.
        
        Args:
            count: Number of None values to prepend
        """
        for _ in range(count):
            self._data.insert(0, None)
    
    def __len__(self):
        """Return the length of the list."""
        return len(self._data)
    
    def __str__(self):
        """Return string representation of the list."""
        return str(self._data)
    
    def __repr__(self):
        """Return detailed string representation of the list."""
        return f"MagicList({self._data})"
    
    def __iter__(self):
        """Return an iterator over the list."""
        return iter(self._data)
    
    def __contains__(self, item):
        """Check if item is in the list."""
        return item in self._data
    
    def append(self, value):
        """Append a value to the end of the list."""
        self._data.append(value)
    
    def extend(self, iterable):
        """Extend the list with items from iterable."""
        self._data.extend(iterable)
    
    def insert(self, index, value):
        """
        Insert value at index, expanding list if necessary.
        
        Args:
            index: Index to insert at
            value: Value to insert
        """
        if index < 0:
            actual_index = len(self._data) + index
            if actual_index < 0:
                self._expand_from_beginning(abs(actual_index))
                actual_index = 0
            index = actual_index
        
        if index >= len(self._data):
            self._expand_to_index(index)
        
        self._data.insert(index, value)
    
    def pop(self, index=-1):
        """
        Remove and return item at index.
        
        Args:
            index: Index to pop from (default: -1, last item)
            
        Returns:
            The popped item
            
        Raises:
            IndexError: If list is empty or index is out of bounds
        """
        return self._data.pop(index)
    
    def remove(self, value):
        """
        Remove first occurrence of value.
        
        Args:
            value: Value to remove
            
        Raises:
            ValueError: If value is not found
        """
        self._data.remove(value)
    
    def clear(self):
        """Remove all items from the list."""
        self._data.clear()
    
    def count(self, value):
        """Return number of occurrences of value."""
        return self._data.count(value)
    
    def index(self, value, start=0, stop=None):
        """
        Return first index of value.
        
        Args:
            value: Value to search for
            start: Start index for search
            stop: Stop index for search
            
        Returns:
            First index of value
            
        Raises:
            ValueError: If value is not found
        """
        if stop is None:
            return self._data.index(value, start)
        else:
            return self._data.index(value, start, stop)
    
    def reverse(self):
        """Reverse the list in place."""
        self._data.reverse()
    
    def sort(self, key=None, reverse=False):
        """Sort the list in place."""
        self._data.sort(key=key, reverse=reverse)
    
    def copy(self):
        """Return a shallow copy of the list."""
        return MagicList(self._data.copy())
    
    def __eq__(self, other):
        """Check if this list equals another list."""
        if isinstance(other, MagicList):
            return self._data == other._data
        elif isinstance(other, list):
            return self._data == other
        return False
    
    def __ne__(self, other):
        """Check if this list is not equal to another list."""
        return not self == other
    
    def __add__(self, other):
        """Concatenate this list with another list."""
        if isinstance(other, MagicList):
            return MagicList(self._data + other._data)
        elif isinstance(other, list):
            return MagicList(self._data + other)
        else:
            return MagicList(self._data + list(other))
    
    def __iadd__(self, other):
        """Extend this list with another list in place."""
        if isinstance(other, MagicList):
            self._data.extend(other._data)
        elif isinstance(other, list):
            self._data.extend(other)
        else:
            self._data.extend(list(other))
        return self
    
    def __mul__(self, n):
        """Repeat this list n times."""
        return MagicList(self._data * n)
    
    def __imul__(self, n):
        """Repeat this list n times in place."""
        self._data *= n
        return self
    
    def __rmul__(self, n):
        """Repeat this list n times (right multiplication)."""
        return MagicList(n * self._data)


# Enhanced version with additional features
class AdvancedMagicList(MagicList):
    """
    An enhanced version of MagicList with additional features.
    
    Features:
    - All MagicList features
    - Automatic type conversion
    - Default value customization
    - Sparse list support
    - Memory optimization
    """
    
    def __init__(self, initial_data=None, default_value=None, auto_convert=False):
        """
        Initialize AdvancedMagicList.
        
        Args:
            initial_data: Optional initial data
            default_value: Value to use for missing positions (default: None)
            auto_convert: Whether to automatically convert types
        """
        super().__init__(initial_data)
        self.default_value = default_value
        self.auto_convert = auto_convert
        self._sparse_mode = False
        self._sparse_data = {}
    
    def __setitem__(self, index, value):
        """
        Set item at index with enhanced features.
        
        Args:
            index: Index to set
            value: Value to assign
        """
        # Auto-convert value if enabled
        if self.auto_convert and value is not None:
            value = self._auto_convert_value(value)
        
        # Use sparse mode for large indices
        if index > 1000 and abs(index) > len(self._data) * 2:
            self._sparse_mode = True
        
        if self._sparse_mode and index > len(self._data):
            self._sparse_data[index] = value
        else:
            super().__setitem__(index, value)
    
    def __getitem__(self, index):
        """
        Get item at index with sparse mode support.
        
        Args:
            index: Index to access
            
        Returns:
            Item at index or default value
        """
        if self._sparse_mode and index in self._sparse_data:
            return self._sparse_data[index]
        
        try:
            return super().__getitem__(index)
        except IndexError:
            return self.default_value
    
    def _auto_convert_value(self, value):
        """
        Automatically convert value to appropriate type.
        
        Args:
            value: Value to convert
            
        Returns:
            Converted value
        """
        if isinstance(value, str):
            # Try to convert string to number
            try:
                if '.' in value:
                    return float(value)
                else:
                    return int(value)
            except ValueError:
                return value
        elif isinstance(value, (int, float)):
            # Ensure consistent numeric types
            return float(value) if isinstance(value, float) else int(value)
        return value
    
    def compact(self):
        """Compact the list by removing None values and reindexing."""
        if self._sparse_mode:
            # Merge sparse data with regular data
            max_index = max(self._sparse_data.keys()) if self._sparse_data else -1
            self._expand_to_index(max_index)
            for index, value in self._sparse_data.items():
                self._data[index] = value
            self._sparse_data.clear()
            self._sparse_mode = False
        
        # Remove None values and reindex
        compacted = [x for x in self._data if x is not None]
        self._data = compacted
    
    def get_sparse_info(self):
        """Get information about sparse mode usage."""
        return {
            'sparse_mode': self._sparse_mode,
            'sparse_entries': len(self._sparse_data),
            'sparse_indices': list(self._sparse_data.keys()) if self._sparse_data else [],
            'total_size': len(self._data) + len(self._sparse_data)
        }


# Example usage and testing
if __name__ == "__main__":
    print("🧪 Testing MagicList Implementation")
    print("=" * 50)
    
    # Test basic MagicList
    print("\n1️⃣ Basic MagicList Tests:")
    a = MagicList()
    print(f"Empty list: {a}")
    
    a[0] = 5
    print(f"After a[0] = 5: {a}")
    
    a[5] = 10
    print(f"After a[5] = 10: {a}")
    
    a[-1] = 20
    print(f"After a[-1] = 20: {a}")
    
    a[2] = "hello"
    print(f"After a[2] = 'hello': {a}")
    
    # Test AdvancedMagicList
    print("\n2️⃣ AdvancedMagicList Tests:")
    b = AdvancedMagicList(default_value="EMPTY", auto_convert=True)
    print(f"Advanced list with defaults: {b}")
    
    b[0] = "42"
    print(f"After b[0] = '42': {b} (auto-converted to int)")
    
    b[10] = "3.14"
    print(f"After b[10] = '3.14': {b} (auto-converted to float)")
    
    b[100] = "test"
    print(f"After b[100] = 'test': {b}")
    
    print(f"Sparse info: {b.get_sparse_info()}")
    
    # Test list operations
    print("\n3️⃣ List Operations Tests:")
    c = MagicList([1, 2, 3])
    print(f"Initial list: {c}")
    
    c.append(4)
    print(f"After append(4): {c}")
    
    c.extend([5, 6])
    print(f"After extend([5, 6]): {c}")
    
    c.insert(1, "inserted")
    print(f"After insert(1, 'inserted'): {c}")
    
    # Test edge cases
    print("\n4️⃣ Edge Cases Tests:")
    d = MagicList()
    d[-5] = "negative"
    print(f"After d[-5] = 'negative': {d}")
    
    d[1000] = "far"
    print(f"After d[1000] = 'far': {d}")
    
    print(f"Length: {len(d)}")
    print(f"Contains 'far': {'far' in d}")
    
    print("\n✅ All tests completed!")

