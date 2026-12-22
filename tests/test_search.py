import bisect
import random

import pytest

from binary_search_toolkit import (
    binary_search,
    find_rotation_point,
    lower_bound,
    search_rotated,
    upper_bound,
)


class TestBinarySearch:
    def test_finds_an_element_present_in_the_sequence(self):
        assert binary_search([1, 3, 5, 7, 9], 7) == 3

    def test_returns_minus_one_for_an_absent_element(self):
        assert binary_search([1, 3, 5, 7, 9], 4) == -1

    def test_an_empty_sequence_returns_minus_one(self):
        assert binary_search([], 1) == -1


class TestLowerAndUpperBound:
    def test_lower_bound_on_a_sequence_with_duplicates(self):
        assert lower_bound([1, 2, 2, 2, 3], 2) == 1

    def test_upper_bound_on_a_sequence_with_duplicates(self):
        assert upper_bound([1, 2, 2, 2, 3], 2) == 4

    def test_lower_bound_of_a_value_absent_from_the_sequence(self):
        assert lower_bound([1, 3, 5], 4) == 2

    def test_bounds_on_an_empty_sequence_are_both_zero(self):
        assert lower_bound([], 5) == 0
        assert upper_bound([], 5) == 0

    def test_matches_the_standard_librarys_bisect_module_across_many_random_cases(self):
        """lower_bound and upper_bound are reimplementations of
        exactly what bisect.bisect_left/bisect_right already do -
        the strongest possible correctness check is direct agreement
        with that trusted reference across many random inputs."""
        rng = random.Random(1)
        for _ in range(300):
            arr = sorted(rng.choices(range(20), k=rng.randint(0, 15)))
            target = rng.randint(-2, 22)
            assert lower_bound(arr, target) == bisect.bisect_left(arr, target)
            assert upper_bound(arr, target) == bisect.bisect_right(arr, target)


class TestFindRotationPoint:
    def test_an_empty_sequence_raises(self):
        with pytest.raises(ValueError):
            find_rotation_point([])

    def test_an_unrotated_sequence_has_rotation_point_zero(self):
        assert find_rotation_point([1, 2, 3, 4]) == 0

    def test_a_rotated_sequence_finds_the_smallest_elements_index(self):
        assert find_rotation_point([4, 5, 6, 1, 2, 3]) == 3

    def test_a_single_element_sequence_has_rotation_point_zero(self):
        assert find_rotation_point([5]) == 0


class TestSearchRotated:
    def test_an_empty_sequence_returns_minus_one(self):
        assert search_rotated([], 5) == -1

    def test_finds_a_target_in_the_right_hand_sorted_segment(self):
        assert search_rotated([4, 5, 6, 1, 2, 3], 2) == 4

    def test_finds_a_target_in_the_left_hand_sorted_segment(self):
        assert search_rotated([4, 5, 6, 1, 2, 3], 5) == 1

    def test_an_absent_target_returns_minus_one(self):
        assert search_rotated([4, 5, 6, 1, 2, 3], 10) == -1

    def test_an_unrotated_sequence_still_searches_correctly(self):
        assert search_rotated([1, 2, 3, 4, 5], 4) == 3

    def test_many_random_rotated_arrays_find_targets_correctly(self):
        """The core correctness property for rotated-array search:
        across many random rotation points and arrays, the function
        must find every present target at its real index and report
        every absent target as not found - the only way to be
        confident the rotation-point logic and the subsequent
        sorted-half search are both correct together."""
        rng = random.Random(2)
        for _ in range(300):
            n = rng.randint(1, 15)
            base = sorted(rng.sample(range(50), n))
            k = rng.randint(0, n - 1)
            rotated = base[k:] + base[:k]
            target = rng.choice(base) if rng.random() < 0.7 else rng.randint(-5, 55)
            index = search_rotated(rotated, target)
            if target in rotated:
                assert rotated[index] == target
            else:
                assert index == -1
