# Lab 12: Higher Order Functions

## Starter Repo
https://github.com/CS-USI/cs379-2026fa-lab12-higher-order-functions

Make your own copy before you change anything. Don't push your completed work to this
instructor starter repository. Submit the items below through Blackboard.

Full assignment: `Lab_12_Higher_Order_Functions.md`.

## Run
```bash
python test_hof.py
```
Complete `my_map`, `my_filter`, `my_reduce`, and `process_pipeline`
in `hof_pipeline.py`. The **Purity Clause scan runs first** - any
`x = ...` assignment anywhere in the file (including inside
`process_pipeline`) is an automatic 0, before a single test runs.
Success Token prints once every check passes.

**Tip for `process_pipeline` without assignment:** pass an intermediate
result as a function argument when you need to use it more than once.
A lambda parameter is one way to do that without a plain `x = ...`
statement. Trace the valid list and converted list from class first.

## Submit
1. `Lab12_Theory.pdf` (or `.md`)
2. `hof_pipeline.py`
3. `Project_Extension_Proposal.md` (see `Extension/`) - also due this week
4. The Success Token
