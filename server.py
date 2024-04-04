
import sys
import os
import warnings
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse
import math
import Physics
import phylib

warnings.filterwarnings("ignore", category=DeprecationWarning)
import http.server
import socketserver
import os
import urllib.parse as urlparse
import json

from Physics import Table, RollingBall, StillBall, Coordinate, Database

# Set up a global variable to store the current game state
game_state = None
db = Database()

class MyHttpRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        global game_state

        parsed_path = urlparse.urlparse(self.path)
        query_params = urlparse.parse_qs(parsed_path.query)

        if parsed_path.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()

            with open('index.html', 'rb') as f:
                self.wfile.write(f.read())
        elif parsed_path.path == '/game':
            player_name = query_params.get('playerName', ['Anonymous'])[0]
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()

            with open('index.html', 'rb') as f:
                content = f.read().decode('utf-8').replace('{{ playerName }}', player_name)
                self.wfile.write(content.encode('utf-8'))
        elif parsed_path.path == '/get_svg':
            game_name = query_params.get('gameName', [None])[0]
            player_name = query_params.get('playerName', [None])[0]

            if game_name is not None and player_name is not None:
                game_state = db.readTable(0)
            else:
                self.send_response(400)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'error': 'Invalid game name or player name'}).encode('utf-8'))
                return

            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()

            svg = game_state.svg()
            self.wfile.write(json.dumps({'svg': svg}).encode('utf-8'))
        else:
            super().do_GET()

    def do_POST(self):
        global game_state

        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        data = json.loads(post_data.decode('utf-8'))

        xvel = data['xvel']
        yvel = data['yvel']

        if math.sqrt(xvel**2 + yvel**2) <= 10000:
            shot_id = game_state.shoot(data['gameName'], data['playerName'], game_state, xvel, yvel)
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'shot_id': shot_id}).encode('utf-8'))
        else:
            self.send_response(400)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'error': 'Cue ball velocity exceeds maximum allowed'}).encode('utf-8'))

# Create an HTTP server
PORT = 54725
Handler = MyHttpRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print("Server running at port", PORT)
    httpd.serve_forever()
