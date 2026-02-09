from flask import Flask, render_template, request
from flask_cors import CORS
from backend.database.db import initialize_database
from backend.controllers import guest_controller, room_controller
from backend.controllers import booking_controller as booking_cntroller
from backend.utils import request_parser

app = Flask(__name__, template_folder='frontend/pages', static_folder='frontend', static_url_path='')

# Enable CORS for all routes
CORS(app)

# Serve frontend pages at common root paths to avoid 404s for /rooms.html, /bookings.html, etc.
@app.route('/')
def serve_root_index():
    return app.send_static_file('index.html')

@app.route('/index.html')
def serve_index_html():
    return app.send_static_file('index.html')

@app.route('/guests.html')
@app.route('/guests')
def serve_guests():
    return app.send_static_file('pages/guests.html')

@app.route('/rooms.html')
@app.route('/rooms')
def serve_rooms():
    return app.send_static_file('pages/rooms.html')

@app.route('/bookings.html')
@app.route('/bookings')
def serve_bookings():
    return app.send_static_file('pages/bookings.html')

# Initialize database
initialize_database()

# ==================== GUEST ROUTES ====================
@app.route('/api/guests', methods=['POST'])
def create_guest():
    data = request_parser.extract_json()
    return guest_controller.create_guest(data)

@app.route('/api/guests', methods=['GET'])
def get_guests():
    return guest_controller.get_all_guests()

@app.route('/api/guests/<int:guest_id>', methods=['GET'])
def get_guest(guest_id):
    return guest_controller.get_guest(guest_id)

@app.route('/api/guests/<int:guest_id>', methods=['PUT'])
def update_guest(guest_id):
    data = request_parser.extract_json()
    return guest_controller.update_guest(guest_id, data)

