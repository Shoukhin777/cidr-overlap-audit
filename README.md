# cidr-overlap-audit

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Find overlapping or duplicate IPv4 and IPv6 subnets before planning network routes.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | JSON array of named canonical CIDRs |
| Output | Duplicate and overlapping network findings |
| Limits | Offline only; names and prefixes from real inventories can be sensitive. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py routes.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Cidr #Ipv6 #Networking #Python #Routing #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Offline IPv4 and IPv6 network overlap validation for safe multi-site route planning.

## Usage (Python 3.10+)

```sh
python tool.py routes.json
python -m unittest -v
```

Example JSON input:

```json
[{"name":"site-a","cidr":"192.0.2.0/25"},{"name":"site-b","cidr":"192.0.2.64/26"}]
```

Input is a JSON array of objects with unique nonempty names and canonical CIDR strings. Reports duplicate or overlapping networks of the same IP version, including containment. Output names come from the input and may be sensitive; use documentation networks for public demonstrations. This is an offline planning tool, not a routing configuration tool.

## License
MIT. See LICENSE.
