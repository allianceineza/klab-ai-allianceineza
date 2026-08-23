"""
Utility functions for Assignment 1: Python for AI Warm-Up.

These implement the three required functions:
normalise, summarise_scores, and safe_divide.
"""


def normalise(values, minimum=None, maximum=None):
    """
    Scale a list of numbers into the 0-1 range.

    Args:
        values (list[float]): the numbers to scale.
        minimum (float, optional): lower bound to scale against.
            Defaults to min(values) if not supplied.
        maximum (float, optional): upper bound to scale against.
            Defaults to max(values) if not supplied.

    Returns:
        list[float]: each value rescaled to sit between 0 and 1.
        If every value is identical (span of 0), returns a list of
        0.0s instead of raising a ZeroDivisionError.
    """
    lo = min(values) if minimum is None else minimum
    hi = max(values) if maximum is None else maximum
    span = (hi - lo) or 1  # avoid division by zero when all values match
    return [(v - lo) / span for v in values]


def summarise_scores(scores):
    """
    Summarise a list of numeric scores.

    Args:
        scores (list[float]): the scores to summarise.

    Returns:
        dict: with keys 'count', 'mean', 'minimum', 'maximum', and
        'above_threshold' (count of scores >= 0.8). For an empty
        list, count/above_threshold are 0 and mean/minimum/maximum
        are None, since there is no meaningful value to report.
    """
    if not scores:
        return {
            "count": 0,
            "mean": None,
            "minimum": None,
            "maximum": None,
            "above_threshold": 0,
        }

    return {
        "count": len(scores),
        "mean": sum(scores) / len(scores),
        "minimum": min(scores),
        "maximum": max(scores),
        "above_threshold": sum(1 for s in scores if s >= 0.8),
    }


def safe_divide(numerator, denominator, default=0.0):
    """
    Divide two numbers, guarding against bad input.

    Args:
        numerator (float): the value to divide.
        denominator (float): the value to divide by.
        default (float, optional): value returned when the division
            is not possible (zero denominator or non-numeric input).
            Defaults to 0.0.

    Returns:
        float: numerator / denominator, or default if the
        denominator is zero or either input is not numeric.
    """
    try:
        return numerator / denominator
    except (TypeError, ZeroDivisionError):
        return default


def train_stretch(model_name, *datasets, **hyperparams):
    """
    Stretch goal: demonstrate *args and **kwargs, in the style of
    the train() example from class.

    Args:
        model_name (str): name of the model being trained.
        *datasets (str): any number of dataset file names.
        **hyperparams: any number of named hyperparameters.

    Returns:
        None. Prints what it received.
    """
    print(model_name, datasets, hyperparams)
