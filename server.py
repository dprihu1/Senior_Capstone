#!/usr/bin/env python3
"""
Simple HTTP server for hosting the anniversary video.
Configuration is loaded from environment variables or .env file.

Usage:
    python3 server.py
    
Environment Variables:
    SERVER_HOST - Host to bind to (default: 0.0.0.0)
    SERVER_PORT - Port to listen on (default: 8080)
    LOG_FILE    - Path to visitor log file (default: visitors.log)
"""

import http.server
import socketserver
import os
from datetime import datetime
from dotenv import load_dotenv

# Change to the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(SCRIPT_DIR)

# Load environment variables from .env file
load_dotenv(os.path.join(SCRIPT_DIR, '.env'))

# Configuration from environment
HOST = os.getenv('SERVER_HOST', '0.0.0.0')
PORT = int(os.getenv('SERVER_PORT', '8080'))
LOG_FILE = os.getenv('LOG_FILE', os.path.join(SCRIPT_DIR, 'visitors.log'))

class VideoHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom handler with proper MIME types for video files and visitor logging."""
    
    extensions_map = {
        '': 'application/octet-stream',
        '.html': 'text/html',
        '.css': 'text/css',
        '.js': 'application/javascript',
        '.json': 'application/json',
        '.png': 'image/png',
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.gif': 'image/gif',
        '.svg': 'image/svg+xml',
        '.mp4': 'video/mp4',
        '.webm': 'video/webm',
        '.ogg': 'video/ogg',
        '.mp3': 'audio/mpeg',
        '.wav': 'audio/wav',
        '.ico': 'image/x-icon',
    }

    def do_GET(self):
        # Log page visits (only HTML pages, not assets)
        if self.path == '/' or self.path == '/index.html':
            self.log_visitor()
        return super().do_GET()
    
    def log_visitor(self):
        """Log visitor info to file."""
        try:
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            ip = self.client_address[0]
            user_agent = self.headers.get('User-Agent', 'Unknown')
            referer = self.headers.get('Referer', 'Direct')
            
            log_entry = f"{timestamp} | IP: {ip} | Referer: {referer} | UA: {user_agent}\n"
            
            with open(LOG_FILE, 'a') as f:
                f.write(log_entry)
            
            print(f"📊 Visitor: {ip} at {timestamp}")
        except Exception as e:
            print(f"Logging error: {e}")

    def end_headers(self):
        # Enable range requests for video seeking
        self.send_header('Accept-Ranges', 'bytes')
        super().end_headers()

# Use ThreadingTCPServer to handle multiple requests simultaneously
# This prevents the page from freezing while video loads
class ThreadedHTTPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True

with ThreadedHTTPServer((HOST, PORT), VideoHTTPRequestHandler) as httpd:
    # Determine display URLs based on host binding
    if HOST == '0.0.0.0':
        local_url = f"http://localhost:{PORT}"
        network_note = "Also accessible via your machine's IP address"
    else:
        local_url = f"http://{HOST}:{PORT}"
        network_note = f"Bound to {HOST} only"
    
    print(f"""
╔═══════════════════════════════════════════════════════════╗
║           Anniversary Video Server Started!               ║
╠═══════════════════════════════════════════════════════════╣
║                                                           ║
║   URL: {local_url:<49} ║
║   {network_note:<53} ║
║                                                           ║
║   Configuration loaded from .env file                     ║
║   Press Ctrl+C to stop the server                         ║
╚═══════════════════════════════════════════════════════════╝
""")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
