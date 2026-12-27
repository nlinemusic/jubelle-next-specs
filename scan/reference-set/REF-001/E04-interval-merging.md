# REF-001 / E04: Merging overlapping intervals (union of intervals)

## Summary
To replace a set of intervals by the fewest disjoint intervals covering the same points, sort the intervals by their start, then sweep once: keep a current merged interval; each next interval either overlaps (or, depending on the rule, touches) the current one, which is then extended to the larger end, or it starts a new merged interval after the current one is emitted. The length of the union is obtained the same way (Klee's measure problem in one dimension).

## Defining operations (X2)
- **E04-D1** Sorting by start point before the sweep (the sweep needs sorted order: order dependency). Klee 1977.
- **E04-D2** A single sweep that compares the next start with the current end, and either extends the current end to the maximum of the two ends or closes the current interval and opens a new one.
- **E04-D3** Emitting (or accumulating the length of) the last open interval after the sweep.

## Established conventions (X3)
- **E04-C1** An interval stored or passed as start then end (minimum before maximum).

## Optional choices (always counted)
- **E04-O1** Whether touching intervals merge (`next.start <= cur.end` versus `<`), which depends on closed versus half-open intervals; unless the quoted text fixes the interval type, the comparison is counted.
- **E04-O2** Tie-breaking in the sort (by end, ascending or descending), sorting a copy or in place, comparator form.
- **E04-O3** Names (`merge`, `coalesce`, `normalize`, `Interval`, `Span`, `lo`, `hi`, `begin`, `end`) and the interval type's layout (struct, pair, two arrays).
- **E04-O4** Output policy: new vector, in-place compaction with a write index, callback, or returning only the total length.
- **E04-O5** Handling of empty or reversed intervals (start greater than end), empty input, tolerance for floating-point ends (any value counted).
- **E04-O6** Alternatives that avoid sorting (interval tree, sweep with event points sorted separately, bitmaps).

## Citations
- V. Klee, "Can the measure of ∪[a_i, b_i] be computed in less than O(n log n) steps?", *The American Mathematical Monthly* 84(4):284–285, 1977. [verify citation]
- T. H. Cormen et al., *Introduction to Algorithms*, 3rd ed., MIT Press, 2009, §14.3 (interval trees: closed intervals and the interval trichotomy), for the overlap test only. [verify citation]
