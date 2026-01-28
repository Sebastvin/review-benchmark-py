import random
from typing import Optional


def should_sample(sample_rate: Optional[float]) -> bool:
    """Return True if an event should be sampled (0.0..1.0).
    None means sampling enabled by default."""
    if sample_rate is None:
        return True
    if not (0.0 <= sample_rate <= 1.0):
        raise ValueError("sample_rate must be between 0.0 and 1.0")
    return random.random() < sample_rate
