# python/solutions.py
from dataclasses import dataclass
import string

@dataclass
class LogEntry:
    message: str


# Task 1 – String & Collections Implement most_common_word(text: str, stopwords: set[str] | None = None) -> str | None.
def most_common_word(text: str, stopwords: set[str] | None = None) -> str | None:
    """
    Return the most frequent word in the given text.

    Words are compared case-insensitively and punctuation is ignored.
    Stopwords are excluded if provided.

    Returns None if no valid words are found.
    """
    # Handle stopwords is None
    stopwords = stopwords or set()

    # Normalize text to lowercase (text and stopwords)
    text_norm = text.lower()

    stopwords_norm: set[str] = {}
    for stopword in stopwords:
        stopwords_norm[stopword.lower()] = stopword.lower()

    # Ignore punctuation from text
    text_cleaned = text_norm.translate(str.maketrans("", "", string.punctuation))

    # Split the text
    text_splits = text_cleaned.split()

    # Pull out any stopwords if there are any
    text_splits_no_stop = [split for split in text_splits if split not in stopwords_norm]

    # Count the words
    counts: dict[str, int] = {}
    for txt in text_splits_no_stop:
        counts[txt] = counts.get(txt, 0) + 1

    if not counts:
        return None
    
    # Get the first word with highest count
    max_word = max(counts, key=counts.get)

    return max_word

# Task 2 – Data Structures & Algorithms Implement merge_intervals(intervals: list[list[int]]) -> list[list[int]].
def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """
    Sorts intervals and merges the ones that overlap
    Assumes intervals are always two numbers [start, end], 
    where start <= end.

    EXAMPLE:

    intervals:
    [
       [4,6],
       [5,8]
    ]

    returns:
    [   
       [4,8]
    ]

    Returns [] if intervals is []
    """
    # Sorts intervals in place by first number ascending
    intervals.sort(key=lambda x: x[0])

    if len(intervals) == 0:
        return []

    result = [intervals[0]]

    for curr in intervals[1:]:
        prev = result[-1]
        if prev[1] >= curr[0]:
            prev[1] = max(prev[1], curr[1])
        else:
            result.append(curr)
        
    return result

# Task 3 – OOP Design & API Thinking Create a Logger class with log, get_logs, and search.
class Logger:
    """Simple in-memory logger with search capability."""
    def __init__(self) -> None:
        self.logs: list[LogEntry] = []

    # write a log (where to store it?)
    def log(self, log: LogEntry) -> None:
        self.logs.append(log)
        return None
    
    # get all the logs
    def get_logs(self) -> list[LogEntry]:
        return self.logs.copy()

    # search for logs that contain any of the match words
    def search(self, match: str) -> list[LogEntry]:
        match_words = match.split()

        logs = [log for log in self.logs if any(word.lower() in log.message.lower() for word in match_words)]

        return logs

# Task 4 – Debugging & Refactoring Fix fib function and provide iterative and memoized versions.
def fib_slow(n: int) -> int:
    """ Return the nth Fibonacci number using naive recursion.
        This is inefficient since it calculates the same value many times.
    """
    if n < 0:
        raise ValueError("n must be non-negative")

    if n <= 1:
        return n

    return fib_slow(n - 1) + fib_slow(n - 2)

def fib_iterative(n: int) -> int:
    """ Return the nth Fibonacci number using a loop.

        Each number is the sum of the two before it
        
             a, b,
        i:   0, 1, 2, 3, 4, 5, 6,  7,  8, ...
        fib: 0, 1, 1, 2, 3, 5, 8, 13, 21, ...

    """

    if n < 0:
        raise ValueError("n must be non-negative")

    b = 0
    a = 0

    if n == 0:
        return 0

    if n == 1:
        return 1

    # Loop from zero to n in fib steps
    for i in range(n):
        if i == 0:
            a = 0
            b = 0
        if i == 1:
            a = 0
            b = 1

        # Advance to right
        (a, b) = (b, a + b)

    return b

def fib_memoized(n: int) -> int:
    """ Return the nth Fibonacci number using naive recursion.
        This uses cache to store each of the fib values
    """
    cache = {}

    return fib_memoized_internal(n, cache)

def fib_memoized_internal(n: int, cache: dict[int,int]) -> int:
    """ Return the nth Fibonacci number using naive recursion.
        This uses cache to store each of the fib values
    """
    if n < 0:
        raise ValueError("n must be non-negative")

    if n <= 1:
        return n

    if n in cache:
        return cache[n]

    total = fib_memoized_internal(n - 1, cache) + fib_memoized_internal(n - 2, cache)

    cache[n] = total

    return total

# Task 5 – Hashing & Grouping Implement group_anagrams(words: list[str]) -> list[list[str]].
def group_anagrams(words: list[str]) -> list[list[str]]:
    """ Sort and group the anagrams that have the same key

        group_anagrams(["eat", "tea", "ate", "listen", "silent", "fate"]) 

        [["eat", "tea", "ate"],
         ["listen", "silent"],
         ["fate"]]

    """

    groups = {}

    for word in words:
        # Sort the anagrams
        key = "".join(sorted(word))

        # Group the anagrams
        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    return list(groups.values())