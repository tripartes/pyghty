from __future__ import annotations

import html
from rawhtmlbuilder import RawHtmlBuilder


class PageBuilder(RawHtmlBuilder):
	def __init__(self):
		super().__init__()

	def table_header(self, headers: list[any]) -> PageBuilder:
		"""Builds a basic table header."""

		if len(headers) == 0:
			return self
		self.thead()
		# add the whole row as a single item so it could be printed
		# on a single line when building the final HTML output
		header_row = RawHtmlBuilder()
		for cell in headers:
			header_row.th(contents = html.escape(str(cell)))
		self.tr(contents=header_row.build())
		self.close_tags_upto('thead')
		return self

	def table_row(self, row: list[any]) -> PageBuilder:
		"""Builds a single table row out of a list of cell values."""

		if len(row) == 0:
			return self
		# add the whole row as a single item so it could be printed
		# on a single line when building the final HTML output
		row_cells = RawHtmlBuilder()
		for cell in row:
			row_cells.td(contents = html.escape(str(cell)))
		self.tr(contents=row_cells.build())
		return self

	def simple_table(self, headers: list[any], rows: list[list[any]]) -> PageBuilder:
		"""Builds a simple table. Assumes headers and individual rows match in length."""

		self.table()
		self.table_header(headers)
		for row in rows:
			self.table_row(row)
		self.close_tags_upto('table')
		return self
