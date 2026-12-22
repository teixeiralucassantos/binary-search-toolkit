"""Binary search variants built from scratch, all operating on a
sorted (or, for the rotated variants, rotated-sorted) sequence in
O(log n): exact-match search, the lower/upper bound functions that
`bisect` provides in the standard library, and search in an array
that was sorted and then rotated at an unknown pivot."""

from __future__ import annotations

from typing import Sequence, TypeVar

__all__ = [
    "binary_search",
    "lower_bound",
    "upper_bound",
    "search_rotated",
    "find_rotation_point",
]

T = TypeVar("T")


def binary_search(sequence: Sequence[T], target: T) -> int:
    """Returns the index of `target` in a sorted `sequence`, or -1
    if it is not present. When duplicates are present, no particular
    occurrence's index is guaranteed - use `lower_bound`/`upper_bound`
    for that."""
    low, high = 0, len(sequence) - 1
    while low <= high:
        mid = (low + high) // 2
        if sequence[mid] == target:
            return mid
        elif sequence[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def lower_bound(sequence: Sequence[T], target: T) -> int:
    """The index of the first element not less than `target` - the
    position where `target` could be inserted while keeping the
    sequence sorted, before any existing equal elements."""
    low, high = 0, len(sequence)
    while low < high:
        mid = (low + high) // 2
        if sequence[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low


def upper_bound(sequence: Sequence[T], target: T) -> int:
    """The index of the first element greater than `target` - the
    insertion position after any existing equal elements."""
    low, high = 0, len(sequence)
    while low < high:
        mid = (low + high) // 2
        if sequence[mid] <= target:
            low = mid + 1
        else:
            high = mid
    return low


def find_rotation_point(sequence: Sequence[T]) -> int:
    """The index of the smallest element in a sorted array that was
    rotated at some unknown pivot (e.g. `[4, 5, 6, 1, 2, 3]`) - 0 if
    the array was not actually rotated. Relies on comparing the
    middle element against the sequence's last element: if the
    middle is greater than the last element, the rotation point must
    be somewhere to the right (the left half is still "the big,
    pre-rotation side"); otherwise it's at or to the left of the
    middle."""
    if not sequence:
        raise ValueError("sequence must not be empty")

    low, high = 0, len(sequence) - 1
    while low < high:
        mid = (low + high) // 2
        if sequence[mid] > sequence[high]:
            low = mid + 1
        else:
            high = mid
    return low


def search_rotated(sequence: Sequence[T], target: T) -> int:
    """Finds `target` in O(log n) in an array that was sorted and
    then rotated at an unknown pivot, without ever scanning the
    whole array to find the pivot first - the rotation point is
    located once, and then one of the two now-known-sorted halves is
    binary-searched directly, keeping the whole operation O(log n)
    rather than the O(log n) rotation search plus a second O(log n)
    search costing anything extra."""
    if not sequence:
        return -1

    pivot = find_rotation_point(sequence)
    if sequence[pivot] <= target <= sequence[-1] and pivot <= len(sequence) - 1:
        # The target, if present, is in the sorted right-hand
        # segment (from the rotation point onward).
        found = binary_search(sequence[pivot:], target)
        return found + pivot if found != -1 else -1
    else:
        # Otherwise it can only be in the sorted left-hand segment
        # (before the rotation point).
        return binary_search(sequence[:pivot], target)
