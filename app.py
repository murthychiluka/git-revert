from http.server import SimpleHTTPRequestHandler, HTTPServer

# Define server details
host = "localhost"
port = 8000

# Create server
server = HTTPServer((host, port), SimpleHTTPRequestHandler)

print(f"Server running at http://{host}:{port}")
print("Murthy")
# Start server
server.serve_forever()
