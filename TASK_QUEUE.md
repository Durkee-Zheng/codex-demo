# Local task queue

The scheduler reads the JSON array below. Set `enabled` to `false` to disable a task. An optional `issue` number links a local task to a GitHub Issue for deduplication.

```json
[
  {
    "id": "local-hello",
    "prompt": "Add a goodbye(name) function to hello.py and cover normal and empty-name cases with unit tests."
  },
  {
    "id": "local-failure",
    "prompt": "Demonstration failure path: return a nonzero result after recording the attempt."
  }
]
```
