# Ternary circle

Greedily choose weights for a signed ternary code on a finite circle.
Distinct input words have circular distance at least the requested
separation. The routine keeps the exact signed difference residues,
checking only the new differences when a weight is added. A failed
search does not certify impossibility.

```python
>>> from ternary_circle import separated_words
>>> separated_words(100, 2, 2, [2, 3, 4, 5, 6, 7, 8])
(2, 6)

```

Only the Python standard library is needed. Run `python -m unittest`
and `python -m doctest README.md`.
