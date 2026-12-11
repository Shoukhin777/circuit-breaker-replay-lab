# Circuit Breaker Replay Lab

Created and owned by Shoukhin.

Replay a deterministic sequential service-call circuit breaker with failure thresholds, cooldown and half-open trial behavior.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "failure_threshold": 2,
  "cooldown_seconds": 10,
  "events": [
    {
      "at": 0,
      "success": false
    },
    {
      "at": 1,
      "success": false
    },
    {
      "at": 5,
      "success": true
    },
    {
      "at": 11,
      "success": true
    }
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the calculation completed, not that real infrastructure is safe. Invalid input exits 2.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Nondecreasing integer timestamps, supplied hypothetical call outcomes, consecutive-failure threshold and positive cooldown seconds. |
| Output | Per-event allow or reject decision, resulting breaker state, consecutive failures, and summary call counts. |
| Limitations | Single sequential simulation with one trial at expiry. Rejected hypothetical outcomes are ignored. Not a concurrency-safe production breaker, actual network caller, health checker or recovery guarantee. No real commands executed. |

Use synthetic or authorized inputs; review source and examples before integration. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#CircuitBreaker #Resilience #ServiceRecovery #Simulation #Automation #Python #UnlimitedbdLabs #OpenSource #OfflineTools

## License
MIT. See LICENSE.