@app.route('/api/guests/<int:guest_id>', methods=['DELETE'])
def delete_guest(guest_id):
    ```python
    from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
    import re
    import os
    import json
    from urllib.parse import unquote

    from backend.database.db import initialize_database
    from backend.controllers import guest_controller, room_controller
    from backend.controllers import booking_controller as booking_cntroller
    from backend.utils import response_builder
    from backend.utils.request_parser import extract_json


    FRONTEND_DIR = os.path.join(os.path.dirname(__file__), '..', '..', 'frontend')


    class SimpleHandler(BaseHTTPRequestHandler):
        def _set_headers(self, status=200, content_type='application/json'):
            self.send_response(status)
            self.send_header('Content-Type', content_type)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()

        def do_OPTIONS(self):
            self._set_headers(204)

        def _read_json(self):
            length = int(self.headers.get('Content-Length', 0))
            if length:
                raw = self.rfile.read(length)
                return extract_json(raw)
            return {}

        def _serve_static(self, rel_path):
            # Prevent path traversal
            rel_path = rel_path.lstrip('/')
            fs_path = os.path.join(FRONTEND_DIR, rel_path)
            if os.path.isdir(fs_path):
                fs_path = os.path.join(fs_path, 'index.html')
            if not os.path.exists(fs_path) or not os.path.isfile(fs_path):
                return False
            # Guess content type
            ext = os.path.splitext(fs_path)[1].lower()
            content_type = 'text/plain'
            if ext == '.html':
                content_type = 'text/html'
            elif ext == '.css':
                content_type = 'text/css'
            elif ext == '.js':
                content_type = 'application/javascript'
            elif ext in ('.png', '.jpg', '.jpeg', '.gif'):
                content_type = f'image/{ext.lstrip('.')}'

            with open(fs_path, 'rb') as f:
                data = f.read()
            self._set_headers(200, content_type)
            self.wfile.write(data)
            return True

        def do_GET(self):
            path = unquote(self.path)
            # Static assets
            if path == '/' or path == '/index.html':
                if self._serve_static('index.html'):
                    return
            if path.startswith('/css/') or path.startswith('/js/') or path.startswith('/pages/'):
                if self._serve_static(path.lstrip('/')):
                    return

            # API routes
            m = re.match(r'^/api/guests(?:/([0-9]+))?$', path)
            if m:
                guest_id = m.group(1)
                if guest_id:
                    payload, status = guest_controller.get_guest(int(guest_id))
                else:
                    payload, status = guest_controller.get_all_guests()
                self._set_headers(status)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return

            m = re.match(r'^/api/rooms(?:/([0-9]+))?$', path)
            if m:
                room_id = m.group(1)
                if room_id:
                    payload, status = room_controller.get_room(int(room_id))
                else:
                    payload, status = room_controller.get_all_rooms()
                self._set_headers(status)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return

            m = re.match(r'^/api/rooms/status/([^/]+)$', path)
            if m:
                status_str = m.group(1)
                payload, status_code = room_controller.get_rooms_by_status(status_str)
                self._set_headers(status_code)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return

            m = re.match(r'^/api/bookings(?:/([0-9]+))?$', path)
            if m:
                booking_id = m.group(1)
                if booking_id:
                    payload, status = booking_cntroller.get_booking(int(booking_id))
                else:
                    payload, status = booking_cntroller.get_all_bookings()
                self._set_headers(status)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return

            m = re.match(r'^/api/bookings/guest/([0-9]+)$', path)
            if m:
                guest_id = int(m.group(1))
                payload, status = booking_cntroller.get_bookings_by_guest(guest_id)
                self._set_headers(status)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return

            m = re.match(r'^/api/bookings/room/([0-9]+)$', path)
            if m:
                room_id = int(m.group(1))
                payload, status = booking_cntroller.get_bookings_by_room(room_id)
                self._set_headers(status)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return

            # Not found
            payload, status = response_builder.not_found('Endpoint not found')
            self._set_headers(status)
            self.wfile.write(response_builder.to_json_bytes(payload))

        def do_POST(self):
            path = unquote(self.path)
            data = self._read_json()
            if path == '/api/guests':
                payload, status = guest_controller.create_guest(data)
                self._set_headers(status)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return
            if path == '/api/rooms':
                payload, status = room_controller.create_room(data)
                self._set_headers(status)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return
            if path == '/api/bookings':
                payload, status = booking_cntroller.create_booking(data)
                self._set_headers(status)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return

            payload, status = response_builder.not_found('Endpoint not found')
            self._set_headers(status)
            self.wfile.write(response_builder.to_json_bytes(payload))

        def do_PUT(self):
            path = unquote(self.path)
            data = self._read_json()
            m = re.match(r'^/api/guests/([0-9]+)$', path)
            if m:
                guest_id = int(m.group(1))
                payload, status = guest_controller.update_guest(guest_id, data)
                self._set_headers(status)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return
            m = re.match(r'^/api/rooms/([0-9]+)$', path)
            if m:
                room_id = int(m.group(1))
                payload, status = room_controller.update_room(room_id, data)
                self._set_headers(status)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return
            m = re.match(r'^/api/bookings/([0-9]+)$', path)
            if m:
                booking_id = int(m.group(1))
                payload, status = booking_cntroller.update_booking(booking_id, data)
                self._set_headers(status)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return

            payload, status = response_builder.not_found('Endpoint not found')
            self._set_headers(status)
            self.wfile.write(response_builder.to_json_bytes(payload))

        def do_DELETE(self):
            path = unquote(self.path)
            m = re.match(r'^/api/guests/([0-9]+)$', path)
            if m:
                guest_id = int(m.group(1))
                payload, status = guest_controller.delete_guest(guest_id)
                self._set_headers(status)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return
            m = re.match(r'^/api/rooms/([0-9]+)$', path)
            if m:
                room_id = int(m.group(1))
                payload, status = room_controller.delete_room(room_id)
                self._set_headers(status)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return
            m = re.match(r'^/api/bookings/([0-9]+)$', path)
            if m:
                booking_id = int(m.group(1))
                payload, status = booking_cntroller.delete_booking(booking_id)
                self._set_headers(status)
                self.wfile.write(response_builder.to_json_bytes(payload))
                return

            payload, status = response_builder.not_found('Endpoint not found')
            self._set_headers(status)
            self.wfile.write(response_builder.to_json_bytes(payload))


    def run_server(host='0.0.0.0', port=8000):
        initialize_database()
        server = ThreadingHTTPServer((host, port), SimpleHandler)
        print(f"Serving HTTP on {host} port {port} (http://{host}:{port}/)")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print('\nShutting down server')
            server.server_close()


    if __name__ == '__main__':
        run_server()

    ```
