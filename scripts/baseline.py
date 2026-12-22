"""Day 3: the score your CNN has to beat (CSP + LDA on unseen people).

    python scripts/baseline.py --n-subjects 20
    python scripts/baseline.py                   # all 105 subjects
    python scripts/baseline.py --backend rust    # after building the bindings
"""

import argparse

import mne
import numpy as np
from mne.decoding import CSP
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.pipeline import make_pipeline

from mugate.config import SUBJECTS
from mugate.data import load_subject
from mugate.splits import split_subjects


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--n-subjects", type=int, default=len(SUBJECTS))
    parser.add_argument("--backend", choices=["scipy", "rust"], default="scipy")
    parser.add_argument(
        "--test", action="store_true", help="score the test set (only when finished)"
    )
    args = parser.parse_args()
    mne.set_log_level("ERROR")

    split = split_subjects(SUBJECTS[: args.n_subjects])
    held_out, name = (split.test, "test") if args.test else (split.val, "validation")

    train = [load_subject(s, args.backend) for s in split.train]
    model = make_pipeline(
        CSP(n_components=6, reg="ledoit_wolf", log=True), LinearDiscriminantAnalysis()
    )
    model.fit(np.concatenate([x for x, _ in train]), np.concatenate([y for _, y in train]))

    scores = [model.score(*load_subject(s, args.backend)) for s in held_out]
    for subject, score in zip(held_out, scores):
        print(f"  subject {subject:3d}: {score:.1%}")
    print(
        f"CSP + LDA, {len(split.train)} training and {len(held_out)} {name} subjects: "
        f"{np.mean(scores):.1%} mean, {np.std(scores):.1%} SD across people (chance is 50%)"
    )


if __name__ == "__main__":
    main()
