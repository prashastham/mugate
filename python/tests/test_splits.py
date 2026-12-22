from mugate.config import EXCLUDED_SUBJECTS, SUBJECTS
from mugate.splits import split_subjects


def test_no_subject_is_in_two_sets():
    split = split_subjects(SUBJECTS)
    assert sorted(split.train + split.val + split.test) == sorted(SUBJECTS)


def test_split_is_repeatable():
    assert split_subjects(SUBJECTS) == split_subjects(SUBJECTS)


def test_bad_subjects_are_excluded():
    assert len(SUBJECTS) == 105
    assert not EXCLUDED_SUBJECTS & set(SUBJECTS)
