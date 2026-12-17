"""Greedy separation of signed ternary words on an integer circle."""
from bisect import bisect_left
from typing import Iterable

def separated_words(modulus:int, distance:int, width:int, choices:Iterable[int]) -> tuple[int,...] | None:
    """Choose weights so all distinct words in {-1,0,1}^width have residues
    at circular distance at least distance. None is a greedy failure only.

    >>> separated_words(100, 2, 2, [2, 3, 4, 5, 6, 7, 8])
    (2, 6)
    """
    if modulus<=0 or distance<=0 or width<0:
        raise ValueError("modulus and distance must be positive; width cannot be negative")
    candidates=iter(sorted({x%modulus for x in choices}))
    differences={0}
    weights=[]
    for _ in range(width):
        ordered=sorted(differences)
        def apart(x:int) -> bool:
            x%=modulus
            j=bisect_left(ordered,x)
            return min((ordered[j%len(ordered)]-x)%modulus,
                       (x-ordered[(j-1)%len(ordered)])%modulus)>=distance
        for p in candidates:
            if apart(p) and apart(2*p):
                weights.append(p)
                differences={(s+c*p)%modulus for s in differences for c in (-2,-1,0,1,2)}
                break
        else:
            return None
    return tuple(weights)
