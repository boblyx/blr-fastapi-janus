script = """map = new HashMap()
map.put("storage.backend", "cql")
map.put("storage.hostname", "cassandra")
ConfiguredGraphFactory.createTemplateConfiguration(new MapConfiguration(map))

"""
