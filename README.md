# OpenOCSF Normalizer

**An open-source, stateless, high-speed security log normalizer that converts raw vendor telemetry (starting with SentinelOne) into validated OCSF (Open Cybersecurity Schema Framework) events.**

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![OCSF](https://img.shields.io/badge/OCSF-1.3.0-green.svg)](https://schema.ocsf.io)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org)

---

## Why OpenOCSF Normalizer?

Security teams adopting modern data lakes (**Amazon Security Lake**, **Apache Iceberg**, **OpenSearch**, **Splunk**) need their logs normalized to **OCSF**. Many EDR and security tools still export proprietary JSON or legacy CEF/Syslog formats.

**OpenOCSF Normalizer** bridges this gap without heavy infrastructure or proprietary ETL pipelines:

- **Zero Infrastructure / Stateless**: Run as a CLI, import as a Python library, or deploy inside an **AWS Lambda** function.
- **Declarative YAML Mappings**: Add or customize vendor parsers without touching core engine code.
- **Built-in Schema Validation**: Guarantees compliance with official OCSF mandatory fields (`class_uid`, `category_uid`, `severity_id`, `time`, etc.).
- **Production-Ready Outputs**: Export directly to **JSON / NDJSON** or **Apache Parquet (Snappy)** for immediate ingestion into AWS Security Lake.

---

## Architecture

Raw security logs (SentinelOne JSON, CEF2, or future community plugins) are auto-detected, mapped via declarative YAML, validated against the OCSF schema, and emitted as compliant JSON or Parquet.

---

## Supported Sources & OCSF Classes

### SentinelOne (Flagship Connector)

| Raw SentinelOne Log Type                          | Input Format | Target OCSF Class       | `class_uid` | Status     |
|---------------------------------------------------|--------------|-------------------------|-------------|------------|
| Threats / Alerts (`/web/api/v2.1/threats`)        | JSON         | Detection Finding       | `2004`      | Ready      |
| Process Telemetry (Deep Visibility / Cloud Funnel)| JSON         | Process Activity        | `1007`      | Ready      |
| File Telemetry (Deep Visibility / Cloud Funnel)   | JSON         | File System Activity    | `1001`      | Ready      |
| Network Connections (Deep Visibility)             | JSON         | Network Activity        | `4001`      | Planned    |
| Management Activities (Syslog)                    | CEF2         | Account / API Activity  | `3002` / `6003` | Planned |

---

## Quickstart

### Installation

```bash
pip install openocsf-normalizer
```

### 1. Command Line Interface (CLI)

Convert a file of SentinelOne threat logs into OCSF JSON:

```bash
openocsf convert \
  --source sentinelone \
  --input samples/s1_threats.json \
  --format json \
  --output out_ocsf.json
```

Convert directly to **Apache Parquet** (ready for Amazon Security Lake S3 buckets):

```bash
openocsf convert \
  --source sentinelone \
  --input samples/s1_deep_visibility.json \
  --format parquet \
  --output s3://my-security-lake-bucket/ext/sentinelone/data.parquet
```

### 2. Python Library (e.g., AWS Lambda / Custom Pipelines)

```python
from openocsf import Normalizer

normalizer = Normalizer(source="sentinelone")

raw_event = {
    "threatInfo": {
        "threatName": "Mimikatz.exe",
        "classification": "Hacktool",
        "confidenceLevel": "malicious",
        "createdAt": "2026-12-04T20:15:00.000Z"
    },
    "agentRealtimeInfo": {
        "agentComputerName": "WORKSTATION-01",
        "agentIpV4": "10.0.1.42"
    }
}

ocsf_event = normalizer.normalize(raw_event)
print(ocsf_event.model_dump_json(indent=2))
```

---

## Adding a New Connector (Community Contributions)

Want to add support for **CrowdStrike**, **Okta**, **Palo Alto**, or **Fortinet**? You don't need to modify the Python engine—just add a declarative YAML mapping file.

1. Create a new mapping file in `mappings/<vendor>/<event_type>.yaml`:

```yaml
meta:
  vendor: sentinelone
  event_type: threat
  ocsf_class_uid: 2004
  ocsf_version: "1.3.0"

match:
  exists: ["threatInfo.threatName"]

fields:
  time: "threatInfo.createdAt | to_epoch_ms"
  severity_id: "threatInfo.confidenceLevel | map_severity"
  finding_info.title: "threatInfo.threatName"
  finding_info.types: ["threatInfo.classification"]
  device.hostname: "agentRealtimeInfo.agentComputerName"
  device.ip: "agentRealtimeInfo.agentIpV4"
```

2. Add an anonymized sample log in `samples/<vendor>/` and run the test suite:

```bash
pytest tests/test_mappings.py
```

3. Open a Pull Request!

---

## Roadmap

- [x] Core YAML mapping engine & OCSF v1.3.0 Pydantic validation
- [x] SentinelOne Threats (2004), Process (1007), and File (1001) mappings
- [x] Apache Parquet output support for Amazon Security Lake
- [ ] SentinelOne CEF2 Syslog parser
- [ ] AWS Lambda & Terraform deployment module
- [ ] Community connectors: CrowdStrike Falcon, Okta System Log, Suricata

---

## Contributing & Community

Contributions make the security open-source community thrive!

- Found a bug or missing field mapping? [Open an Issue](https://github.com).
- Want to discuss OCSF mappings? Join the **OCSF Community Slack** (`#community-projects`).

## License

Distributed under the **Apache 2.0 License**. See `LICENSE` for more information.
