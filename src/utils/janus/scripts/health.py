script = """
try {
    g.V().limit(1).count().next()
} catch (Exception e) {
    System.err.println("JanusGraph health check failed: " + e.getMessage())
} finally {
    if (g != null) g.close()
}
"""
