try {
    // Connect to the Gremlin Server
    g = JanusGraphFactory.open('conf/janusgraph-cql-server.properties') // Or your specific config
    g.V().limit(1).count().next() // Perform a simple query
    // If the above succeeds, the health check passes
} catch (Exception e) {
    System.err.println("JanusGraph health check failed: " + e.getMessage())
    System.exit(0)
} finally {
    if (g != null) g.close()
}
