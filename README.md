# Leetcode-

[![Run all solutions](https://github.com/urstrulyrammukesh/Leetcode-/actions/workflows/tests.yml/badge.svg)](https://github.com/urstrulyrammukesh/Leetcode-/actions/workflows/tests.yml)

542 solutions in Python and 19 in SQL: LeetCode problems grouped by topic, 30 LeetCode Hard problems, and classic DSA problems. Every file runs its own tests:

```bash
python3 leetcode/lc0033_search_rotated_sorted_array.py
```

## LeetCode Quests completed

| Quest | Levels |
|---|---|
| Data Structures & Algorithms | 35/35 |
| Database (SQL) | 5/5 |
| System & Software Design | 5/5 |
| Maths | 7/7 |
| 2026 Spring Sprint | 9/9 |

## How I use this repo

Each file has the approach and its time/space cost at the top, and tests at the bottom; GitHub runs every file on each push (badge above).
Many of the newer solutions were written together with an AI pair programmer as worked examples. I read the approach, run it, and then re-solve the problem myself on LeetCode without looking.

## LeetCode by topic

497 problems in 14 topics.

### Arrays & Hashing (104)

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 1 | [Two Sum](arrays/lc0001_two_sum.py) | Easy | One pass with a hash map from value to index; look up target - x before storing x |
| 6 | [Zigzag Conversion](arrays/lc0006_zigzag_conversion.py) | Medium | Drop each character into its row while the row index bounces between the top and bottom; join the rows |
| 8 | [String to Integer (atoi)](arrays/lc0008_string_to_integer_atoi.py) | Medium | Skip spaces, read an optional sign, read digits until a non-digit, clamp to the 32-bit range |
| 14 | [Longest Common Prefix](arrays/lc0014_longest_common_prefix.py) | Easy | Sort the words; the common prefix of the whole list is the common prefix of the first and last word |
| 26 | [Remove Duplicates from Sorted Array](arrays/lc0026_remove_duplicates_from_sorted_array.py) | Easy | A write pointer keeps the next free slot; copy each value that differs from the last kept one |
| 27 | [Remove Element](arrays/lc0027_remove_element.py) | Easy | Write pointer: copy every value that is not val to the front |
| 31 | [Next Permutation](arrays/lc0031_next_permutation.py) | Medium | From the right find the first dip, swap it with the next bigger value on its right, reverse the tail |
| 36 | [Valid Sudoku](arrays/lc0036_valid_sudoku.py) | Medium | One pass with sets for each row, column and 3x3 box |
| 38 | [Count and Say](arrays/lc0038_count_and_say.py) | Medium | Build each term by run-length encoding the previous one: run length, then the digit |
| 48 | [Rotate Image](arrays/lc0048_rotate_image.py) | Medium | Transpose the matrix, then reverse each row. That is a 90 degree clockwise rotation, in place |
| 49 | [Group Anagrams](arrays/lc0049_group_anagrams.py) | Medium | Words that are anagrams share the same sorted letters; group by that key |
| 54 | [Spiral Matrix](arrays/lc0054_spiral_matrix.py) | Medium | Walk the outer layer with four boundaries (top, bottom, left, right) and shrink them after each side |
| 56 | [Merge Intervals](arrays/lc0056_merge_intervals.py) | Medium | Sort by start; extend the last merged interval while the next one overlaps it |
| 57 | [Insert Interval](arrays/lc0057_insert_interval.py) | Medium | Copy intervals that end before the new one, merge every overlapping one into it, then copy the rest |
| 58 | [Length of Last Word](arrays/lc0058_length_of_last_word.py) | Easy | From the end, skip trailing spaces, then count letters until the next space |
| 59 | [Spiral Matrix II](arrays/lc0059_spiral_matrix_ii.py) | Medium | Fill 1..n² with four shrinking boundaries, like Spiral Matrix in reverse |
| 68 | [Text Justification](arrays/lc0068_text_justification.py) | Hard | Greedily pack words into a line; spread the extra spaces evenly with the leftover going to the leftmost gaps; last line is left-justified |
| 73 | [Set Matrix Zeroes](arrays/lc0073_set_matrix_zeroes.py) | Medium | First record which rows and columns hold a zero, then clear them in a second pass |
| 88 | [Merge Sorted Array](arrays/lc0088_merge_sorted_array.py) | Easy | Fill nums1 from the back with the larger of the two tails, so nothing is overwritten |
| 118 | [Pascal's Triangle](arrays/lc0118_pascals_triangle.py) | Easy | Each row starts and ends with 1; every inner value is the sum of the two values above it |
| 119 | [Pascal's Triangle II](arrays/lc0119_pascals_triangle_ii.py) | Easy | One row updated in place from right to left (row[j] += row[j - 1]), then append 1 |
| 128 | [Longest Consecutive Sequence](arrays/lc0128_longest_consecutive_sequence.py) | Medium | Put numbers in a set and only start counting at x when x - 1 is missing (the start of a run) |
| 136 | [Single Number](arrays/lc0136_single_number.py) | Easy | XOR of all numbers: pairs cancel out (x ^ x = 0), only the single one is left |
| 151 | [Reverse Words in a String](arrays/lc0151_reverse_words_in_a_string.py) | Medium | split() drops extra spaces; reverse the words and join with single spaces |
| 164 | [Maximum Gap](arrays/lc0164_maximum_gap.py) | Medium | Bucket sort with bucket size (max-min)/(n-1): the biggest gap is always between buckets, so compare each bucket's min with the previous bucket's max |
| 165 | [Compare Version Numbers](arrays/lc0165_compare_version_numbers.py) | Medium | Compare the dot-separated parts as integers; a missing part counts as 0 |
| 169 | [Majority Element](arrays/lc0169_majority_element.py) | Easy | Boyer-Moore voting. The majority survives every pairwise cancellation |
| 189 | [Rotate Array](arrays/lc0189_rotate_array.py) | Medium | Reverse the whole array, then reverse the first k and the rest |
| 205 | [Isomorphic Strings](arrays/lc0205_isomorphic_strings.py) | Easy | Map characters both ways; a clash in either map means the strings are not isomorphic |
| 214 | [Shortest Palindrome](arrays/lc0214_shortest_palindrome.py) | Hard | KMP failure function of s + '#' + reverse(s) gives the longest palindromic prefix; put the reversed rest in front |
| 217 | [Contains Duplicate](arrays/lc0217_contains_duplicate.py) | Easy | A set drops repeats, so a duplicate exists when the set is smaller than the list |
| 220 | [Contains Duplicate III](arrays/lc0220_contains_duplicate_iii.py) | Hard | Buckets of width valueDiff+1 over a sliding window of indexDiff items; a match is in the same or a neighbouring bucket |
| 228 | [Summary Ranges](arrays/lc0228_summary_ranges.py) | Easy | Extend each run while the next number is one bigger; write "a->b" or just "a" |
| 229 | [Majority Element II](arrays/lc0229_majority_element_ii.py) | Medium | Boyer-Moore voting with two candidates, then check each really appears more than n/3 times |
| 238 | [Product of Array Except Self](arrays/lc0238_product_of_array_except_self.py) | Medium | Prefix products from the left, then multiply by suffix products from the right, no division |
| 242 | [Valid Anagram](arrays/lc0242_valid_anagram.py) | Easy | Two strings are anagrams when every character appears the same number of times |
| 273 | [Integer to English Words](arrays/lc0273_integer_to_english_words.py) | Hard | Split into groups of three digits (billion, million, thousand, rest) and spell each group with the same helper |
| 274 | [H-Index](arrays/lc0274_h_index.py) | Medium | Counting sort of citations (capped at n), then walk down from n until h papers have h or more |
| 284 | [Peeking Iterator](arrays/lc0284_peeking_iterator.py) | Medium | Always read one element ahead and cache it, so peek() returns the cache and next() returns it and reads the following one |
| 289 | [Game of Life](arrays/lc0289_game_of_life.py) | Medium | In place with two bits per cell: bit 0 is now, bit 1 is next; shift right at the end |
| 290 | [Word Pattern](arrays/lc0290_word_pattern.py) | Easy | Same idea as isomorphic strings, with letters on one side and words on the other |
| 299 | [Bulls and Cows](arrays/lc0299_bulls_and_cows.py) | Medium | Count bulls directly; cows = sum of min(counts) of the leftover digits |
| 303 | [Range Sum Query - Immutable](arrays/lc0303_range_sum_query_immutable.py) | Easy | Prefix sums: sum(l..r) = prefix[r + 1] - prefix[l] |
| 304 | [Range Sum Query 2D - Immutable](arrays/lc0304_range_sum_query_2d_immutable.py) | Medium | 2D prefix sums; a rectangle is one prefix minus two prefixes plus the corner counted twice |
| 307 | [Range Sum Query - Mutable](arrays/lc0307_range_sum_query_mutable.py) | Medium | Fenwick (binary indexed) tree: point update and prefix sum both in O(log n) |
| 315 | [Count of Smaller Numbers After Self](arrays/lc0315_count_of_smaller_numbers_after_self.py) | Hard | Walk from the right and keep a Fenwick tree of values seen; count how many seen values are smaller |
| 324 | [Wiggle Sort II](arrays/lc0324_wiggle_sort_ii.py) | Medium | Sort, then put the smaller half (reversed) on even indexes and the larger half (reversed) on odd ones so equal values never touch |
| 334 | [Increasing Triplet Subsequence](arrays/lc0334_increasing_triplet_subsequence.py) | Medium | Track the smallest 'first' and 'second'; anything bigger than second wins |
| 336 | [Palindrome Pairs](arrays/lc0336_palindrome_pairs.py) | Hard | Map each reversed word to its index; split every word into prefix + suffix and look up the reverse of the non-palindromic part |
| 347 | [Top K Frequent Elements](arrays/lc0347_top_k_frequent_elements.py) | Medium | Bucket sort by frequency |
| 349 | [Intersection of Two Arrays](arrays/lc0349_intersection_of_two_arrays.py) | Easy | Set intersection |
| 350 | [Intersection of Two Arrays II](arrays/lc0350_intersection_of_two_arrays_ii.py) | Easy | Count one array, keep values from the other while the count lasts |
| 352 | [Data Stream as Disjoint Intervals](arrays/lc0352_data_stream_as_disjoint_intervals.py) | Hard | Store the numbers in a set; getIntervals() walks them in sorted order and merges consecutive values into ranges |
| 380 | [Insert Delete GetRandom O(1)](arrays/lc0380_insert_delete_getrandom_o_1.py) | Medium | A list for random picks plus a map value -> index; delete by swapping with the last element |
| 381 | [Insert Delete GetRandom O(1) - Duplicates allowed](arrays/lc0381_insert_delete_getrandom_o1_duplicates_allowed.py) | Hard | Values in a list + for each value a set of its indexes; delete by moving the last element into the removed slot |
| 383 | [Ransom Note](arrays/lc0383_ransom_note.py) | Easy | Count magazine letters; each note letter must still have one left |
| 387 | [First Unique Character in a String](arrays/lc0387_first_unique_character_in_a_string.py) | Easy | Count letters, return the first index with count 1 |
| 395 | [Longest Substring with At Least K Repeating Characters](arrays/lc0395_longest_substring_with_at_least_k_repeating_characters.py) | Medium | Divide and conquer: a letter seen fewer than k times can't be in the answer, so split on it and solve each part |
| 398 | [Random Pick Index](arrays/lc0398_random_pick_index.py) | Medium | Precompute value -> list of indexes once; each pick is a random choice from that list |
| 414 | [Third Maximum Number](arrays/lc0414_third_maximum_number.py) | Easy | Distinct values sorted high to low; the third one if it exists, else the largest |
| 423 | [Reconstruct Original Digits from English](arrays/lc0423_reconstruct_original_digits_from_english.py) | Medium | Some letters belong to one digit word only (z, w, u, x, g); count those first, then subtract to get the rest |
| 434 | [Number of Segments in a String](arrays/lc0434_number_of_segments_in_a_string.py) | Easy | split() with no argument drops every run of spaces, so the number of pieces is the answer |
| 435 | [Non-overlapping Intervals](arrays/lc0435_non_overlapping_intervals.py) | Medium | Greedy: sort by end and keep every interval that starts after the last kept end; the rest must go |
| 442 | [Find All Duplicates in an Array](arrays/lc0442_find_all_duplicates_in_an_array.py) | Medium | Flip the sign at index |v| - 1; already negative means v repeats |
| 447 | [Number of Boomerangs](arrays/lc0447_number_of_boomerangs.py) | Medium | For each middle point count points by squared distance; c points at the same distance give c*(c-1) ordered pairs |
| 448 | [Find All Numbers Disappeared in an Array](arrays/lc0448_find_all_numbers_disappeared_in_an_array.py) | Easy | For every value v, mark index v-1 by making it negative |
| 454 | [4Sum II](arrays/lc0454_4sum_ii.py) | Medium | Meet in the middle: count a + b, look up -(c + d) |
| 459 | [Repeated Substring Pattern](arrays/lc0459_repeated_substring_pattern.py) | Easy | s is a repeated block exactly when s appears inside (s + s) with the first and last letters removed |
| 460 | [LFU Cache](arrays/lc0460_lfu_cache.py) | Hard | key -> value and key -> frequency, plus frequency -> OrderedDict of keys (oldest first); track the minimum frequency for O(1) eviction |
| 468 | [Validate IP Address](arrays/lc0468_validate_ip_address.py) | Medium | Split on '.' or ':' and check every part: IPv4 = 4 decimal parts 0-255 with no leading zeros; IPv6 = 8 hex parts of 1-4 digits |
| 482 | [License Key Formatting](arrays/lc0482_license_key_formatting.py) | Easy | Drop dashes and upper-case; the first group takes len % k letters (or k), every later group k |
| 493 | [Reverse Pairs](arrays/lc0493_reverse_pairs.py) | Hard | Merge sort: before merging two sorted halves, count pairs left > 2 * right with a moving pointer |
| 495 | [Teemo Attacking](arrays/lc0495_teemo_attacking.py) | Easy | Each attack adds min(duration, gap to the next attack); the last one adds the full duration |
| 498 | [Diagonal Traverse](arrays/lc0498_diagonal_traverse.py) | Medium | Collect each anti-diagonal r + c = d top to bottom, and reverse it on even d so the walk zigzags |
| 500 | [Keyboard Row](arrays/lc0500_keyboard_row.py) | Easy | Keep a word if its set of letters is a subset of one keyboard row's letters |
| 506 | [Relative Ranks](arrays/lc0506_relative_ranks.py) | Easy | Sort indexes by score high to low; the first three get medals, the rest their place number |
| 520 | [Detect Capital](arrays/lc0520_detect_capital.py) | Easy | Valid when the word is all upper, all lower, or only the first letter is upper |
| 521 | [Longest Uncommon Subsequence I](arrays/lc0521_longest_uncommon_subsequence_i.py) | Easy | If the strings differ, the longer one (whole) is not a subsequence of the other; if equal, there is none |
| 523 | [Continuous Subarray Sum](arrays/lc0523_continuous_subarray_sum.py) | Medium | Prefix sums mod k: the same remainder at two indexes at least 2 apart means a multiple of k between them |
| 525 | [Contiguous Array](arrays/lc0525_contiguous_array.py) | Medium | 0 -> -1, 1 -> +1; equal running sums mark a balanced subarray |
| 532 | [K-diff Pairs in an Array](arrays/lc0532_k_diff_pairs_in_an_array.py) | Medium | Count values; for k = 0 count values seen twice, else count x with x + k also present |
| 539 | [Minimum Time Difference](arrays/lc0539_minimum_time_difference.py) | Medium | Convert to minutes and sort; check neighbours and the wrap-around gap from the last time to the first |
| 560 | [Subarray Sum Equals K](arrays/lc0560_subarray_sum_equals_k.py) | Medium | Count prefix sums seen so far; a subarray ending here sums to k when prefix - k was seen before |
| 605 | [Can Place Flowers](arrays/lc0605_can_place_flowers.py) | Easy | Walk the bed and plant greedily wherever the spot and both neighbours are empty |
| 645 | [Set Mismatch](arrays/lc0645_set_mismatch.py) | Easy | sum(nums) - sum(set) is the duplicate; 1..n sum minus sum(set) is the missing number |
| 686 | [Repeated String Match](arrays/lc0686_repeated_string_match.py) | Medium | Repeat a just enough times to cover b; if b is not inside that or one more copy, it never will be |
| 731 | [My Calendar II](arrays/lc0731_my_calendar_ii.py) | Medium | Keep all bookings and their pairwise overlaps; a new booking fails if it hits an existing overlap |
| 796 | [Rotate String](arrays/lc0796_rotate_string.py) | Easy | goal is a rotation of s exactly when it has the same length and appears inside s + s |
| 831 | [Masking Personal Information](arrays/lc0831_masking_personal_information.py) | Medium | Email: lower-case, keep first and last letter of the name. Phone: keep the last 4 digits and mask the country code by digit count |
| 912 | [Sort an Array](arrays/lc0912_sort_an_array.py) | Medium | Bottom-up merge sort: merge runs of width 1, 2, 4, ... without built-in sorting |
| 1200 | [Minimum Absolute Difference](arrays/lc1200_minimum_absolute_difference.py) | Easy | Sort; the smallest gap is between neighbours, then list every neighbour pair with that gap |
| 1365 | [How Many Numbers Are Smaller Than the Current Number](arrays/lc1365_how_many_numbers_are_smaller_than_the_current_number.py) | Easy | Sort a copy; a value's first index in the sorted copy is how many numbers are smaller |
| 1392 | [Longest Happy Prefix](arrays/lc1392_longest_happy_prefix.py) | Hard | KMP failure function: its last value is the longest proper prefix that is also a suffix |
| 1470 | [Shuffle the Array](arrays/lc1470_shuffle_the_array.py) | Easy | Zip the first half with the second half and flatten the pairs |
| 1476 | [Subrectangle Queries](arrays/lc1476_subrectangle_queries.py) | Medium | Record updates instead of applying them; a read checks updates newest-first and falls back to the original grid |
| 1590 | [Make Sum Divisible by P](arrays/lc1590_make_sum_divisible_by_p.py) | Medium | Remove the shortest subarray whose sum % p equals total % p: prefix sums mod p with the last index of each remainder |
| 1664 | [Ways to Make a Fair Array](arrays/lc1664_ways_to_make_a_fair_array.py) | Medium | Prefix sums of even and odd positions; removing index i swaps the parity of everything to its right |
| 1700 | [Number of Students Unable to Eat Lunch](arrays/lc1700_number_of_students_unable_to_eat_lunch.py) | Easy | Order in the queue does not matter: count wanted sandwich types and stop at the first top sandwich nobody wants |
| 1732 | [Find the Highest Altitude](arrays/lc1732_find_the_highest_altitude.py) | Easy | Running prefix sum of the gains; track the maximum (starting at 0) |
| 1887 | [Reduction Operations to Make the Array Elements Equal](arrays/lc1887_reduction_operations_to_make_the_array_elements_equal.py) | Medium | Sort; each element costs as many operations as there are distinct smaller values |
| 1929 | [Concatenation of Array](arrays/lc1929_concatenation_of_array.py) | Easy | The answer is nums followed by nums again |
| 2043 | [Simple Bank System](arrays/lc2043_simple_bank_system.py) | Medium | Validate account numbers and balances before every operation; accounts are 1-indexed |
| 2073 | [Time Needed to Buy Tickets](arrays/lc2073_time_needed_to_buy_tickets.py) | Easy | People up to k buy at most tickets[k] times, people after k at most tickets[k] - 1 times |
| 2223 | [Sum of Scores of Built Strings](arrays/lc2223_sum_of_scores_of_built_strings.py) | Hard | Z-function: z[i] is the common prefix of s and s[i:], which is exactly each score; add them up |

### Two Pointers (22)

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 11 | [Container With Most Water](two_pointers/lc0011_container_with_most_water.py) | Medium | Two pointers at both ends |
| 15 | [3Sum](two_pointers/lc0015_3sum.py) | Medium | Sort, fix one number, then two pointers on the rest |
| 16 | [3Sum Closest](two_pointers/lc0016_3sum_closest.py) | Medium | Sort, fix one number, two pointers on the rest, keep the sum closest to the target |
| 18 | [4Sum](two_pointers/lc0018_4sum.py) | Medium | Sort, fix two numbers with two loops, then two pointers on the rest, skipping duplicates |
| 28 | [Find the Index of the First Occurrence in a String](two_pointers/lc0028_find_the_index_of_the_first_occurrence_in_a_string.py) | Easy | KMP: a prefix table lets the scan move forward only, never back |
| 75 | [Sort Colors](two_pointers/lc0075_sort_colors.py) | Medium | Dutch national flag. Three pointers keep 0s on the left, 2s on the right, 1s in the middle |
| 80 | [Remove Duplicates from Sorted Array II](two_pointers/lc0080_remove_duplicates_from_sorted_array_ii.py) | Medium | Write pointer: keep x unless it equals the value two slots back (that would make three) |
| 125 | [Valid Palindrome](two_pointers/lc0125_valid_palindrome.py) | Easy | Two pointers from both ends, skipping anything that is not a letter or digit |
| 167 | [Two Sum II - Input Array Is Sorted](two_pointers/lc0167_two_sum_ii_input_array_is_sorted.py) | Medium | Two pointers. If the sum is too small move left up, if too big move right down |
| 283 | [Move Zeroes](two_pointers/lc0283_move_zeroes.py) | Easy | A write pointer swaps every non-zero forward, so zeros drift to the end in place |
| 287 | [Find the Duplicate Number](two_pointers/lc0287_find_the_duplicate_number.py) | Medium | Floyd's cycle detection on i -> nums[i]; the cycle start is the duplicate |
| 344 | [Reverse String](two_pointers/lc0344_reverse_string.py) | Easy | Swap the two ends and move both pointers inward |
| 345 | [Reverse Vowels of a String](two_pointers/lc0345_reverse_vowels_of_a_string.py) | Easy | Pointers from both ends skip consonants and swap vowels |
| 392 | [Is Subsequence](two_pointers/lc0392_is_subsequence.py) | Easy | Walk t once and advance a pointer in s on every match |
| 443 | [String Compression](two_pointers/lc0443_string_compression.py) | Medium | Read pointer over runs, write pointer writes the letter and the run length in place |
| 457 | [Circular Array Loop](two_pointers/lc0457_circular_array_loop.py) | Medium | Floyd slow/fast pointers from each start, moving only while the direction stays the same; reject 1-length loops; zero out explored paths |
| 481 | [Magical String](two_pointers/lc0481_magical_string.py) | Medium | Generate the string with a read pointer: s[i] says how many copies of the next (alternating) digit to append |
| 524 | [Longest Word in Dictionary through Deleting](two_pointers/lc0524_longest_word_in_dictionary_through_deleting.py) | Medium | Try words longest first (ties alphabetical); the first one that is a subsequence of s wins |
| 541 | [Reverse String II](two_pointers/lc0541_reverse_string_ii.py) | Easy | Every 2k block, reverse its first k characters in place |
| 633 | [Sum of Square Numbers](two_pointers/lc0633_sum_of_square_numbers.py) | Medium | Two pointers a = 0 and b = isqrt(c), moving towards each other by comparing a^2 + b^2 with c |
| 680 | [Valid Palindrome II](two_pointers/lc0680_valid_palindrome_ii.py) | Easy | Two pointers; on the first mismatch try skipping either the left or the right character |
| 977 | [Squares of a Sorted Array](two_pointers/lc0977_squares_of_a_sorted_array.py) | Easy | The biggest square is at one of the two ends; fill the answer from the back |

### Sliding Window (14)

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 3 | [Longest Substring Without Repeating Characters](sliding_window/lc0003_longest_substring_without_repeating_characters.py) | Medium | Keep the last index of each character; when a repeat appears inside the window, move the left edge past it |
| 30 | [Substring with Concatenation of All Words](sliding_window/lc0030_substring_with_concatenation_of_all_words.py) | Hard | For each of the L offsets, slide a window word by word, counting words and shrinking when a word appears too often |
| 121 | [Best Time to Buy and Sell Stock](sliding_window/lc0121_best_time_to_buy_and_sell_stock.py) | Easy | Keep the lowest price seen so far |
| 187 | [Repeated DNA Sequences](sliding_window/lc0187_repeated_dna_sequences.py) | Medium | Slide a 10-letter window; a set of seen windows finds the repeats |
| 219 | [Contains Duplicate II](sliding_window/lc0219_contains_duplicate_ii.py) | Easy | Remember each value's last index; a repeat within k of it is the answer |
| 424 | [Longest Repeating Character Replacement](sliding_window/lc0424_longest_repeating_character_replacement.py) | Medium | Sliding window. A window is fine while (length - count of its most common letter) <= k |
| 438 | [Find All Anagrams in a String](sliding_window/lc0438_find_all_anagrams_in_a_string.py) | Medium | Fixed-size sliding window of letter counts |
| 485 | [Max Consecutive Ones](sliding_window/lc0485_max_consecutive_ones.py) | Easy | Count the current run of 1s, reset on 0, keep the best |
| 567 | [Permutation in String](sliding_window/lc0567_permutation_in_string.py) | Medium | Slide a window of len(s1) over s2 and compare letter counts |
| 643 | [Maximum Average Subarray I](sliding_window/lc0643_maximum_average_subarray_i.py) | Easy | Fixed window of size k: add the new number, drop the one leaving |
| 904 | [Fruit Into Baskets](sliding_window/lc0904_fruit_into_baskets.py) | Medium | Longest window with at most two distinct values: shrink from the left when a third type appears |
| 1004 | [Max Consecutive Ones III](sliding_window/lc1004_max_consecutive_ones_iii.py) | Medium | Longest window with at most k zeros: move the left edge whenever there are too many zeros |
| 1358 | [Number of Substrings Containing All Three Characters](sliding_window/lc1358_number_of_substrings_containing_all_three_characters.py) | Medium | For each end index, every start up to the smallest last-seen index of a, b, c gives a valid substring |
| 1423 | [Maximum Points You Can Obtain from Cards](sliding_window/lc1423_maximum_points_you_can_obtain_from_cards.py) | Medium | The cards left behind form a window of n - k; total minus the smallest such window |

### Stack (29)

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 20 | [Valid Parentheses](stack/lc0020_valid_parentheses.py) | Easy | Push opening brackets; every closing bracket must match the top of the stack |
| 22 | [Generate Parentheses](stack/lc0022_generate_parentheses.py) | Medium | Backtracking. Add '(' while some are left, and ')' only when it would not close more than opened |
| 71 | [Simplify Path](stack/lc0071_simplify_path.py) | Medium | Split on '/', push folder names, pop on '..', ignore '.' and empty parts |
| 150 | [Evaluate Reverse Polish Notation](stack/lc0150_evaluate_reverse_polish_notation.py) | Medium | Push numbers on a stack |
| 155 | [Min Stack](stack/lc0155_min_stack.py) | Medium | Store (value, minimum so far) pairs so getMin is the top pair's second item |
| 224 | [Basic Calculator](stack/lc0224_basic_calculator.py) | Hard | Running result and sign; on '(' push (result, sign) and start fresh, on ')' fold the inner result back in |
| 225 | [Implement Stack using Queues](stack/lc0225_implement_stack_using_queues.py) | Easy | One queue: after each push, rotate the older items behind the new one |
| 227 | [Basic Calculator II](stack/lc0227_basic_calculator_ii.py) | Medium | Push +/- numbers on a stack, apply * and / to the top right away, then sum the stack |
| 232 | [Implement Queue using Stacks](stack/lc0232_implement_queue_using_stacks.py) | Easy | Push onto an in-stack; when popping, refill the out-stack only when it is empty (amortised O(1)) |
| 316 | [Remove Duplicate Letters](stack/lc0316_remove_duplicate_letters.py) | Medium | Monotonic stack: pop a bigger letter if it appears again later, then push the current letter once |
| 331 | [Verify Preorder Serialization of a Binary Tree](stack/lc0331_verify_preorder_serialization_of_a_binary_tree.py) | Medium | Count open child slots: every node fills one slot, a real node opens two; slots must never run out early and end at zero |
| 341 | [Flatten Nested List Iterator](stack/lc0341_flatten_nested_list_iterator.py) | Medium | Keep a stack of items in reverse order; hasNext() unpacks lists on top until an integer is on top |
| 385 | [Mini Parser](stack/lc0385_mini_parser.py) | Medium | Scan once with a stack of open lists: '[' opens a list, digits build a number, ',' or ']' closes the number, ']' closes the list |
| 388 | [Longest Absolute File Path](stack/lc0388_longest_absolute_file_path.py) | Medium | Depth = number of tabs; keep the path length up to each depth and measure every file against it |
| 394 | [Decode String](stack/lc0394_decode_string.py) | Medium | On '[' push the current text and repeat count; on ']' pop and repeat the inner text |
| 402 | [Remove K Digits](stack/lc0402_remove_k_digits.py) | Medium | Monotonic increasing stack: pop bigger digits while removals remain, then strip leading zeros |
| 456 | [132 Pattern](stack/lc0456_132_pattern.py) | Medium | From the right with a decreasing stack; popped values are the best '2', a smaller value is the '1' |
| 496 | [Next Greater Element I](stack/lc0496_next_greater_element_i.py) | Easy | Monotonic decreasing stack over nums2 gives every number's next greater element in one pass |
| 503 | [Next Greater Element II](stack/lc0503_next_greater_element_ii.py) | Medium | Monotonic stack of indexes, walking the array twice so the search wraps around |
| 636 | [Exclusive Time of Functions](stack/lc0636_exclusive_time_of_functions.py) | Medium | Stack of running functions; on each log, credit the time since the previous log to the function on top |
| 735 | [Asteroid Collision](stack/lc0735_asteroid_collision.py) | Medium | Stack of survivors; a left-moving asteroid destroys smaller right-movers on top of the stack |
| 739 | [Daily Temperatures](stack/lc0739_daily_temperatures.py) | Medium | Monotonic decreasing stack of indices |
| 853 | [Car Fleet](stack/lc0853_car_fleet.py) | Medium | Go from the car nearest the target backwards |
| 1209 | [Remove All Adjacent Duplicates in String II](stack/lc1209_remove_all_adjacent_duplicates_in_string_ii.py) | Medium | Stack of [character, run length]; pop a run as soon as it reaches k |
| 1249 | [Minimum Remove to Make Valid Parentheses](stack/lc1249_minimum_remove_to_make_valid_parentheses.py) | Medium | Stack of open-bracket indexes: drop a ')' with no partner, and drop every '(' still on the stack at the end |
| 1441 | [Build an Array With Stack Operations](stack/lc1441_build_an_array_with_stack_operations.py) | Medium | Walk 1..n; numbers not in target get Push then Pop, numbers in target get Push |
| 1475 | [Final Prices With a Special Discount in a Shop](stack/lc1475_final_prices_with_a_special_discount_in_a_shop.py) | Easy | Monotonic stack: the next price <= the current one pops it and becomes its discount |
| 1944 | [Number of Visible People in a Queue](stack/lc1944_number_of_visible_people_in_a_queue.py) | Hard | Scan from the right with a decreasing stack: everyone shorter you pop is visible, plus the first taller one left on the stack |
| 2940 | [Find Building Where Alice and Bob Can Meet](stack/lc2940_find_building_where_alice_and_bob_can_meet.py) | Hard | Answer easy queries directly; for the rest, sweep from the right with a monotonic stack and binary search the first taller building |

### Binary Search (22)

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 34 | [Find First and Last Position of Element in Sorted Array](binary_search/lc0034_find_first_and_last_position_of_element_in_sorted_array.py) | Medium | Two binary searches: the first index >= target, and the first index > target |
| 35 | [Search Insert Position](binary_search/lc0035_search_insert_position.py) | Easy | Lower-bound binary search: the first index whose value is >= target |
| 74 | [Search a 2D Matrix](binary_search/lc0074_search_a_2d_matrix.py) | Medium | The rows join into one sorted list, so binary search index i as cell (i // cols, i % cols) |
| 81 | [Search in Rotated Sorted Array II](binary_search/lc0081_search_in_rotated_sorted_array_ii.py) | Medium | Binary search on the sorted half; when both ends equal the middle, shrink both ends by one |
| 153 | [Find Minimum in Rotated Sorted Array](binary_search/lc0153_find_minimum_in_rotated_sorted_array.py) | Medium | Binary search against the right end |
| 162 | [Find Peak Element](binary_search/lc0162_find_peak_element.py) | Medium | If nums[mid] < nums[mid + 1] a peak lies to the right, otherwise at mid or to the left |
| 240 | [Search a 2D Matrix II](binary_search/lc0240_search_a_2d_matrix_ii.py) | Medium | Start top-right: too big moves left, too small moves down |
| 275 | [H-Index II](binary_search/lc0275_h_index_ii.py) | Medium | Binary search the first index i with citations[i] >= n - i; the answer is n - i |
| 278 | [First Bad Version](binary_search/lc0278_first_bad_version.py) | Easy | Binary search for the first version where isBadVersion is true |
| 327 | [Count of Range Sum](binary_search/lc0327_count_of_range_sum.py) | Hard | Prefix sums + merge sort: while both halves are sorted, two moving pointers count right-half prefixes within [lower, upper] of each left one |
| 367 | [Valid Perfect Square](binary_search/lc0367_valid_perfect_square.py) | Easy | Binary search for an integer r with r * r == num, without using sqrt |
| 436 | [Find Right Interval](binary_search/lc0436_find_right_interval.py) | Medium | Sort the starts with their indexes; for each end, binary search the first start >= end |
| 441 | [Arranging Coins](binary_search/lc0441_arranging_coins.py) | Easy | Largest k with k(k+1)/2 <= n, solved directly: k = (isqrt(8n + 1) - 1) // 2 |
| 475 | [Heaters](binary_search/lc0475_heaters.py) | Medium | Sort heaters; for each house binary search the nearest heater on each side; the radius is the worst house |
| 540 | [Single Element in a Sorted Array](binary_search/lc0540_single_element_in_a_sorted_array.py) | Medium | Pairs start at even indexes before the single element; binary search on even mids |
| 704 | [Binary Search](binary_search/lc0704_binary_search.py) | Easy | Classic binary search on a closed range [lo, hi] |
| 715 | [Range Module](binary_search/lc0715_range_module.py) | Hard | Keep a sorted flat list of interval boundaries; the parity of a bisect position tells if a point is inside a tracked range |
| 852 | [Peak Index in a Mountain Array](binary_search/lc0852_peak_index_in_a_mountain_array.py) | Medium | Climb toward the bigger neighbour: if arr[mid] < arr[mid + 1] the peak is to the right |
| 875 | [Koko Eating Bananas](binary_search/lc0875_koko_eating_bananas.py) | Medium | Binary search on the eating speed k |
| 981 | [Time Based Key-Value Store](binary_search/lc0981_time_based_key_value_store.py) | Medium | Per key, keep timestamps (always increasing) and values in lists |
| 1011 | [Capacity To Ship Packages Within D Days](binary_search/lc1011_capacity_to_ship_packages_within_d_days.py) | Medium | Binary search on the answer: the smallest capacity whose greedy loading needs at most `days` days |
| 2080 | [Range Frequency Queries](binary_search/lc2080_range_frequency_queries.py) | Medium | Store the sorted positions of every value; a query is two binary searches in that value's list |

### Linked List (26)

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 2 | [Add Two Numbers](linked_list/lc0002_add_two_numbers.py) | Medium | Add digit by digit like on paper, carrying into the next node |
| 19 | [Remove Nth Node From End of List](linked_list/lc0019_remove_nth_node_from_end_of_list.py) | Medium | Move a fast pointer n steps ahead, then move both |
| 21 | [Merge Two Sorted Lists](linked_list/lc0021_merge_two_sorted_lists.py) | Easy | Walk both lists with a dummy head, always attaching the smaller node |
| 24 | [Swap Nodes in Pairs](linked_list/lc0024_swap_nodes_in_pairs.py) | Medium | Use a dummy head and rewire each pair: prev -> b -> a -> rest |
| 61 | [Rotate List](linked_list/lc0061_rotate_list.py) | Medium | Make the list a ring, then cut it len - k % len steps from the old head |
| 82 | [Remove Duplicates from Sorted List II](linked_list/lc0082_remove_duplicates_from_sorted_list_ii.py) | Medium | Dummy head; when a run of equal values starts, skip the whole run |
| 83 | [Remove Duplicates from Sorted List](linked_list/lc0083_remove_duplicates_from_sorted_list.py) | Easy | Skip the next node while it holds the same value |
| 86 | [Partition List](linked_list/lc0086_partition_list.py) | Medium | Build a 'smaller' list and a 'rest' list in one pass, then link them |
| 92 | [Reverse Linked List II](linked_list/lc0092_reverse_linked_list_ii.py) | Medium | Walk to the node before `left`, then move each next node to the front of the sublist (head insertion) |
| 138 | [Copy List with Random Pointer](linked_list/lc0138_copy_list_with_random_pointer.py) | Medium | Weave copies between the originals, set random via original.random.next, then unweave |
| 141 | [Linked List Cycle](linked_list/lc0141_linked_list_cycle.py) | Easy | Floyd's tortoise and hare. A fast pointer catches the slow one only if there is a loop |
| 142 | [Linked List Cycle II](linked_list/lc0142_linked_list_cycle_ii.py) | Medium | Floyd: after slow and fast meet, a pointer from the head and one from the meeting point meet at the cycle start |
| 143 | [Reorder List](linked_list/lc0143_reorder_list.py) | Medium | Find the middle, reverse the second half, then weave the two halves together |
| 146 | [LRU Cache](linked_list/lc0146_lru_cache.py) | Medium | An OrderedDict keeps keys in use order |
| 147 | [Insertion Sort List](linked_list/lc0147_insertion_sort_list.py) | Medium | Insert each node into a sorted list behind a dummy head; restart the search only when needed |
| 148 | [Sort List](linked_list/lc0148_sort_list.py) | Medium | Merge sort: split at the middle with slow/fast pointers, sort both halves, merge |
| 160 | [Intersection of Two Linked Lists](linked_list/lc0160_intersection_of_two_linked_lists.py) | Easy | Two pointers that switch to the other list at the end meet at the intersection (or both reach None) |
| 203 | [Remove Linked List Elements](linked_list/lc0203_remove_linked_list_elements.py) | Easy | Dummy head so the first node can be removed like any other |
| 206 | [Reverse Linked List](linked_list/lc0206_reverse_linked_list.py) | Easy | Walk the list and point each node back at the previous one |
| 234 | [Palindrome Linked List](linked_list/lc0234_palindrome_linked_list.py) | Easy | Find the middle with slow/fast pointers, reverse the second half, compare both halves |
| 237 | [Delete Node in a Linked List](linked_list/lc0237_delete_node_in_a_linked_list.py) | Medium | Copy the next node's value into this one and unlink the next node |
| 328 | [Odd Even Linked List](linked_list/lc0328_odd_even_linked_list.py) | Medium | Build the odd and even chains in one pass, then attach the even chain after the odd one |
| 382 | [Linked List Random Node](linked_list/lc0382_linked_list_random_node.py) | Medium | Reservoir sampling: walk the list and keep the i-th value with probability 1/i, so every node is equally likely |
| 432 | [All O`one Data Structure](linked_list/lc0432_all_oone_data_structure.py) | Hard | Doubly linked list of count buckets in increasing order, each holding its keys; a key moves to the neighbouring bucket, so min and max are the two ends |
| 445 | [Add Two Numbers II](linked_list/lc0445_add_two_numbers_ii.py) | Medium | Push digits on stacks, add from the top, build the answer from the front |
| 876 | [Middle of the Linked List](linked_list/lc0876_middle_of_the_linked_list.py) | Easy | Slow moves one step, fast moves two; when fast ends, slow is in the middle |

### Trees (54)

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 94 | [Binary Tree Inorder Traversal](trees/lc0094_binary_tree_inorder_traversal.py) | Easy | Iterative: go left as far as possible pushing nodes, then visit and turn right |
| 95 | [Unique Binary Search Trees II](trees/lc0095_unique_binary_search_trees_ii.py) | Medium | Every value as root; combine all left and right subtrees of its ranges (memoised) |
| 98 | [Validate Binary Search Tree](trees/lc0098_validate_binary_search_tree.py) | Medium | Pass down the allowed (low, high) range |
| 99 | [Recover Binary Search Tree](trees/lc0099_recover_binary_search_tree.py) | Medium | Inorder walk finds the out-of-order pair(s); swap the first bad and last bad values |
| 100 | [Same Tree](trees/lc0100_same_tree.py) | Easy | Two trees match if the roots match and both pairs of subtrees match |
| 101 | [Symmetric Tree](trees/lc0101_symmetric_tree.py) | Easy | Two subtrees mirror each other when their roots match and outer/inner children mirror too |
| 102 | [Binary Tree Level Order Traversal](trees/lc0102_binary_tree_level_order_traversal.py) | Medium | BFS with a queue, handling one whole level per loop |
| 103 | [Binary Tree Zigzag Level Order Traversal](trees/lc0103_binary_tree_zigzag_level_order_traversal.py) | Medium | Normal BFS by levels; reverse every second level |
| 104 | [Maximum Depth of Binary Tree](trees/lc0104_maximum_depth_of_binary_tree.py) | Easy | Depth of a node is 1 + the deeper of its two subtrees |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](trees/lc0105_construct_binary_tree_from_preorder_and_inorder_traversal.py) | Medium | The next preorder value is the root |
| 106 | [Construct Binary Tree from Inorder and Postorder Traversal](trees/lc0106_construct_binary_tree_from_inorder_and_postorder_traversal.py) | Medium | Postorder's last value is the root; its inorder position splits the subtrees (build right first) |
| 107 | [Binary Tree Level Order Traversal II](trees/lc0107_binary_tree_level_order_traversal_ii.py) | Medium | BFS level by level, then reverse the levels |
| 108 | [Convert Sorted Array to Binary Search Tree](trees/lc0108_convert_sorted_array_to_binary_search_tree.py) | Easy | The middle element becomes the root; build both halves the same way (height-balanced) |
| 109 | [Convert Sorted List to Binary Search Tree](trees/lc0109_convert_sorted_list_to_binary_search_tree.py) | Medium | Count nodes, then build in inorder so each list node becomes the next root |
| 110 | [Balanced Binary Tree](trees/lc0110_balanced_binary_tree.py) | Easy | DFS returns the height, or -1 as soon as any subtree is unbalanced |
| 111 | [Minimum Depth of Binary Tree](trees/lc0111_minimum_depth_of_binary_tree.py) | Easy | BFS: the first leaf reached gives the minimum depth |
| 112 | [Path Sum](trees/lc0112_path_sum.py) | Easy | Subtract each value on the way down; at a leaf the remainder must be zero |
| 113 | [Path Sum II](trees/lc0113_path_sum_ii.py) | Medium | Backtracking DFS that keeps the current path and records it at leaves that hit the target |
| 114 | [Flatten Binary Tree to Linked List](trees/lc0114_flatten_binary_tree_to_linked_list.py) | Medium | Move the left subtree to the right and hang the old right subtree under its rightmost node, O(1) space |
| 116 | [Populating Next Right Pointers in Each Node](trees/lc0116_populating_next_right_pointers_in_each_node.py) | Medium | Walk each level through the next pointers already set and link the level below, O(1) space |
| 117 | [Populating Next Right Pointers in Each Node II](trees/lc0117_populating_next_right_pointers_in_each_node_ii.py) | Medium | Walk each level by next pointers and link the level below with a dummy head and tail |
| 129 | [Sum Root to Leaf Numbers](trees/lc0129_sum_root_to_leaf_numbers.py) | Medium | DFS carrying number * 10 + value; add it at every leaf |
| 144 | [Binary Tree Preorder Traversal](trees/lc0144_binary_tree_preorder_traversal.py) | Easy | Iterative with a stack: visit the node, push right then left |
| 145 | [Binary Tree Postorder Traversal](trees/lc0145_binary_tree_postorder_traversal.py) | Easy | Iterative root-right-left with a stack, reversed, gives left-right-root |
| 173 | [Binary Search Tree Iterator](trees/lc0173_binary_search_tree_iterator.py) | Medium | Stack of the leftmost path; next() pops and pushes the left path of the right child |
| 199 | [Binary Tree Right Side View](trees/lc0199_binary_tree_right_side_view.py) | Medium | BFS level by level and keep the last node of each level |
| 226 | [Invert Binary Tree](trees/lc0226_invert_binary_tree.py) | Easy | Swap the left and right child of every node, recursively |
| 230 | [Kth Smallest Element in a BST](trees/lc0230_kth_smallest_element_in_a_bst.py) | Medium | In-order traversal of a BST visits values in sorted order |
| 235 | [Lowest Common Ancestor of a Binary Search Tree](trees/lc0235_lowest_common_ancestor_of_a_binary_search_tree.py) | Medium | Walk down from the root |
| 236 | [Lowest Common Ancestor of a Binary Tree](trees/lc0236_lowest_common_ancestor_of_a_binary_tree.py) | Medium | Post-order: a node whose left and right searches both found something is the LCA |
| 257 | [Binary Tree Paths](trees/lc0257_binary_tree_paths.py) | Easy | DFS carrying the path so far as text; save it at every leaf |
| 337 | [House Robber III](trees/lc0337_house_robber_iii.py) | Medium | Post-order: each node returns (best if robbed, best if skipped); robbing a node means skipping both children |
| 404 | [Sum of Left Leaves](trees/lc0404_sum_of_left_leaves.py) | Easy | Walk with an is-left flag; add left children that are leaves |
| 429 | [N-ary Tree Level Order Traversal](trees/lc0429_n_ary_tree_level_order_traversal.py) | Medium | BFS level by level: record the values of the current level, then the next level is all their children |
| 437 | [Path Sum III](trees/lc0437_path_sum_iii.py) | Medium | Prefix sums on the root-to-node path, counted in a map (add going down, remove going up) |
| 449 | [Serialize and Deserialize BST](trees/lc0449_serialize_and_deserialize_bst.py) | Medium | Store only the preorder values (a BST is fixed by its preorder); rebuild with a stack: smaller goes left, otherwise pop to find the parent for the right child |
| 450 | [Delete Node in a BST](trees/lc0450_delete_node_in_a_bst.py) | Medium | One child: return it; two children: copy the right subtree's minimum, then delete that |
| 501 | [Find Mode in Binary Search Tree](trees/lc0501_find_mode_in_binary_search_tree.py) | Easy | In-order walk visits equal values together; track the current run length and the best run |
| 508 | [Most Frequent Subtree Sum](trees/lc0508_most_frequent_subtree_sum.py) | Medium | Post-order sums (iterative) counted in a Counter; return every sum with the top count |
| 513 | [Find Bottom Left Tree Value](trees/lc0513_find_bottom_left_tree_value.py) | Medium | BFS right-to-left; the last node visited is the answer |
| 515 | [Find Largest Value in Each Tree Row](trees/lc0515_find_largest_value_in_each_tree_row.py) | Medium | Level-order BFS; record the max of each level |
| 530 | [Minimum Absolute Difference in BST](trees/lc0530_minimum_absolute_difference_in_bst.py) | Easy | In-order walk gives sorted values; the answer is the smallest gap between neighbours |
| 538 | [Convert BST to Greater Tree](trees/lc0538_convert_bst_to_greater_tree.py) | Medium | Reverse in-order walk (right, node, left) with a running sum written into each node |
| 543 | [Diameter of Binary Tree](trees/lc0543_diameter_of_binary_tree.py) | Easy | DFS returns each height |
| 572 | [Subtree of Another Tree](trees/lc0572_subtree_of_another_tree.py) | Easy | At every node of root, check whether the tree starting there is the same as subRoot |
| 617 | [Merge Two Binary Trees](trees/lc0617_merge_two_binary_trees.py) | Easy | Recursively add overlapping nodes; where only one tree has a node, reuse it |
| 662 | [Maximum Width of Binary Tree](trees/lc0662_maximum_width_of_binary_tree.py) | Medium | BFS with heap positions (2p, 2p + 1); width = last - first + 1, re-based per level |
| 687 | [Longest Univalue Path](trees/lc0687_longest_univalue_path.py) | Medium | Post-order: each node returns the longest same-value arm going down; the best path joins the left and right arms |
| 700 | [Search in a Binary Search Tree](trees/lc0700_search_in_a_binary_search_tree.py) | Easy | Go left or right by comparing with the node value |
| 701 | [Insert into a Binary Search Tree](trees/lc0701_insert_into_a_binary_search_tree.py) | Medium | Walk down the BST comparing with each node and hang the new node on the first empty child |
| 1339 | [Maximum Product of Splitted Binary Tree](trees/lc1339_maximum_product_of_splitted_binary_tree.py) | Medium | Compute every subtree sum (iteratively, deep trees are fine); cutting above a subtree gives sum * (total - sum) |
| 1448 | [Count Good Nodes in Binary Tree](trees/lc1448_count_good_nodes_in_binary_tree.py) | Medium | DFS carrying the largest value seen on the path; a node is good when it is at least that big |
| 2196 | [Create Binary Tree From Descriptions](trees/lc2196_create_binary_tree_from_descriptions.py) | Medium | Create every node in a map and link the children; the root is the only parent that is never a child |
| 2236 | [Root Equals Sum of Children](trees/lc2236_root_equals_sum_of_children.py) | Easy | The tree has exactly three nodes, so compare root.val with the two children directly |

### Heap / Priority Queue (18)

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 215 | [Kth Largest Element in an Array](heap/lc0215_kth_largest_element_in_an_array.py) | Medium | Keep a min-heap of the k largest numbers; its top is the answer |
| 218 | [The Skyline Problem](heap/lc0218_the_skyline_problem.py) | Hard | Sweep over every x where a building starts or ends; keep a max-heap of (height, right edge), drop buildings that ended, record height changes |
| 264 | [Ugly Number II](heap/lc0264_ugly_number_ii.py) | Medium | Three pointers: the next ugly number is the smallest of ugly[i]*2, ugly[j]*3, ugly[k]*5 |
| 313 | [Super Ugly Number](heap/lc0313_super_ugly_number.py) | Medium | Min-heap of (next multiple, prime, index into the ugly list); pop every copy of the smallest value and advance it |
| 355 | [Design Twitter](heap/lc0355_design_twitter.py) | Medium | Store (time, tweet) per user; the feed is the 10 newest among the last 10 tweets of the user and everyone they follow |
| 373 | [Find K Pairs with Smallest Sums](heap/lc0373_find_k_pairs_with_smallest_sums.py) | Medium | Min-heap seeded with (nums1[i], nums2[0]); each pop pushes the same i with the next j |
| 378 | [Kth Smallest Element in a Sorted Matrix](heap/lc0378_kth_smallest_element_in_a_sorted_matrix.py) | Medium | Binary search on the value, counting entries <= mid from the bottom-left corner |
| 407 | [Trapping Rain Water II](heap/lc0407_trapping_rain_water_ii.py) | Hard | Start from the border in a min-heap; always expand the lowest wall, filling lower inner cells up to it (water can only leave over the lowest edge) |
| 451 | [Sort Characters By Frequency](heap/lc0451_sort_characters_by_frequency.py) | Medium | Count characters, write them most frequent first |
| 480 | [Sliding Window Median](heap/lc0480_sliding_window_median.py) | Hard | Two heaps (max-heap low half, min-heap high half) with lazy deletion: removed values are only popped when they reach a top |
| 621 | [Task Scheduler](heap/lc0621_task_scheduler.py) | Medium | Formula: the most frequent task sets (maxCount - 1) frames of length n + 1, plus the tasks tied for the max |
| 692 | [Top K Frequent Words](heap/lc0692_top_k_frequent_words.py) | Medium | Count words, then take the k smallest by (-count, word) so ties sort alphabetically |
| 703 | [Kth Largest Element in a Stream](heap/lc0703_kth_largest_element_in_a_stream.py) | Easy | A min-heap of size k: the smallest of the k largest is the k-th largest |
| 767 | [Reorganize String](heap/lc0767_reorganize_string.py) | Medium | Always place the most frequent remaining letter that differs from the last one placed (max-heap) |
| 973 | [K Closest Points to Origin](heap/lc0973_k_closest_points_to_origin.py) | Medium | heapq.nsmallest by squared distance (no square roots needed) |
| 1046 | [Last Stone Weight](heap/lc1046_last_stone_weight.py) | Easy | Max-heap (negated values): smash the two heaviest and push back the difference |
| 1354 | [Construct Target Array With Multiple Sums](heap/lc1354_construct_target_array_with_multiple_sums.py) | Hard | Work backwards with a max-heap: the largest value was built last, so undo it with largest % (sum of the rest) |
| 1642 | [Furthest Building You Can Reach](heap/lc1642_furthest_building_you_can_reach.py) | Medium | Min-heap of climbs given ladders; when ladders run out, pay the smallest climb with bricks |

### Backtracking (19)

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 17 | [Letter Combinations of a Phone Number](backtracking/lc0017_letter_combinations_of_a_phone_number.py) | Medium | Build combinations digit by digit (iterative product over the phone letters) |
| 39 | [Combination Sum](backtracking/lc0039_combination_sum.py) | Medium | Backtrack over sorted candidates; reuse is allowed, so recurse from the same index |
| 40 | [Combination Sum II](backtracking/lc0040_combination_sum_ii.py) | Medium | Sort; each number used once, and skip equal numbers at the same depth to avoid duplicate sets |
| 46 | [Permutations](backtracking/lc0046_permutations.py) | Medium | Swap each remaining number into the current position and recurse |
| 47 | [Permutations II](backtracking/lc0047_permutations_ii.py) | Medium | Count each value and place values from the counter, so duplicates never produce the same permutation twice |
| 77 | [Combinations](backtracking/lc0077_combinations.py) | Medium | Pick numbers in increasing order; stop early when not enough numbers are left |
| 78 | [Subsets](backtracking/lc0078_subsets.py) | Medium | Start with the empty set; each number doubles the list by adding itself to every subset so far |
| 79 | [Word Search](backtracking/lc0079_word_search.py) | Medium | DFS from every cell, marking cells as used on the current path and restoring them on the way back |
| 90 | [Subsets II](backtracking/lc0090_subsets_ii.py) | Medium | Sort; when a number repeats, only extend the subsets made in the previous step |
| 93 | [Restore IP Addresses](backtracking/lc0093_restore_ip_addresses.py) | Medium | Pick 1 to 3 digits for each of 4 parts; a part is 0-255 with no leading zero; prune by length |
| 131 | [Palindrome Partitioning](backtracking/lc0131_palindrome_partitioning.py) | Medium | Cut off every palindromic prefix and partition the rest recursively |
| 216 | [Combination Sum III](backtracking/lc0216_combination_sum_iii.py) | Medium | Choose k distinct digits 1-9 in increasing order that add up to n |
| 282 | [Expression Add Operators](backtracking/lc0282_expression_add_operators.py) | Hard | Backtrack over every split of the digits; for '*' undo the last operand (value - last + last * cur); skip numbers with a leading zero |
| 306 | [Additive Number](backtracking/lc0306_additive_number.py) | Medium | Try every first and second number (no leading zeros), then the rest of the string is forced: keep checking the next sum |
| 401 | [Binary Watch](backtracking/lc0401_binary_watch.py) | Easy | Try all 12 x 60 times and keep the ones whose hour and minute bits add up to turnedOn |
| 473 | [Matchsticks to Square](backtracking/lc0473_matchsticks_to_square.py) | Medium | Longest sticks first, place each on one of four sides; skip sides with the same current length to cut repeats |
| 491 | [Non-decreasing Subsequences](backtracking/lc0491_non_decreasing_subsequences.py) | Medium | Backtrack over start indexes; a set per level skips a value already tried at that position |
| 526 | [Beautiful Arrangement](backtracking/lc0526_beautiful_arrangement.py) | Medium | Fill positions 1..n in order with a bitmask of used numbers, memoised on the mask |
| 1415 | [The k-th Lexicographical String of All Happy Strings of Length n](backtracking/lc1415_the_k_th_lexicographical_string_of_all_happy_strings_of_length_n.py) | Medium | Each position after the first has 2 choices, so pick each letter by dividing k by the size of the remaining block |

### Graphs (46)

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 130 | [Surrounded Regions](graphs/lc0130_surrounded_regions.py) | Medium | Mark every 'O' connected to the border as safe; flip the rest to 'X' |
| 133 | [Clone Graph](graphs/lc0133_clone_graph.py) | Medium | DFS with a map from each original node to its copy, so cycles are copied once |
| 200 | [Number of Islands](graphs/lc0200_number_of_islands.py) | Medium | For each unvisited land cell, flood-fill its island and count one |
| 207 | [Course Schedule](graphs/lc0207_course_schedule.py) | Medium | Kahn's topological sort. If every course can be taken once its prerequisites are done, there is no cycle |
| 210 | [Course Schedule II](graphs/lc0210_course_schedule_ii.py) | Medium | Kahn's topological sort, recording the order courses are taken |
| 301 | [Remove Invalid Parentheses](graphs/lc0301_remove_invalid_parentheses.py) | Hard | BFS by number of removals: the first level that has valid strings is the answer |
| 310 | [Minimum Height Trees](graphs/lc0310_minimum_height_trees.py) | Medium | Peel leaves layer by layer (topological trimming); the last one or two nodes are the centers |
| 332 | [Reconstruct Itinerary](graphs/lc0332_reconstruct_itinerary.py) | Hard | Hierholzer's Eulerian path: always take the smallest next airport, add an airport to the route when it has no tickets left, reverse at the end |
| 399 | [Evaluate Division](graphs/lc0399_evaluate_division.py) | Medium | Weighted graph a -> b (v), b -> a (1/v); multiply weights along a BFS path |
| 417 | [Pacific Atlantic Water Flow](graphs/lc0417_pacific_atlantic_water_flow.py) | Medium | Flood uphill from each ocean's edge; cells reached from both oceans are the answer |
| 419 | [Battleships in a Board](graphs/lc0419_battleships_in_a_board.py) | Medium | Count only the top-left cell of each ship: an X with no X above it and no X to its left |
| 433 | [Minimum Genetic Mutation](graphs/lc0433_minimum_genetic_mutation.py) | Medium | BFS over genes: change one letter to A/C/G/T at a time, only through genes in the bank |
| 463 | [Island Perimeter](graphs/lc0463_island_perimeter.py) | Easy | 4 per land cell minus 2 per pair of touching land cells |
| 529 | [Minesweeper](graphs/lc0529_minesweeper.py) | Medium | Clicking a mine ends the game; otherwise BFS: a cell with mines around shows the count, an empty one opens its neighbours |
| 542 | [01 Matrix](graphs/lc0542_01_matrix.py) | Medium | Multi-source BFS from every 0 at once; the first time a cell is reached is its distance |
| 547 | [Number of Provinces](graphs/lc0547_number_of_provinces.py) | Medium | Union-find over the adjacency matrix; count the distinct roots |
| 684 | [Redundant Connection](graphs/lc0684_redundant_connection.py) | Medium | Union-find: the first edge whose two ends already share a root closes the cycle |
| 695 | [Max Area of Island](graphs/lc0695_max_area_of_island.py) | Medium | DFS from every unvisited land cell, counting cells and sinking them so they are not counted twice |
| 733 | [Flood Fill](graphs/lc0733_flood_fill.py) | Easy | DFS from the start pixel, recolouring every connected pixel of the old colour |
| 743 | [Network Delay Time](graphs/lc0743_network_delay_time.py) | Medium | Dijkstra from k; the answer is the longest shortest path, or -1 if a node is unreachable |
| 785 | [Is Graph Bipartite?](graphs/lc0785_is_graph_bipartite.py) | Medium | Two-colour every component with BFS; an edge between equal colours means not bipartite |
| 797 | [All Paths From Source to Target](graphs/lc0797_all_paths_from_source_to_target.py) | Medium | DFS over the DAG with a path list, recording the path whenever it reaches the last node |
| 815 | [Bus Routes](graphs/lc0815_bus_routes.py) | Hard | BFS where one step rides a whole bus route; mark routes and stops as used so each is expanded once |
| 841 | [Keys and Rooms](graphs/lc0841_keys_and_rooms.py) | Medium | DFS from room 0 collecting keys; check every room was visited |
| 913 | [Cat and Mouse](graphs/lc0913_cat_and_mouse.py) | Hard | Retrograde BFS over (mouse, cat, turn) states from the known wins; a state loses only when every move from it loses |
| 952 | [Largest Component Size by Common Factor](graphs/lc0952_largest_component_size_by_common_factor.py) | Hard | Union each number with its prime factors (as separate keys); the biggest union-find group is the answer |
| 1061 | [Lexicographically Smallest Equivalent String](graphs/lc1061_lexicographically_smallest_equivalent_string.py) | Medium | Union-find over 26 letters with the smaller letter always the root, so find(c) is the smallest equivalent letter |
| 994 | [Rotting Oranges](graphs/lc0994_rotting_oranges.py) | Medium | Multi-source BFS starting from every rotten orange at once |
| 1091 | [Shortest Path in Binary Matrix](graphs/lc1091_shortest_path_in_binary_matrix.py) | Medium | BFS over 0-cells in 8 directions; the first arrival at the corner is the shortest path |
| 1129 | [Shortest Path with Alternating Colors](graphs/lc1129_shortest_path_with_alternating_colors.py) | Medium | BFS over (node, colour of the next edge); the first time a node is reached is its distance |
| 1202 | [Smallest String With Swaps](graphs/lc1202_smallest_string_with_swaps.py) | Medium | Union-find over the swap pairs; inside each component, sort the indices and letters and put the smallest letters at the smallest indices |
| 1311 | [Get Watched Videos by Your Friends](graphs/lc1311_get_watched_videos_by_your_friends.py) | Medium | BFS exactly `level` steps from id, count the videos of that frontier, sort by (count, name) |
| 1334 | [Find the City With the Smallest Number of Neighbors at a Threshold Distance](graphs/lc1334_find_the_city_with_the_smallest_number_of_neighbors_at_a_threshold_distance.py) | Medium | Floyd-Warshall for all-pairs distances, then pick the city with the fewest reachable cities (ties go to the larger index) |
| 1489 | [Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree](graphs/lc1489_find_critical_and_pseudo_critical_edges_in_minimum_spanning_tree.py) | Hard | Kruskal's MST weight as a baseline; an edge is critical if skipping it raises the weight, pseudo-critical if forcing it keeps the weight |
| 1557 | [Minimum Number of Vertices to Reach All Nodes](graphs/lc1557_minimum_number_of_vertices_to_reach_all_nodes.py) | Medium | In a DAG the answer is exactly the nodes with no incoming edge |
| 1584 | [Min Cost to Connect All Points](graphs/lc1584_min_cost_to_connect_all_points.py) | Medium | Prim's algorithm on the complete graph with Manhattan distances (O(n^2), no heap needed) |
| 1765 | [Map of Highest Peak](graphs/lc1765_map_of_highest_peak.py) | Medium | Multi-source BFS from all water cells; each land cell's height is its distance to the nearest water |
| 1971 | [Find if Path Exists in Graph](graphs/lc1971_find_if_path_exists_in_graph.py) | Easy | Union-find over the edges, then check whether source and destination share a root |
| 2065 | [Maximum Path Quality of a Graph](graphs/lc2065_maximum_path_quality_of_a_graph.py) | Hard | Time limits keep paths short, so DFS every walk from 0 within maxTime, counting each node's value once |
| 2076 | [Process Restricted Friend Requests](graphs/lc2076_process_restricted_friend_requests.py) | Hard | Union-find; accept a request only if merging the two groups would not join any restricted pair |
| 2203 | [Minimum Weighted Subgraph With the Required Paths](graphs/lc2203_minimum_weighted_subgraph_with_the_required_paths.py) | Hard | Dijkstra from src1, from src2, and from dest on the reversed graph; the paths meet at some node m, so minimise the three distances to m |
| 2492 | [Minimum Score of a Path Between Two Cities](graphs/lc2492_minimum_score_of_a_path_between_two_cities.py) | Medium | A path may repeat roads, so the answer is the lightest road in city 1's connected component |
| 2508 | [Add Edges to Make Degrees of All Nodes Even](graphs/lc2508_add_edges_to_make_degrees_of_all_nodes_even.py) | Hard | Only 0, 2 or 4 odd-degree nodes can be fixed with two edges; check the possible pairings against existing edges |
| 2642 | [Design Graph With Shortest Path Calculator](graphs/lc2642_design_graph_with_shortest_path_calculator.py) | Hard | Keep an adjacency list; each query runs Dijkstra and stops as soon as the target is popped |
| 2685 | [Count the Number of Complete Components](graphs/lc2685_count_the_number_of_complete_components.py) | Medium | Union-find, then a component with k nodes is complete when it has k*(k-1)/2 edges |
| 2858 | [Minimum Edge Reversals So Every Node Is Reachable](graphs/lc2858_minimum_edge_reversals_so_every_node_is_reachable.py) | Hard | Rerooting: count reversals for root 0 with one BFS; moving the root across an edge changes the answer by +1 or -1 |

### Trie (5)

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 208 | [Implement Trie (Prefix Tree)](trie/lc0208_implement_trie_prefix_tree.py) | Medium | Nested dicts, one level per letter; a special key marks the end of a word |
| 211 | [Design Add and Search Words Data Structure](trie/lc0211_design_add_and_search_words_data_structure.py) | Medium | A trie; '.' branches into every child during search |
| 720 | [Longest Word in Dictionary](trie/lc0720_longest_word_in_dictionary.py) | Medium | Go through words in sorted order; keep the longest word whose every prefix is also a word |
| 1032 | [Stream of Characters](trie/lc1032_stream_of_characters.py) | Hard | Trie of the reversed words; after each new letter, walk the trie backwards over the most recent letters |
| 1268 | [Search Suggestions System](trie/lc1268_search_suggestions_system.py) | Medium | Insert sorted words into a trie; each node keeps the first 3 words passing through it |

### Dynamic Programming (51)

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 5 | [Longest Palindromic Substring](dp/lc0005_longest_palindromic_substring.py) | Medium | Expand around every centre (one letter and between two letters) and keep the longest |
| 45 | [Jump Game II](dp/lc0045_jump_game_ii.py) | Medium | BFS by layers: each jump covers a range; count how many ranges until the end is reached |
| 53 | [Maximum Subarray](dp/lc0053_maximum_subarray.py) | Medium | Kadane: the best sum ending here either extends the previous one or starts fresh |
| 55 | [Jump Game](dp/lc0055_jump_game.py) | Medium | Track the furthest index reachable so far; fail if we ever stand beyond it |
| 62 | [Unique Paths](dp/lc0062_unique_paths.py) | Medium | DP row by row. Paths to a cell = paths from above + paths from the left |
| 63 | [Unique Paths II](dp/lc0063_unique_paths_ii.py) | Medium | One row of DP: paths into a cell = paths from above + from the left, zero on obstacles |
| 64 | [Minimum Path Sum](dp/lc0064_minimum_path_sum.py) | Medium | Each cell's best cost is its value plus the cheaper of the cells above and to the left |
| 70 | [Climbing Stairs](dp/lc0070_climbing_stairs.py) | Easy | Ways to reach step n = ways(n - 1) + ways(n - 2): Fibonacci with two variables |
| 72 | [Edit Distance](dp/lc0072_edit_distance.py) | Medium | dp[i][j] = edits to turn word1[:i] into word2[:j]: keep on a match, else 1 + min(insert, delete, replace) |
| 91 | [Decode Ways](dp/lc0091_decode_ways.py) | Medium | Ways to decode s[:i] = ways(i - 1) if the last digit is 1-9, plus ways(i - 2) if the last two form 10-26 |
| 96 | [Unique Binary Search Trees](dp/lc0096_unique_binary_search_trees.py) | Medium | Catalan numbers: pick each value as root, multiply the counts of left and right subtrees |
| 97 | [Interleaving String](dp/lc0097_interleaving_string.py) | Medium | dp[i][j]: first i of s1 and first j of s2 make the first i+j of s3; one rolling row |
| 120 | [Triangle](dp/lc0120_triangle.py) | Medium | Bottom-up: each cell becomes itself plus the smaller of the two cells below it |
| 123 | [Best Time to Buy and Sell Stock III](dp/lc0123_best_time_to_buy_and_sell_stock_iii.py) | Hard | Four running states: best after first buy, first sell, second buy, second sell; update them for every price |
| 132 | [Palindrome Partitioning II](dp/lc0132_palindrome_partitioning_ii.py) | Hard | Expand every palindrome around each center; a palindrome s[l..r] gives cuts[r+1] = cuts[l] + 1 |
| 139 | [Word Break](dp/lc0139_word_break.py) | Medium | ok[i] is true when some word ends at i and ok[i - len(word)] is true |
| 152 | [Maximum Product Subarray](dp/lc0152_maximum_product_subarray.py) | Medium | Track both the largest and smallest product ending here, since a negative number swaps them |
| 174 | [Dungeon Game](dp/lc0174_dungeon_game.py) | Hard | DP from the princess backwards: health needed at a cell = max(1, min(need right, need down) - cell value) |
| 198 | [House Robber](dp/lc0198_house_robber.py) | Medium | DP. At each house, either skip it or rob it plus the best from two houses back |
| 213 | [House Robber II](dp/lc0213_house_robber_ii.py) | Medium | Houses form a circle, so the first and last cannot both be robbed: solve House Robber without the |
| 221 | [Maximal Square](dp/lc0221_maximal_square.py) | Medium | dp = 1 + min(top, left, top-left) for each '1'; one row of dp |
| 241 | [Different Ways to Add Parentheses](dp/lc0241_different_ways_to_add_parentheses.py) | Medium | Split at every operator, combine all left and right results (memoised) |
| 279 | [Perfect Squares](dp/lc0279_perfect_squares.py) | Medium | dp[n] = 1 + min(dp[n - k^2]) over all squares k^2 <= n |
| 309 | [Best Time to Buy and Sell Stock with Cooldown](dp/lc0309_best_time_to_buy_and_sell_stock_with_cooldown.py) | Medium | Three states per day: holding, just sold, resting |
| 322 | [Coin Change](dp/lc0322_coin_change.py) | Medium | Bottom-up DP. dp[a] is the fewest coins for amount a, trying each coin as the last one |
| 343 | [Integer Break](dp/lc0343_integer_break.py) | Medium | dp[i] = max over first piece j of j * max(i - j, dp[i - j]) |
| 357 | [Count Numbers with Unique Digits](dp/lc0357_count_numbers_with_unique_digits.py) | Medium | Count by length: 9 choices for the first digit, then 9, 8, 7 ... for the next ones; add them up |
| 368 | [Largest Divisible Subset](dp/lc0368_largest_divisible_subset.py) | Medium | Sort, then LIS-style DP where j can come before i if nums[i] % nums[j] == 0; walk back the parent links |
| 375 | [Guess Number Higher or Lower II](dp/lc0375_guess_number_higher_or_lower_ii.py) | Medium | Interval DP: cost[lo][hi] = min over guesses x of x + max(cost of the left part, cost of the right part) |
| 376 | [Wiggle Subsequence](dp/lc0376_wiggle_subsequence.py) | Medium | up/down lengths: a rise extends down + 1, a fall extends up + 1 |
| 377 | [Combination Sum IV](dp/lc0377_combination_sum_iv.py) | Medium | Ordered sequences: dp[t] = sum of dp[t - x] over every number x |
| 403 | [Frog Jump](dp/lc0403_frog_jump.py) | Hard | For every stone keep the set of jump sizes that can land there; spread k-1, k, k+1 forward |
| 413 | [Arithmetic Slices](dp/lc0413_arithmetic_slices.py) | Medium | Each extension of a run adds run new slices |
| 416 | [Partition Equal Subset Sum](dp/lc0416_partition_equal_subset_sum.py) | Medium | 0/1 knapsack as a bitset: bit k is set when some subset sums to k; check half the total |
| 446 | [Arithmetic Slices II - Subsequence](dp/lc0446_arithmetic_slices_ii_subsequence.py) | Hard | dp[i][d] = number of sequences (length >= 2) ending at i with difference d; every pair (j, i) extends dp[j][d] into real slices |
| 464 | [Can I Win](dp/lc0464_can_i_win.py) | Medium | Memoised game search over the bitmask of used numbers: a position wins if some move wins at once or leaves the opponent losing |
| 467 | [Unique Substrings in Wraparound String](dp/lc0467_unique_substrings_in_wraparound_string.py) | Medium | For each ending letter keep the longest run of consecutive letters ending there; the answer is the sum |
| 472 | [Concatenated Words](dp/lc0472_concatenated_words.py) | Hard | Word-break DP for each word against the word set, not allowing the word to match itself whole |
| 474 | [Ones and Zeroes](dp/lc0474_ones_and_zeroes.py) | Medium | 0/1 knapsack with two capacities (zeros, ones); loop capacities downward so each string is used once |
| 486 | [Predict the Winner](dp/lc0486_predict_the_winner.py) | Medium | Interval DP on the score difference: best(i, j) = max(nums[i] - best(i+1, j), nums[j] - best(i, j-1)) |
| 494 | [Target Sum](dp/lc0494_target_sum.py) | Medium | Count sign choices with a map from running sum to number of ways |
| 509 | [Fibonacci Number](dp/lc0509_fibonacci_number.py) | Easy | Roll two variables forward n times |
| 514 | [Freedom Trail](dp/lc0514_freedom_trail.py) | Hard | DP over key letters: for each ring position holding the letter, cheapest rotation from any position used for the previous letter |
| 516 | [Longest Palindromic Subsequence](dp/lc0516_longest_palindromic_subsequence.py) | Medium | Interval DP: equal ends add 2 to the inside, else drop one end; one row of memory going from the right |
| 518 | [Coin Change II](dp/lc0518_coin_change_ii.py) | Medium | Unbounded knapsack counting: loop over coins outside so each combination is counted once |
| 647 | [Palindromic Substrings](dp/lc0647_palindromic_substrings.py) | Medium | Expand around every centre and count each palindrome found on the way out |
| 746 | [Min Cost Climbing Stairs](dp/lc0746_min_cost_climbing_stairs.py) | Easy | Cost to stand past step i = cost[i] + min of the two steps before |
| 877 | [Stone Game](dp/lc0877_stone_game.py) | Medium | Interval DP on the score difference: best(i, j) = max(piles[i] - best(i+1, j), piles[j] - best(i, j-1)) |
| 1143 | [Longest Common Subsequence](dp/lc1143_longest_common_subsequence.py) | Medium | 2-D DP. Matching characters extend the diagonal |
| 1191 | [K-Concatenation Maximum Sum](dp/lc1191_k_concatenation_maximum_sum.py) | Medium | Kadane on two copies; if the whole array sums positive, the k-2 middle copies add their full sum |
| 1866 | [Number of Ways to Rearrange Sticks With K Sticks Visible](dp/lc1866_number_of_ways_to_rearrange_sticks_with_k_sticks_visible.py) | Hard | Place the shortest stick last: at the front it is visible (dp[n-1][k-1]), anywhere else hidden (n-1 ways x dp[n-1][k]); Stirling numbers |

### Greedy (13)

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 122 | [Best Time to Buy and Sell Stock II](greedy/lc0122_best_time_to_buy_and_sell_stock_ii.py) | Medium | Take every upward step: the sum of all positive day-to-day differences |
| 134 | [Gas Station](greedy/lc0134_gas_station.py) | Medium | If total gas >= total cost a start exists; restart after any point where the tank goes negative |
| 179 | [Largest Number](greedy/lc0179_largest_number.py) | Medium | Sort as strings with a before b when a + b > b + a, then join |
| 330 | [Patching Array](greedy/lc0330_patching_array.py) | Hard | Track the range [1, reach] we can already make; use the next number if it is <= reach+1, else patch reach+1 |
| 406 | [Queue Reconstruction by Height](greedy/lc0406_queue_reconstruction_by_height.py) | Medium | Tallest first (k ascending), insert each person at index k |
| 409 | [Longest Palindrome](greedy/lc0409_longest_palindrome.py) | Easy | Use every pair of each letter, plus one middle letter if any count is odd |
| 452 | [Minimum Number of Arrows to Burst Balloons](greedy/lc0452_minimum_number_of_arrows_to_burst_balloons.py) | Medium | Sort by end, shoot at the end; a balloon starting after the shot needs a new arrow |
| 455 | [Assign Cookies](greedy/lc0455_assign_cookies.py) | Easy | Sort both; give each cookie (smallest first) to the least greedy child it can satisfy |
| 502 | [IPO](greedy/lc0502_ipo.py) | Hard | Sort projects by capital; each round push every project you can now afford into a max-heap of profits and take the best one |
| 678 | [Valid Parenthesis String](greedy/lc0678_valid_parenthesis_string.py) | Medium | Track the lowest and highest possible number of open brackets; '*' widens the range |
| 763 | [Partition Labels](greedy/lc0763_partition_labels.py) | Medium | Know each letter's last index; close a part when the scan reaches the furthest last index seen |
| 846 | [Hand of Straights](greedy/lc0846_hand_of_straights.py) | Medium | Always start a group at the smallest card left and take the next groupSize consecutive cards |
| 860 | [Lemonade Change](greedy/lc0860_lemonade_change.py) | Easy | Keep counts of 5s and 10s; give change with a 10 first when possible |

### Math & Bit Manipulation (74)

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 7 | [Reverse Integer](math_bits/lc0007_reverse_integer.py) | Medium | Reverse the digits of |x|, restore the sign, and return 0 if it leaves the 32-bit range |
| 9 | [Palindrome Number](math_bits/lc0009_palindrome_number.py) | Easy | Reverse only the second half of the digits and compare with the first half (no strings) |
| 12 | [Integer to Roman](math_bits/lc0012_integer_to_roman.py) | Medium | Greedy over a table that includes the subtractive pairs (CM, XC, IV...) |
| 13 | [Roman to Integer](math_bits/lc0013_roman_to_integer.py) | Easy | Add each symbol, but subtract it when a bigger symbol follows (like IV or XC) |
| 29 | [Divide Two Integers](math_bits/lc0029_divide_two_integers.py) | Medium | Subtract divisor << bit from the dividend for bits 31 down to 0; clamp the overflow case |
| 43 | [Multiply Strings](math_bits/lc0043_multiply_strings.py) | Medium | Grade-school multiplication: digit i times digit j goes to positions i+j and i+j+1 |
| 50 | [Pow(x, n)](math_bits/lc0050_pow_x_n.py) | Medium | Fast exponentiation by squaring; a negative n means 1 / x^-n |
| 60 | [Permutation Sequence](math_bits/lc0060_permutation_sequence.py) | Hard | Factorial number system: (k-1) // (n-1)! picks the first digit from the remaining ones, then repeat on the rest |
| 66 | [Plus One](math_bits/lc0066_plus_one.py) | Easy | Add one from the right; 9 becomes 0 and carries, otherwise stop |
| 67 | [Add Binary](math_bits/lc0067_add_binary.py) | Easy | Add from the right with a carry, one bit from each string |
| 89 | [Gray Code](math_bits/lc0089_gray_code.py) | Medium | The i-th Gray code is i ^ (i >> 1) |
| 137 | [Single Number II](math_bits/lc0137_single_number_ii.py) | Medium | Count each of the 32 bits; count % 3 is the single number's bit (fix the sign at the end) |
| 166 | [Fraction to Recurring Decimal](math_bits/lc0166_fraction_to_recurring_decimal.py) | Medium | Long division; remember where each remainder first appeared, and when one repeats wrap the digits since then in brackets |
| 168 | [Excel Sheet Column Title](math_bits/lc0168_excel_sheet_column_title.py) | Easy | Base 26 with digits 1..26: subtract 1 before each divmod |
| 171 | [Excel Sheet Column Number](math_bits/lc0171_excel_sheet_column_number.py) | Easy | Read the title as base 26 with A = 1 |
| 172 | [Factorial Trailing Zeroes](math_bits/lc0172_factorial_trailing_zeroes.py) | Medium | Count factors of 5: n // 5 + n // 25 + n // 125 + ... |
| 190 | [Reverse Bits](math_bits/lc0190_reverse_bits.py) | Easy | 32 times: shift the answer left and copy n's lowest bit into it |
| 191 | [Number of 1 Bits](math_bits/lc0191_number_of_1_bits.py) | Easy | n & (n - 1) clears the lowest set bit; count how many times until zero |
| 201 | [Bitwise AND of Numbers Range](math_bits/lc0201_bitwise_and_of_numbers_range.py) | Medium | Only the common binary prefix of left and right survives; shift until equal, shift back |
| 202 | [Happy Number](math_bits/lc0202_happy_number.py) | Easy | Repeat 'sum of squared digits'; Floyd's cycle check stops at 1 or at a loop |
| 204 | [Count Primes](math_bits/lc0204_count_primes.py) | Medium | Sieve of Eratosthenes, crossing out from p * p |
| 223 | [Rectangle Area](math_bits/lc0223_rectangle_area.py) | Medium | Both areas minus the overlap (clamped at 0 in each direction) |
| 231 | [Power of Two](math_bits/lc0231_power_of_two.py) | Easy | n > 0 and n & (n - 1) == 0: exactly one 1 bit |
| 233 | [Number of Digit One](math_bits/lc0233_number_of_digit_one.py) | Hard | Count the 1s at each place value from the digits above, at and below that place |
| 258 | [Add Digits](math_bits/lc0258_add_digits.py) | Easy | Digital root: 1 + (n - 1) % 9, or 0 for 0 |
| 260 | [Single Number III](math_bits/lc0260_single_number_iii.py) | Medium | XOR of all gives a ^ b; its lowest set bit splits the numbers into two groups with one answer each |
| 263 | [Ugly Number](math_bits/lc0263_ugly_number.py) | Easy | Divide out 2, 3 and 5; an ugly number ends at 1 |
| 268 | [Missing Number](math_bits/lc0268_missing_number.py) | Easy | The sum 0..n minus the sum of the array is the missing number |
| 292 | [Nim Game](math_bits/lc0292_nim_game.py) | Easy | You lose exactly when n is a multiple of 4: whatever you take, the friend tops the round up to 4 |
| 318 | [Maximum Product of Word Lengths](math_bits/lc0318_maximum_product_of_word_lengths.py) | Medium | 26-bit letter masks; no shared letter when masks AND to 0 |
| 319 | [Bulb Switcher](math_bits/lc0319_bulb_switcher.py) | Medium | Bulb i is toggled once per divisor; only perfect squares have an odd number of divisors, so count squares <= n |
| 326 | [Power of Three](math_bits/lc0326_power_of_three.py) | Easy | n > 0 and 3^19 % n == 0 (3 is prime) |
| 338 | [Counting Bits](math_bits/lc0338_counting_bits.py) | Easy | bits[i] = bits[i >> 1] + (i & 1): drop the last bit, then add it back |
| 342 | [Power of Four](math_bits/lc0342_power_of_four.py) | Easy | A power of two (one set bit) whose bit sits at an even position (mask 0x55555555) |
| 365 | [Water and Jug Problem](math_bits/lc0365_water_and_jug_problem.py) | Medium | Bezout's identity: reachable amounts are the multiples of gcd(x, y) up to x + y |
| 371 | [Sum of Two Integers](math_bits/lc0371_sum_of_two_integers.py) | Medium | XOR adds without carry, AND << 1 is the carry; mask to 32 bits in Python |
| 372 | [Super Pow](math_bits/lc0372_super_pow.py) | Medium | Read b digit by digit: a^(10x + d) = (a^x)^10 * a^d, all mod 1337 |
| 384 | [Shuffle an Array](math_bits/lc0384_shuffle_an_array.py) | Medium | Fisher-Yates: from the end, swap each position with a random position at or before it |
| 386 | [Lexicographical Numbers](math_bits/lc0386_lexicographical_numbers.py) | Medium | Iterative pre-order walk of the digit tree: go to x*10 if possible, else climb up past 9s and step to the next number |
| 389 | [Find the Difference](math_bits/lc0389_find_the_difference.py) | Easy | XOR every character of both strings; the extra one remains |
| 390 | [Elimination Game](math_bits/lc0390_elimination_game.py) | Medium | Track only the head of the list: it moves on every left pass, and on a right pass when the count is odd; the step doubles each round |
| 393 | [UTF-8 Validation](math_bits/lc0393_utf_8_validation.py) | Medium | Read the lead byte's high bits to know how many 10xxxxxx continuation bytes must follow |
| 396 | [Rotate Function](math_bits/lc0396_rotate_function.py) | Medium | F(k) = F(k-1) + sum(nums) - n * nums[n-k], so every rotation is O(1) from the previous one |
| 397 | [Integer Replacement](math_bits/lc0397_integer_replacement.py) | Medium | Halve even numbers; for odd ones go to the neighbour divisible by 4 (except 3, which goes down) |
| 400 | [Nth Digit](math_bits/lc0400_nth_digit.py) | Medium | Skip whole blocks (9 one-digit numbers, 90 two-digit, ...) until n falls inside one, then index into that number |
| 405 | [Convert a Number to Hexadecimal](math_bits/lc0405_convert_a_number_to_hexadecimal.py) | Easy | Mask to 32 bits (two's complement) and read 4 bits at a time |
| 412 | [Fizz Buzz](math_bits/lc0412_fizz_buzz.py) | Easy | Build 'Fizz' + 'Buzz' from divisibility, else the number |
| 415 | [Add Strings](math_bits/lc0415_add_strings.py) | Easy | Add digit by digit from the right with a carry |
| 421 | [Maximum XOR of Two Numbers in an Array](math_bits/lc0421_maximum_xor_of_two_numbers_in_an_array.py) | Medium | Build the answer bit by bit from the top: keep the bit if two prefixes XOR to the candidate (checked with a set) |
| 440 | [K-th Smallest in Lexicographical Order](math_bits/lc0440_k_th_smallest_in_lexicographical_order.py) | Hard | Walk the digit tree: count how many numbers <= n start with the current prefix; skip the whole subtree or step into it |
| 453 | [Minimum Moves to Equal Array Elements](math_bits/lc0453_minimum_moves_to_equal_array_elements.py) | Medium | Adding 1 to n-1 items equals taking 1 from one item, so bring everything down to the minimum |
| 458 | [Poor Pigs](math_bits/lc0458_poor_pigs.py) | Hard | Each pig can end in (tests + 1) states, so p pigs tell apart (tests + 1)^p buckets; find the smallest p |
| 461 | [Hamming Distance](math_bits/lc0461_hamming_distance.py) | Easy | Count the set bits of x XOR y |
| 462 | [Minimum Moves to Equal Array Elements II](math_bits/lc0462_minimum_moves_to_equal_array_elements_ii.py) | Medium | The median minimises the sum of absolute differences |
| 476 | [Number Complement](math_bits/lc0476_number_complement.py) | Easy | XOR with a mask of ones as long as the number's bit length |
| 477 | [Total Hamming Distance](math_bits/lc0477_total_hamming_distance.py) | Medium | Per bit position, ones * zeros pairs differ there; add that up over 32 bits |
| 492 | [Construct the Rectangle](math_bits/lc0492_construct_the_rectangle.py) | Easy | Start the width at isqrt(area) and step down to the first divisor |
| 504 | [Base 7](math_bits/lc0504_base_7.py) | Easy | Repeated divmod by 7 on the absolute value, then add the sign |
| 507 | [Perfect Number](math_bits/lc0507_perfect_number.py) | Easy | Add divisor pairs (d, num // d) up to sqrt(num), starting from 1 |
| 537 | [Complex Number Multiplication](math_bits/lc0537_complex_number_multiplication.py) | Medium | Parse a+bi and c+di, then (ac - bd) + (ad + bc)i |
| 728 | [Self Dividing Numbers](math_bits/lc0728_self_dividing_numbers.py) | Easy | Check every number: no zero digit and divisible by each of its digits |
| 812 | [Largest Triangle Area](math_bits/lc0812_largest_triangle_area.py) | Easy | Try every triple of points and use the shoelace formula for the area |
| 883 | [Projection Area of 3D Shapes](math_bits/lc0883_projection_area_of_3d_shapes.py) | Easy | Top view = non-zero cells, front view = sum of row maxima, side view = sum of column maxima |
| 932 | [Beautiful Array](math_bits/lc0932_beautiful_array.py) | Medium | Odds of a beautiful array followed by evens stay beautiful: build up with 2x-1 and 2x, then drop values > n |
| 1015 | [Smallest Integer Divisible by K](math_bits/lc1015_smallest_integer_divisible_by_k.py) | Medium | Track only the remainder of 1, 11, 111, ... mod k; by pigeonhole a zero appears within k steps or never (never if k shares 2 or 5) |
| 1386 | [Cinema Seat Allocation](math_bits/lc1386_cinema_seat_allocation.py) | Medium | Only rows with reservations matter: store each as a bitmask and test the three 4-seat blocks; empty rows fit 2 families |
| 1492 | [The kth Factor of n](math_bits/lc1492_the_kth_factor_of_n.py) | Medium | Count divisors from 1 upward and return the k-th one |
| 1502 | [Can Make Arithmetic Progression From Sequence](math_bits/lc1502_can_make_arithmetic_progression_from_sequence.py) | Easy | Sort; every neighbouring difference must equal the first one |
| 1545 | [Find Kth Bit in Nth Binary String](math_bits/lc1545_find_kth_bit_in_nth_binary_string.py) | Medium | S_n = S_(n-1) + 1 + reverse(invert(S_(n-1))): fold k into the left half, flipping a bit each time it was on the right |
| 1979 | [Find Greatest Common Divisor of Array](math_bits/lc1979_find_greatest_common_divisor_of_array.py) | Easy | gcd of the smallest and the largest value |
| 2485 | [Find the Pivot Integer](math_bits/lc2485_find_the_pivot_integer.py) | Easy | 1+..+x = x+..+n means x*x = n(n+1)/2, so x is the integer square root of the total if it is a perfect square |
| 2523 | [Closest Prime Numbers in Range](math_bits/lc2523_closest_prime_numbers_in_range.py) | Medium | Sieve of Eratosthenes up to right, then scan consecutive primes in [left, right] for the smallest gap |
| 2571 | [Minimum Operations to Reduce an Integer to 0](math_bits/lc2571_minimum_operations_to_reduce_an_integer_to_0.py) | Medium | Greedy on bits: a lone 1 is removed with -1, a run of 1s (ending in 11) is cheaper to turn into one carry with +1 |
| 3115 | [Maximum Prime Difference](math_bits/lc3115_maximum_prime_difference.py) | Medium | Values are at most 100, so precompute the primes; the answer is the last prime index minus the first |

## SQL (LeetCode Database quest, 5/5 levels)

19 MySQL solutions, all accepted on LeetCode: joins, GROUP BY / HAVING, window functions and gaps-and-islands.

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 175 | [Combine Two Tables](sql/lc0175_combine_two_tables.sql) | Easy | LEFT JOIN keeps every person even without an address |
| 178 | [Rank Scores](sql/lc0178_rank_scores.sql) | Medium | DENSE_RANK() window function: ties share a rank, no gaps |
| 180 | [Consecutive Numbers](sql/lc0180_consecutive_numbers.sql) | Medium | Join the table to itself shifted by 1 and 2 ids with the same number |
| 181 | [Employees Earning More Than Their Managers](sql/lc0181_employees_earning_more_than_their_managers.sql) | Easy | Self-join the table: each employee row next to its manager row |
| 184 | [Department Highest Salary](sql/lc0184_department_highest_salary.sql) | Medium | Tuple IN against (department, max salary) keeps ties |
| 262 | [Trips and Users](sql/lc0262_trips_and_users.sql) | Hard | Join both client and driver to non-banned users; cancellation rate = SUM(cancelled) / COUNT(*) per day |
| 584 | [Find Customer Referee](sql/lc0584_find_customer_referee.sql) | Easy | NULL is not <> 2, so check IS NULL separately |
| 585 | [Investments in 2016](sql/lc0585_investments_in_2016.sql) | Medium | Two IN filters: shared tiv_2015 value, unique (lat, lon) location |
| 586 | [Customer Placing the Largest Number of Orders](sql/lc0586_customer_placing_the_largest_number_of_orders.sql) | Easy | GROUP BY customer, ORDER BY COUNT(*) DESC, LIMIT 1 |
| 596 | [Classes With at Least 5 Students](sql/lc0596_classes_with_at_least_5_students.sql) | Easy | HAVING filters groups after GROUP BY |
| 601 | [Human Traffic of Stadium](sql/lc0601_human_traffic_of_stadium.sql) | Hard | Gaps-and-islands: id - ROW_NUMBER() is constant across a run of consecutive ids; keep runs of length >= 3 |
| 608 | [Tree Node](sql/lc0608_tree_node.sql) | Medium | CASE: no parent = Root, is someone's parent = Inner, else Leaf |
| 620 | [Not Boring Movies](sql/lc0620_not_boring_movies.sql) | Easy | Filter odd ids and non-boring descriptions, sort by rating |
| 1045 | [Customers Who Bought All Products](sql/lc1045_customers_who_bought_all_products.sql) | Medium | Distinct products per customer must equal the total number of products |
| 1070 | [Product Sales Analysis III](sql/lc1070_product_sales_analysis_iii.sql) | Medium | Tuple IN against (product, first year) keeps every sale in that year |
| 1141 | [User Activity for the Past 30 Days I](sql/lc1141_user_activity_for_the_past_30_days_i.sql) | Easy | Date range filter, then COUNT(DISTINCT user_id) per day |
| 1193 | [Monthly Transactions I](sql/lc1193_monthly_transactions_i.sql) | Medium | DATE_FORMAT to month; conditional sums with SUM(condition) and SUM(IF(...)) |
| 1280 | [Students and Examinations](sql/lc1280_students_and_examinations.sql) | Easy | CROSS JOIN every student with every subject, LEFT JOIN exams and count them |
| 1341 | [Movie Rating](sql/lc1341_movie_rating.sql) | Medium | Two top-1 queries (most ratings, best February average) joined with UNION ALL |

## More LeetCode

| # | Problem | Technique | Time |
|---|---------|-----------|------|
| 33 | [Search in Rotated Sorted Array](leetcode/lc0033_search_rotated_sorted_array.py) | Modified binary search | O(log n) |
| 69 | [Sqrt(x)](leetcode/lc0069_sqrt_x.py) | Binary search on the answer | O(log x) |
| 209 | [Minimum Size Subarray Sum](leetcode/lc0209_minimum_size_subarray_sum.py) | Sliding window | O(n) |
| 222 | [Count Complete Tree Nodes](leetcode/lc0222_count_complete_tree_nodes.py) | Tree height comparison | O(log² n) |
| 300 | [Longest Increasing Subsequence](leetcode/lc0300_longest_increasing_subsequence.py) | Binary search + tails array | O(n log n) |

## LeetCode Hard

| # | Problem | Approach | Time |
|---|---------|----------|------|
| 4 | [Median of Two Sorted Arrays](hard/lc0004_median_of_two_sorted_arrays.py) | Binary search a partition of the shorter array so the left halves hold the smaller half of all numbers | O(log(min(m, n))) |
| 10 | [Regular Expression Matching](hard/lc0010_regular_expression_matching.py) | Bottom-up DP | O(m * n) |
| 23 | [Merge k Sorted Lists](hard/lc0023_merge_k_sorted_lists.py) | Min-heap holding the current head of every list | O(N log k) |
| 25 | [Reverse Nodes in k-Group](hard/lc0025_reverse_nodes_in_k_group.py) | Find the k-th node of each group, reverse that group in place, reconnect, move on | O(n) |
| 32 | [Longest Valid Parentheses](hard/lc0032_longest_valid_parentheses.py) | Stack of indices | O(n) |
| 37 | [Sudoku Solver](hard/lc0037_sudoku_solver.py) | Backtracking over empty cells, with sets for rows, columns and boxes so each check is O(1) | Exponential worst case |
| 41 | [First Missing Positive](hard/lc0041_first_missing_positive.py) | Cyclic sort | O(n) |
| 42 | [Trapping Rain Water](hard/lc0042_trapping_rain_water.py) | Two pointers | O(n) |
| 44 | [Wildcard Matching](hard/lc0044_wildcard_matching.py) | DP | O(m * n) |
| 51 | [N-Queens](hard/lc0051_n_queens.py) | Backtracking row by row, tracking used columns and both diagonals (r - c and r + c) | O(n!) |
| 52 | [N-Queens II](hard/lc0052_n_queens_ii.py) | Same backtracking as N-Queens, but only count the boards | O(n!) |
| 76 | [Minimum Window Substring](hard/lc0076_minimum_window_substring.py) | Sliding window with a count of characters still missing | O(|s| + |t|) |
| 84 | [Largest Rectangle in Histogram](hard/lc0084_largest_rectangle_in_histogram.py) | Monotonic increasing stack of (start index, height) | O(n) |
| 85 | [Maximal Rectangle](hard/lc0085_maximal_rectangle.py) | Treat each row as the base of a histogram of consecutive '1's above it, then reuse Largest Rectangle in Histogram | O(rows * cols) |
| 115 | [Distinct Subsequences](hard/lc0115_distinct_subsequences.py) | 1-D DP | O(|s| * |t|) |
| 124 | [Binary Tree Maximum Path Sum](hard/lc0124_binary_tree_maximum_path_sum.py) | Post-order DFS | O(n) |
| 127 | [Word Ladder](hard/lc0127_word_ladder.py) | BFS from beginWord | O(N * L * 26) |
| 135 | [Candy](hard/lc0135_candy.py) | Two passes | O(n) |
| 140 | [Word Break II](hard/lc0140_word_break_ii.py) | DFS with memoisation |  |
| 149 | [Max Points on a Line](hard/lc0149_max_points_on_a_line.py) | For each point, count the others by reduced slope (dx, dy) using gcd so no floating point is needed | O(n^2 log C) |
| 154 | [Find Minimum in Rotated Sorted Array II](hard/lc0154_find_minimum_in_rotated_sorted_array_ii.py) | Binary search against the right end | O(log n) on average |
| 188 | [Best Time to Buy and Sell Stock IV](hard/lc0188_best_time_to_buy_and_sell_stock_iv.py) | DP over transactions | O(n * k) |
| 212 | [Word Search II](hard/lc0212_word_search_ii.py) | Build a trie of the words, then DFS from every cell, walking the trie and the board together | O(rows * cols * 4^L) |
| 239 | [Sliding Window Maximum](hard/lc0239_sliding_window_maximum.py) | Monotonic deque of indices with decreasing values | O(n) |
| 295 | [Find Median from Data Stream](hard/lc0295_find_median_from_data_stream.py) | Two heaps | O(log n) per add |
| 297 | [Serialize and Deserialize Binary Tree](hard/lc0297_serialize_and_deserialize_binary_tree.py) | Pre-order traversal with '#' for empty children | O(n) |
| 312 | [Burst Balloons](hard/lc0312_burst_balloons.py) | Interval DP | O(n^3) |
| 329 | [Longest Increasing Path in a Matrix](hard/lc0329_longest_increasing_path_in_a_matrix.py) | DFS with memoisation | O(rows * cols) |
| 354 | [Russian Doll Envelopes](hard/lc0354_russian_doll_envelopes.py) | Sort by width ascending and height descending (so equal widths cannot nest), then LIS on heights | O(n log n) |
| 410 | [Split Array Largest Sum](hard/lc0410_split_array_largest_sum.py) | Binary search on the answer | O(n log(sum)) |

## Classic DSA

| # | Problem | Technique |
|---|---------|-----------|
| 1 | [Two Sum](solutions/p01_two_sum.py) | Hash map |
| 2 | [Valid Parentheses](solutions/p02_valid_parentheses.py) | Stack |
| 3 | [Reverse Linked List](solutions/p03_reverse_linked_list.py) | Pointers |
| 4 | [Maximum Subarray](solutions/p04_max_subarray.py) | Kadane's algorithm |
| 5 | [Binary Search](solutions/p05_binary_search.py) | Divide and conquer |
| 6 | [Climbing Stairs](solutions/p06_climbing_stairs.py) | Dynamic programming |
| 7 | [Group Anagrams](solutions/p07_group_anagrams.py) | Hashing sorted keys |
| 8 | [Longest Substring Without Repeating Characters](solutions/p08_longest_substring.py) | Sliding window |
| 9 | [Number of Islands](solutions/p09_number_of_islands.py) | BFS on a grid |
| 10 | [Merge Intervals](solutions/p10_merge_intervals.py) | Sorting |
