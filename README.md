# cidr-overlap-audit

Created and owned by Shoukhin.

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
