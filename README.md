# binary-search-toolkit

A small collection of binary search variants, all O(log n), built
entirely from scratch: exact-match search, lower/upper bound
(the equivalents of `bisect.bisect_left`/`bisect.bisect_right`), and
search in a sorted array that was rotated at an unknown pivot.

## Decisions worth knowing

- **`find_rotation_point` compares the middle element against the
  sequence's *last* element, not its first.** This is the detail
  that makes the binary search over the rotation point actually
  work: if the middle is greater than the last element, the array
  must still be "pre-rotation" up through the middle, so the
  rotation point is strictly to the right; otherwise it's at or to
  the left of the middle. Comparing against the first element
  instead doesn't give a correct halving rule in every case.
- **`search_rotated` locates the rotation point once and then binary
  -searches exactly one of the two now-known-sorted halves**,
  rather than scanning for the rotation point and then doing a
  second, independent full binary search including both halves -
  keeping the whole operation a clean O(log n) rather than doing
  unnecessary extra comparisons.
- **`lower_bound`/`upper_bound` are tested by direct agreement with
  the standard library's own `bisect.bisect_left`/`bisect_right`**
  across many random inputs, rather than only a handful of
  hand-picked examples - the strongest available correctness check
  for a reimplementation of behavior with a trusted existing
  reference.

## Usage

```python
from binary_search_toolkit import lower_bound, upper_bound, search_rotated

lower_bound([1, 2, 2, 2, 3], 2)   # 1
upper_bound([1, 2, 2, 2, 3], 2)   # 4
search_rotated([4, 5, 6, 1, 2, 3], 2)  # 4
```

## Tests

`pytest` (18 tests) plus an end-to-end demo: finding the range of
events at a specific timestamp via lower/upper bound, looking up a
server ID in a rotated round-robin list, finding a rotation point,
and 1000 random rotated-array searches all checked against ground
truth.

- `test_matches_the_standard_librarys_bisect_module_across_many_random_cases`
  and `test_many_random_rotated_arrays_find_targets_correctly` are
  the strongest correctness checks here - comparing against a
  trusted reference and against brute-force ground truth
  respectively, across hundreds of random cases each.

## Known limitations

- `search_rotated` and `find_rotation_point` assume the input array
  contains no duplicate values; a rotated array with duplicates can
  make the rotation point ambiguous (e.g. `[2, 2, 2, 1, 2]`), which
  this implementation does not specially handle.
- All functions require the input to already be sorted (or, for the
  rotated variants, sorted-then-rotated) - there is no validation
  that this precondition actually holds, matching the standard
  library's own `bisect` behavior on unsorted input.
