# Ralplan quality-gate configuration

Example `.omx-config.json` configuration (install the referenced custom skills first):

```json
{
  "qualityGates": {
    "ralplan": [
      "design-audit",
      { "skill": "security-audit", "mode": "blocking" },
      { "skill": "compliance-check", "mode": "advisory", "model": "claude-opus" }
    ]
  }
}
```
