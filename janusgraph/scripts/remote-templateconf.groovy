map = new HashMap();
map.put("storage.backend", "cql");
map.put("storage.hostname", "localhost");
ConfiguredGraphFactory.createTemplateConfiguration(new MapConfiguration(map));
