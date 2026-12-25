# Reference: rapidfuzz_github_io_RapidFuzz
> Source: https://rapidfuzz.github.io/RapidFuzz/ | Category: Python_Stdlib_Diagnostics_Data

RapidFuzz 4.0.1 documentation            Skip to content

   Back to top

   View this page

#

RapidFuzz is a Python library for comparing strings and finding the closest matches in large collections.

## Many metrics

Levenshtein, Damerau-Levenshtein, OSA, Indel, LCSseq, Hamming, Jaro and Jaro-Winkler, plus fuzzy ratios. Edit operations (editops / opcodes) show exactly how two strings differ.

## Fast

A C++ core with algorithmic optimizations and SIMD. The batch functions in `rapidfuzz.process` compare one string, or many, against whole lists of choices, with optional multithreading.

## Easy to use

RapidFuzz’s high level syntax makes it accessible and productive for programmers from any background or experience level.

## Compatible

RapidFuzz provides a pure python fallback for every algorithm. This ensures that the library works on platforms where compiling a C extension is not possible.

## Open source

Distributed under a MIT License, RapidFuzz is developed and maintained publicly on GitHub.
