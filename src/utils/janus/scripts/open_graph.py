script = """
if (ConfiguredGraphFactory.getGraphNames().contains(\"%(name)s\")) {{
    g = ConfiguredGraphFactory.open(\"%(name)s\")
}} else {{
    g = ConfiguredGraphFactory.create(\"%(name)s\")
}}
null
"""
