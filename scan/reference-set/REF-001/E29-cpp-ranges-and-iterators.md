# REF-001 / E29: C++ ranges, iterator pairs and begin/end

## Summary
The C++ standard library describes a sequence by an iterator to its first element and an iterator one past its last element (a half-open range, written [first, last)); an empty range has first equal to last. Algorithms take such pairs (or, since C++20, a range object), loops advance with `++` and compare with `!=` against the end, and a type becomes usable in a range-based `for` loop by providing `begin` and `end` (as members or found by argument-dependent lookup).

## Established conventions (X3) and standard requirements (X1)
- **E29-C1 (X3):** parameters ordered first then last; half-open interpretation; returning `last` (or the end iterator) to signal "not found" from a function that follows the standard library's style. ISO/IEC 14882 [iterator.requirements.general].
- **E29-C2 (X1):** the member or free-function names `begin` and `end` (and `cbegin`, `cend`, `size`, `data`, `empty`, `value_type`, `iterator`, `const_iterator`, `difference_type`, `iterator_category` and the other names that a standard facility looks up) where the code would not work with the standard facility otherwise. [stmt.ranged], [iterator.traits], [range.access], [container.requirements].
- **E29-C3 (X3):** the loop form `for (auto it = first; it != last; ++it)` and the range-based `for` loop as the language's ordinary forms (bounded by R-143: the syntax only, never the loop body or the routine around it).

## Optional choices (always counted)
- **E29-O1** Names of the user's own range types, iterator classes, and of parameters other than the conventional `first`/`last` (and whether those are used at all; using `begin`/`end` as parameter names is a choice).
- **E29-O2** Whether an API takes an iterator pair, a pointer and length, a `std::span`, a C++20 range, or a container reference.
- **E29-O3** Iterator category provided (forward, bidirectional, random access, contiguous) beyond what the quoted text requires; which operators are implemented; sentinel types.
- **E29-O4** Prefix versus postfix increment, `!=` versus `<` in hand-written loops (where both work), index loops instead of iterators.
- **E29-O5** Member versus free `begin`/`end`; const overloads; `noexcept` and `[[nodiscard]]` placement.
- **E29-O6** The layout and member order of an iterator or range class, and helper boundaries.

## Citations
- ISO/IEC 14882:2020, *Programming languages — C++*: [iterator.requirements.general] (ranges denoted by a pair of iterators; past-the-end values), [stmt.ranged] (range-based for), [range.access] (`std::ranges::begin`, `end`), [iterator.traits], [container.requirements.general]. Public working draft: https://eel.is/c++draft/ [verify citation]
- B. Stroustrup, *The C++ Programming Language*, 4th ed., Addison-Wesley, 2013, §4.5 (algorithms: sequences given by begin/end pairs) and §33.1 (iterator model). [verify citation]
