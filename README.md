# Review Benchmark (Python)

Purpose: benchmark code review tools using focused pull requests that each introduce a single defect with a known severity. Baseline code is correct; each PR adds exactly one issue.

Severities
- Low: Falsy handling of `sample_rate = 0.0`
- Medium: Shared default timestamp in dataclass
- High: Invalid `queue.ShutDown` exception handling
- Critical: Null reference if `github_authenticated_user` state is missing

Local usage (no CI, no tests)
- Python 3.12 recommended
- Create venv: `python -m venv .venv && source .venv/bin/activate`
- Install dev deps: `pip install -e .[dev]`

Structure
- `src/cr_benchmark/metrics.py`
- `src/cr_benchmark/models.py`
- `src/cr_benchmark/worker.py`
- `src/cr_benchmark/auth.py`
