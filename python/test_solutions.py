# python/test_solutions.py
import pytest
from solutions import most_common_word, merge_intervals, Logger, LogEntry, fib_slow, fib_iterative, fib_iterative, fib_memoized, group_anagrams

# most_common_word tests
def test_most_common_word_empty():
    assert most_common_word("") == None

def test_most_common_word_punctuation():
    assert most_common_word(" .") == None

def test_most_common_word_normalized():
    assert most_common_word("The Cat Sat on a cat", {"THE", "ON"}) == "cat"

def test_most_common_word_with_stopwords_empty():
    assert most_common_word("", {}) == None

def test_most_common_word_with_stopwords_all_filtered_out():
    assert most_common_word("the cat sat", {"the","cat","sat"}) == None

def test_most_common_word():
    assert most_common_word("the cat sat on a cat") == "cat"

def test_most_common_word_with_stopwords():
    assert most_common_word("the cat sat on a cat", {"the", "on"}) == "cat"

# merge_intervals tests
def test_merge_intervals_with_overlap():
    assert merge_intervals([
        [1,2],
        [2,3],
        [4,6]
    ]) == [
        [1,3],
        [4,6]
    ]

def test_merge_intervals_with_mixed_overlap():
    assert merge_intervals([
        [1, 3], 
        [2, 6], 
        [8, 10], 
        [9, 12]
        ]) == [
        [1, 6],
        [8, 12]
    ]

def test_merge_intervals_no_overlap():
    assert merge_intervals([
        [1,3],
        [4,6]
    ]) == [
        [1,3],
        [4,6]
    ]

def test_merge_intervals_sort_no_overlap():
    assert merge_intervals([
        [4,8],
        [1,3]
    ]) == [
        [1,3],
        [4,8]
    ]

def test_merge_intervals_sort_with_overlap():
    assert merge_intervals([
        [1,2],
        [4,8],
        [2,3]
    ]) == [
        [1,3],
        [4,8]
    ]

def test_merge_intervals_with_multiple_overlap():
    assert merge_intervals([
        [1,2],
        [2,3],
        [3,8]
    ]) == [
        [1,8]
    ]

def test_merge_intervals_with_empty():
    assert merge_intervals([
    ]) == [
    ]

# Logger tests
def test_logger():
    logger: Logger = Logger();

    logger.log(LogEntry(message="Brain dump complete"))
    logger.log(LogEntry(message="Evaluation now available"))
    logger.log(LogEntry(message="Memory sync is complete"))

    logs = logger.get_logs()

    assert len(logs) == 3

    complete_logs = logger.search('COMPLETE')

    assert len(complete_logs) == 2

# Fib tests

# Slow fib
def test_fib_slow_negative():
    with pytest.raises(ValueError):
        fib_slow(-1)

def test_fib_slow_0():
    assert fib_slow(0) == 0

def test_fib_slow_1():
    assert fib_slow(1) == 1

def test_fib_slow_2():
    assert fib_slow(2) == 1

def test_fib_slow_3():
    assert fib_slow(3) == 2

def test_fib_slow_4():
    assert fib_slow(4) == 3

def test_fib_slow_5():
    assert fib_slow(5) == 5

def test_fib_slow_6():
    assert fib_slow(6) == 8

def test_fib_slow_7():
    assert fib_slow(7) == 13

def test_fib_slow_8():
    assert fib_slow(8) == 21

# Iterative fib
def test_fib_iterative_negative():
    with pytest.raises(ValueError):
        fib_iterative(-1)

def test_fib_iterative_0():
    assert fib_iterative(0) == 0

def test_fib_iterative_1():
    assert fib_iterative(1) == 1

def test_fib_iterative_2():
    assert fib_iterative(2) == 1

def test_fib_iterative_3():
    assert fib_iterative(3) == 2

def test_fib_iterative_4():
    assert fib_iterative(4) == 3

def test_fib_iterative_5():
    assert fib_iterative(5) == 5

def test_fib_iterative_6():
    assert fib_iterative(6) == 8

def test_fib_iterative_7():
    assert fib_iterative(7) == 13

def test_fib_iterative_8():
    assert fib_iterative(8) == 21

# Memoized fib
def test_fib_memoized_negative():
    with pytest.raises(ValueError):
        fib_memoized(-1)

def test_fib_memoized_0():
    assert fib_memoized(0) == 0

def test_fib_memoized_1():
    assert fib_memoized(1) == 1

def test_fib_memoized_2():
    assert fib_memoized(2) == 1

def test_fib_memoized_3():
    assert fib_memoized(3) == 2

def test_fib_memoized_4():
    assert fib_memoized(4) == 3

def test_fib_memoized_5():
    assert fib_memoized(5) == 5

def test_fib_memoized_6():
    assert fib_memoized(6) == 8

def test_fib_memoized_7():
    assert fib_memoized(7) == 13

def test_fib_memoized_8():
    assert fib_memoized(8) == 21

# Group anagrams
def test_group_anagrams_one_group():
    assert group_anagrams(["eat", "tea", "ate"]) == [["eat", "tea", "ate"]]

def test_group_anagrams_three_groups():
    assert group_anagrams(["eat", "tea", "ate", "listen", "silent", "fate"]) == [["eat", "tea", "ate"],["listen", "silent"],["fate"]]
