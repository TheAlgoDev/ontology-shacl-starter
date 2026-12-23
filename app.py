from pathlib import Path

from mcp.server.mcpserver import MCPServer
from pyshacl import validate
from rdflib import Graph, Namespace, RDF

ROOT = Path(__file__).resolve().parent
EX = Namespace("https://example.org/")
server = MCPServer("Pump validation")


def check(graph):
    if not any(graph.subjects(RDF.type, EX.Pump)):
        raise ValueError("Expected at least one pump")
    shapes = Graph().parse(ROOT / "shapes.ttl")
    return validate(graph, shacl_graph=shapes)[0]


@server.tool()
def validate_sample() -> bool:
    """Check the bundled pump graph against its site constraint."""
    return check(Graph().parse(ROOT / "assets.ttl"))


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["--serve"]:
        server.run(transport="stdio")
    elif sys.argv[1:]:
        raise SystemExit("Usage: python app.py [--serve]")
    elif not validate_sample():
        raise SystemExit("Pump validation failed")
    else:
        print("Pump validation passed")
