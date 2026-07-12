import http.server
import sys

from dispatcher import Dispatcher, alias


class prReq(http.server.BaseHTTPRequestHandler):
	def do_GET(self):
		if self.path == '/favicon.ico':
			self.send_response(404)
			self.end_headers()
			self.wfile.write('\n\n'.encode('UTF-8'))
			self.close_connection = True
			return
		self.send_response(200)
		self.send_header("Content-Type", "text/plain")
		self.end_headers()

		if self.path == '/modules':
			self.wfile.write(str(sys.modules).encode('UTF-8'))
		elif self.path == '/globals':
			self.wfile.write(str(globals()).encode('UTF-8'))
		else:
			self.wfile.write(f"{self.command} {self.path}".encode('UTF-8'))
		self.wfile.write('\n\n'.encode('UTF-8'))
		self.close_connection = True

class DispatcherHttp(Dispatcher):
	def serve(self):
		self.server = http.server.HTTPServer(('127.0.0.1',8585), prReq)
		self.server.serve_forever()

