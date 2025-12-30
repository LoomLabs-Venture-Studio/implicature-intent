# Contributing to Implicature Intent

We welcome contributions!

## Guidelines
1. **Determinism**: The default engine must remain deterministic.
2. **Parity**: Any logic change in Node.js must be mirrored in Python (and vice versa).
3. **Tests**: Add tests for any new heuristic patterns.

## Development
- `packages/node`: `npm install`, `npm test`
- `packages/python`: `pip install .`, `pytest`
