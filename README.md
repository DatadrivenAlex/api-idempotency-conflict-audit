# Api Idempotency Conflict Audit

Detect idempotency-key reuse with mismatching canonical JSON request bodies in supplied logs.

## Run

Python 3.11+; no runtime dependencies.

```sh
python main.py example.json
python -m pip install pytest
python -m pytest -q
```

The example is synthetic and this is an AI-assisted demonstration, not a production service. Edit a copy of `example.json` to use your own input; output is JSON. Invalid inputs return exit code 2.

## Scope and limitations

Offline diagnostics only. Compares parsed JSON values with deterministic serialization; it does not enforce idempotency or inspect live traffic.

Tests cover normal cases, invalid input and boundaries. Source is intentionally compact for inspection and extension.

## Example input

```json
{
  "requests": [
    {
      "tenant": "t1",
      "key": "k1",
      "body": {
        "amount": 10
      }
    },
    {
      "tenant": "t1",
      "key": "k1",
      "body": {
        "amount": 11
      }
    },
    {
      "tenant": "t2",
      "key": "k1",
      "body": {
        "amount": 10
      }
    }
  ]
}
```

## Example output

```json
{
  "request_count": 3,
  "conflicts": [
    {
      "tenant": "t1",
      "key": "k1",
      "variants": [
        {
          "sha256": "1dcb03dbb432a0fc253f1abc9c1f13e3b553bfff92d2f6015f8da9a97d3d692f",
          "indices": [
            1
          ]
        },
        {
          "sha256": "a8b88b82fe90a16048eb8851fe382405395cd395dafaa7ca9be90ec00f82a72b",
          "indices": [
            0
          ]
        }
      ]
    }
  ]
}
```
