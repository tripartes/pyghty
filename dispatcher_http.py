import http.server
from http import HTTPStatus
import urllib.parse
import sys

import reflex

# debugging flags
debug = {
	'printRequest': False,
}

class prReq(http.server.BaseHTTPRequestHandler):
	def __init__(self, request, client_address, server):
		super().__init__(request, client_address, server)

	def do_GET(self):
		if debug['printRequest']:
			print('-'*80)
			reflex.prAttr(self)
			print('-'*80)

		if self.path == '/favicon.ico':
			self.send_response(HTTPStatus.NOT_FOUND)
			self.end_headers()
			self.wfile.write('\n\n'.encode('UTF-8'))
			self.close_connection = True
			return
		self.send_response(HTTPStatus.OK)
		self.send_header("Content-Type", "text/plain")
		self.end_headers()

		if self.path == '/debug':
			debug['printRequest'] = not debug['printRequest']
		elif self.path == '/modules':
			self.wfile.write(str(sys.modules).encode('UTF-8'))
		elif self.path == '/globals':
			self.wfile.write(str(globals()).encode('UTF-8'))
		elif self.path == '/quit':
			self.server.shutdown()
		else:
			self.wfile.write(f"{self.command} {self.path}".encode('UTF-8'))
		self.wfile.write('\n\n'.encode('UTF-8'))
		self.close_connection = True

class DispatcherHttp():
	def __init__(self, port):
		super().__init__()
		self.server = http.server.ThreadingHTTPServer(('127.0.0.1',port), prReq)

	def serve(self):
		self.server.serve_forever()

