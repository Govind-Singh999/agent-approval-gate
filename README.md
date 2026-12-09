# Agent Approval Gate

Evaluate proposed actions against explicit permissions and approval receipts.

## Quick start

Python 3.10+; no third-party runtime dependencies. From this directory:

```sh
python app.py
python -m unittest discover -v
```

The optional positional argument is a JSON file matching `example.json`. Output is JSON on stdout.

## Scope & limitations

Policy evaluator only; never executes actions. Receipt authentication must be supplied by a host.

## Sample input

```json
{
  "allowed": [
    "read",
    "send"
  ],
  "requires_approval": [
    "send"
  ],
  "actions": [
    {
      "id": "1",
      "action": "read"
    },
    {
      "id": "2",
      "action": "send"
    }
  ]
}
```

## License

MIT. See LICENSE.


## Project ownership

Govind Singh Kushwah — GOVIND AI LABS. Early-stage independent reference implementation; AI-assisted development.
