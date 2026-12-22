"""Split by person, never by trial.

If trials from one person land in both train and test, the score measures how
well the model knows that person, not how well it works on someone new.
"""

from collections.abc import Sequence
from typing import NamedTuple

import numpy as np

from mugate.config import SEED


class Split(NamedTuple):
    train: list[int]
    val: list[int]  # for choosing settings
    test: list[int]  # look at this as rarely as you can


def split_subjects(subjects: Sequence[int], seed: int = SEED) -> Split:
    """Roughly 70% train, 15% validation, 15% test."""
    if len(subjects) < 5:
        raise ValueError("need at least 5 subjects")
    shuffled = np.random.default_rng(seed).permutation(sorted(subjects)).tolist()
    n_held_out = max(1, round(0.15 * len(shuffled)))
    return Split(
        train=sorted(shuffled[2 * n_held_out :]),
        val=sorted(shuffled[n_held_out : 2 * n_held_out]),
        test=sorted(shuffled[:n_held_out]),
    )
