# ontology-shacl-starter

Validate a pump's site assignment with SHACL. [The sample](assets.ttl) models a pump as a BFO material entity. [The shape](shapes.ttl) requires exactly one site IRI. The check also rejects graphs with no pumps.

A passing run prints `Pump validation passed`. Remove the site triple to exercise the failure path. The BFO link documents the class hierarchy without importing or reasoning over the full ontology.

Run `python app.py --serve` from an MCP client over stdio to expose `validate_sample`. The tool reads only the bundled files.

## Try the example

Use Python 3.12 in a fresh virtual environment from the repository root.

```sh
python -m pip install -r requirements.txt
python app.py
python -m unittest -v
```

## Related work

[schema-to-ontology](https://github.com/TheAlgoDev/schema-to-ontology) · [Thompson Axiomata LLC](https://thompsonaxiomata.com/)
