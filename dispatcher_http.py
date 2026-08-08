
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

def simple_page(title, links) -> str:
	page = pb.PageBuilder()

	page.html()
	page.header()
	page.title(contents=title)
	page.close_tags_upto('header')
	page.body()
	for ln in links:
		page.a(attrs={'href':ln[1]})
		page.h1(contents=ln[0])
		page.close_tags(1)

	return page.finish()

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

	def response_err_not_found(self):
		self.send_response(HTTPStatus.NOT_FOUND)
		self.end_headers()
		self.wfile.write('\n\n'.encode('UTF-8'))
		self.close_connection = True

	def response_ok_text_plain(self, body: str):
		self.send_response(HTTPStatus.OK)
		self.send_header("Content-Type", "text/plain")
		self.end_headers()
		self.wfile.write(body.encode('UTF-8'))
		self.wfile.write('\n\n'.encode('UTF-8'))
		self.close_connection = True

	def response_ok_text_html(self, body: str):
		self.send_response(HTTPStatus.OK)
		self.send_header("Content-Type", "text/html")
		self.end_headers()
		self.wfile.write(body.encode('UTF-8'))
		self.wfile.write('\n\n'.encode('UTF-8'))
		self.close_connection = True

	def do_GET(self):
		if debug['printRequest']:
			print('-'*80)
			reflex.prAttr(self)
			print('-'*80)

		if self.path == '/favicon.ico':
			self.response_err_not_found()
			return

		p = self.path.split("/")[1:]
		# print(f"PATH {p} {type(p)}")
		if len(p) == 1 and p[0] == '': # "/index.html"
			self.response_ok_text_html(
				simple_page("Pyghty Runtime Inspector", [
					('Modules', '/modules'),
					('Globals', '/globals'),
					('Debug', '/debug'),
					('Quit', '/quit'),
				])
			)
		elif self.path == '/debug':
			debug['printRequest'] = not debug['printRequest']
			self.response_ok_text_plain(f"DEBUG: {debug['printRequest']}")
		elif self.path == '/modules':
			self.response_ok_text_html(
				simple_page_with_table("MODULES", q.qryLoadedModules().sort())
			)
		elif self.path == '/globals':
			self.response_ok_text_plain(str(globals()))
		elif self.path == '/quit':
			self.response_ok_text_plain("SERVER SHUTDOWN!")
			self.server.shutdown()
		else:
			self.response_ok_text_plain(f"{self.command} {self.path}")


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
