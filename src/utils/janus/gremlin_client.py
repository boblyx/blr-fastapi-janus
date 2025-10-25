from gremlin_python.driver.driver_remote_connection import DriverRemoteConnection
from gremlin_python.process.anonymous_traversal import traversal
from gremlin_python.process.graph_traversal import __
from gremlin_python.process.traversal import T
from contextlib import closing
from gremlin_python.driver import serializer

from .scripts.health import script as script_health
from .scripts.template_config import script as script_template_config
from .scripts.open_graph import script as script_open_graph


GREMLIN_URL="ws://localhost:8182/gremlin"
message_serializer = serializer.GraphSONSerializersV3d0()


class GremlinClient:

    def __init__(self):
        from gremlin_python.driver import client
        self.client = client.Client(GREMLIN_URL, "g")
        pass
    
    def submit_script(self, script: str):
        res = self.client.submit(script).all()
        return res.result()

    def submit_script_async(self, script: str):
        res = self.client.submitAsync(script).result()
        return res

    def template_config(self):
        return self.submit_script(script_template_config)

    def health(self):
        return self.submit_script(script_health)

    def open_graph(self, name):
        actual_script = script_open_graph % {"name": name}
        self.submit_script(actual_script)
        conn = self.get_connection(name)
        g = traversal().withRemote(conn)
        return g

    def close(self):
        self.client.close()
        pass

    def get_connection(self, graph_id):
        return DriverRemoteConnection(GREMLIN_URL, f"{graph_id}_traversal", 
                                      message_serializer=message_serializer)

    def add_node(self, graph_id: str, label:str, props: dict):
        g = self.open_graph(graph_id)
        node = g.addV(label)
        for k, v in props.items():
            node = node.property(k, v)
        node = node.next()
        return node.id

    def node_from_id(self, graph_id, node_id):
        g = self.open_graph(graph_id)
        node = g.V(node_id).next()
        out = {
            "id": node.id
            ,"properties": {}
        }
        for prop in node.properties:
            out["properties"] = {prop.key: prop.value}
        return out
