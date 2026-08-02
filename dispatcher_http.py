
from __future__ import annotations

import http.server
from http import HTTPStatus

import reflex
import queries as q
import pagebuilder as pb

# debugging flags
debug = {
	'printRequest': False,
}

# page templates

def simple_page_with_table(title, table) -> str:
	page = pb.PageBuilder()

	page.html()
	page.header()
	page.title(contents=title)
	page.close_tags_upto('header')
	page.body()
	page.add(table.as_html())

	return page.finish()


class DispatcherHTTPRequestHandler(http.server.BaseHTTPRequestHandler):
	def __init__(self, request, client_address, server):
		super().__init__(request, client_address, server)

	def response_ok_text_plain(self):
		self.send_response(HTTPStatus.OK)
		self.send_header("Content-Type", "text/plain")
		self.end_headers()

	def response_ok_text_html(self):
		self.send_response(HTTPStatus.OK)
		self.send_header("Content-Type", "text/html")
		self.end_headers()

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

		p = self.path.split("/")[1:]
		print(f"PATH {p} {type(p)}")
		if len(p) == 0: # "/index.html"
			...
		if self.path == '/debug':
			self.response_ok_text_plain()
			debug['printRequest'] = not debug['printRequest']
		elif self.path == '/modules':
			self.response_ok_text_html()
			self.wfile.write(
				simple_page_with_table("MODULES", q.qryLoadedModules())
				.encode('UTF-8')
			)
		elif self.path == '/globals':
			self.response_ok_text_plain()
			self.wfile.write(str(globals()).encode('UTF-8'))
		elif self.path == '/quit':
			self.response_ok_text_plain()
			self.wfile.write("SERVER SHUTDOWN!".encode('UTF-8'))
			self.server.shutdown()
		else:
			self.response_ok_text_plain()
			self.wfile.write(f"{self.command} {self.path}".encode('UTF-8'))
		self.wfile.write('\n\n'.encode('UTF-8'))
		self.close_connection = True

class DispatcherHttp():
	def __init__(self, port):
		super().__init__()
		self.server = http.server.ThreadingHTTPServer(
			('127.0.0.1',port),
			DispatcherHTTPRequestHandler
		)

	def serve(self):
		self.server.serve_forever()

if __name__ == "__main__":
	d = DispatcherHttp(8585)
	d.serve()
