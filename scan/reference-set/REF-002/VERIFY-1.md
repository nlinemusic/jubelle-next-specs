# REF-002 citation check, pass 1 (A-REFSET-002)

Checker: session A-REFSET-002, fresh specification agent (ENV-A), not the writer of REF-001 or of R-REFSET-001's check; 29 Dec 2026. Under SPEC-906 v0.9 R-140 item 3 and OD-930 (free sources only).

Method: for each citation supporting a `Dn` or `Cn` item that was marked `[verify citation]`, "title/section/stable name checked" only, "checked by R-REFSET-001" (REF-001's marks were not written to the v0.9 definition), or unmarked, a free public copy was opened with WebFetch and the cited part read for the proposition the item relies on. Paid sources were not opened. Reasons are in the checker's own words. A citation confirmed here is marked `[verified-1]` in the entry; it counts as `verified` only after pass 2 confirms it. "Copy" gives the edition or the date the copy was opened (29 Dec 2026 unless stated).

Columns: entry/item | source | edition / copy | URL opened | section found | confirmed | reason.

## E01 Comparison sorts
| Item | Source | Copy | URL | Section found | Confirmed | Reason |
|---|---|---|---|---|---|---|
| E01-D1 | Sedgewick–Wayne, *Algorithms* 4e, public site | site as served 28–29 Dec 2026 | https://algs4.cs.princeton.edu/21elementary/ | 2.1 Elementary Sorts | yes | Insertion sort grows a sorted left part, moving larger items one place right to make room (so scanning from the right end); counts exchanges too. |
| E01-D2 | same | same | same | 2.1 | yes | Selection sort finds the smallest remaining item and exchanges it into the next position, repeated. |
| E01-D3 | Sedgewick–Wayne | same | https://algs4.cs.princeton.edu/22mergesort/ | 2.2 Mergesort | no (partial) | Split, sort halves, merge is stated; front-element comparison and remainder copy not stated in prose. Not relied on. |
| E01-D3 | Open Data Structures (Java ed.), Morin | online edition as served 29 Dec 2026 | https://opendatastructures.org/ods-java/11_1_Comparison_Based_Sorti.html | 11.1.1 Merge-Sort | yes | Splits into halves, sorts each recursively, merge takes the smaller front element and copies the rest once one side is empty. |
| E01-D4 | Sedgewick–Wayne | site | https://algs4.cs.princeton.edu/23quicksort/ | 2.3 Quicksort | yes | Partition around an item placed in final position, then sort both sides recursively; partition comes first. |
| E01-D5 | Sedgewick–Wayne | site | https://algs4.cs.princeton.edu/24pq/ | 2.4 Priority Queues (heapsort) | no (partial) | Construction then sortdown is stated; exchange-with-last wording only implied. Not relied on. |
| E01-D5 | Open Data Structures | as above | as above | 11.1.3 Heap-sort | yes | Builds the heap first, then repeatedly swaps root with last heap element, shrinks the heap and trickles down from the root. |
| E01-D6 | Sedgewick–Wayne | site | https://algs4.cs.princeton.edu/25applications/ | 2.5 Sorting Applications (stability) | no | Says insertion sort and mergesort are stable, but not the tie mechanism the item names. |
| E01-D6 | C++ working draft [algorithm.stable] (second source tried) | eel.is draft, commit 52a6c452 | https://eel.is/c++draft/algorithm.stable | 16.4.6.8 Requirements for stable algorithms | no | Defines stability as keeping equivalent elements' order; nothing on how insertion or merge do it. Also ODS 11.1.1's merge takes from the right input on ties. Item moved to E01-O14. |
| E01-D7 | C++ working draft [alg.sorting] | eel.is draft, commit 52a6c452 | https://eel.is/c++draft/alg.sorting | 26.8 Sorting and related operations | yes | Specifies sort, stable_sort, partial_sort, make_heap, sort_heap in their own subclauses. (ISO/IEC 14882:2020 itself is paid; the draft is the free copy.) |
| — | Hoare 1962 (Computer Journal); Williams 1964, Floyd 1964 (CACM); Bentley–McIlroy 1993 (SP&E) | — | not opened | — | — | Unmarked journal articles, treated as paid (no free copy recorded); every D item they back is covered above or moved. Status: unverified. |
| — | Knuth TAOCP 3; CLRS 3e | — | not opened | — | — | paid-only. |

## E02 Counting and radix sort
| Item | Source | Copy | URL | Section found | Confirmed | Reason |
|---|---|---|---|---|---|---|
| E02-D1 | Open Data Structures (Java ed.) | online, 29 Dec 2026 | https://opendatastructures.org/ods-java/11_2_Counting_Sort_Radix_So.html | 11.2.1 Counting Sort | yes | Counts each key, prefix sum gives positions, placement pass puts each element at its key's position and moves that position on. |
| E02-D2 | same | same | same | 11.2.2 Radix-Sort | yes | Counting-sort passes from least to most significant digit; says correctness depends on counting sort being stable. |
| E02-D3 | Sedgewick–Wayne public site | 29 Dec 2026 | https://algs4.cs.princeton.edu/51radix/ | 5.1 String Sorts | no | Page names MSD.java but does not describe the steps in prose. |
| E02-D3 | Wikipedia "Radix sort" (second source, added) | as served 29 Dec 2026 (stored copy 30 Nov 2026) | https://en.wikipedia.org/wiki/Radix_sort | passage comparing LSD and MSD (no heading shown in the copy read) | yes | MSD distributes by the most significant digit and each bucket is sorted again by the next digit, recursively. Pass 2 should confirm the heading. |
| — | CLRS 3e; Knuth TAOCP 3 | — | not opened | — | — | paid-only. |

## E03 Binary search
| Item | Source | Copy | URL | Section found | Confirmed | Reason |
|---|---|---|---|---|---|---|
| E03-D1 | Sedgewick–Wayne public site | 29 Dec 2026 | https://algs4.cs.princeton.edu/11model/ | 1.1 Programming Model (binary search example) | yes | Keeps lo..hi bounds on a sorted array, tests the middle entry, keeps the half the comparison selects, stops when found or interval empty. |
| E03-D2 | same | same | same | same | yes | The comparison with the middle entry decides which half is kept; the middle is taken inside the current bounds. |
| E03-D1/D2 | Bloch 2006, Google Research blog | post of 2 Jun 2006, update 17 Feb 2008 | https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/ | whole post | no | Shows the method only as code and gives several overflow-safe midpoint forms (supports E03-O11 being open). Not relied on. |
| E03-C1 | C++ working draft | eel.is, commit 52a6c452 | https://eel.is/c++draft/iterator.requirements.general ; https://eel.is/c++draft/alg.binary.search | 24.3.1 [iterator.requirements.general]; 26.8.4 [alg.binary.search] | yes | Ranges are half-open [i, s) with a past-the-end value; the binary-search algorithms take first and last. |
| E03-C2 | C++ working draft | same | https://eel.is/c++draft/alg.binary.search | 26.8.4.2–26.8.4.5 | yes | Fixes the results of lower_bound, upper_bound, equal_range and binary_search. |
| — | Knuth; CLRS; Bentley | — | not opened | — | — | paid-only. |

## E04 Interval merging
No `Dn` or `Cn` item (all moved to `On` by R-REFSET-001). Klee 1977 and CLRS: paid-only, not opened.

## E05 Union–find
| Item | Source | Copy | URL | Section found | Confirmed | Reason |
|---|---|---|---|---|---|---|
| E05-D2, D3 | Sedgewick–Wayne public site | site, stored copy 23 Dec 2026 | https://algs4.cs.princeton.edu/15uf/ | 1.5 Case Study: Union-Find (quick-union) | yes | Find follows links to a self-linked root; union finds both roots and links one to the other. |
| E05-D1 | same | same | same | same | no | Roots are self-linked, but initialisation of every element as its own root is not stated in words. |
| E05-D4 | same | same | same | weighted quick-union; path compression | no (partial) | Union by size and path compression in main text; union by rank (height) only as an exercise. |
| E05-D1 to D4 | Wikipedia "Disjoint-set data structure" (second source, added) | as served 29 Dec 2026 (stored copy 14 Dec 2026) | https://en.wikipedia.org/wiki/Disjoint-set_data_structure | prose on making sets, find, union, union by rank/size, path compression (headings not visible in the copy read) | yes | New element is its own parent; find walks to the root; union links differing roots; rank with increment on ties, or size added; path nodes re-pointed to the root. Pass 2 should confirm headings. |
| — | Tarjan 1975, Tarjan–van Leeuwen 1984 (JACM); Galler–Fischer 1964 (CACM) | — | not opened | — | — | Unmarked journal articles, no free copy recorded: unverified. |
| — | CLRS 3e | — | not opened | — | — | paid-only. |

## E06 Heaps and priority queues
| Item | Source | Copy | URL | Section found | Confirmed | Reason |
|---|---|---|---|---|---|---|
| E06-D1 to D4 | Sedgewick–Wayne public site | stored copy 29 Dec 2026 | https://algs4.cs.princeton.edu/24pq/ | 2.4 Priority Queues | yes | Array-stored complete tree with index arithmetic; swim and sink with the larger child; insert appends then swims; delete-max moves last to top, shrinks, sinks. |
| E06-D1 to D4 | Open Data Structures (Java ed.) | online, 29 Dec 2026 | https://opendatastructures.org/ods-java/10_1_BinaryHeap_Implicit_Bi.html | 10.1 BinaryHeap: An Implicit Binary Tree | yes | Same operations for a min-heap with 0-based children 2i+1, 2i+2. |
| E06-D5 | Sedgewick–Wayne | as above | as above | 2.4, index priority queue and Exercise 5 | partial | An inverse array maps indices to heap positions and only the exchange changes; no change-key procedure is described. Item narrowed to the position map; change-key moved to E06-O9 (no second source tried: narrowing is stricter). |
| E06-D6 | C++ working draft | eel.is, commit 52a6c452 | https://eel.is/c++draft/alg.heap.operations ; https://eel.is/c++draft/priority.queue | 26.8.8 Heap operations; 23.6.4 priority_queue | yes | Heap defined so no parent compares less than a child (max-heap under less); priority_queue keeps its container with make_heap/push_heap/pop_heap, top is front. |
| — | CLRS 3e; Knuth TAOCP 3 | — | not opened | — | — | paid-only. |

## E07 Ring buffer
| Item | Source | Copy | URL | Section found | Confirmed | Reason |
|---|---|---|---|---|---|---|
| E07-D1, D2, D3 | Linux kernel docs, "Circular Buffers" (Howells, McKenney) | as served 29 Dec 2026 | https://docs.kernel.org/core-api/circular-buffers.html | whole page | yes | Fixed-size buffer, head advanced by the producer after inserting, tail by the consumer after removing, both wrap to 0; empty when equal, full kept one slot short. |
| E07-D1 | Open Data Structures 2.3 | online, 29 Dec 2026 | https://opendatastructures.org/ods-java/2_3_ArrayQueue_Array_Based_.html | 2.3 ArrayQueue | partial | Circular array with head and count and modular wrap, but it resizes, so not fixed capacity. Not relied on. |
| — | Knuth TAOCP 1; CLRS 3e | — | not opened | — | — | paid-only. |

