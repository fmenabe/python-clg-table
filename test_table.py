import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from clg.table import Cell, Header, Row, TextTable


class HeaderTest(unittest.TestCase):
    def flush(self, *rows):
        table = TextTable([], style='classic')
        table.extend(rows)
        out = io.StringIO()
        with patch('clg.table.term_width', return_value=80):
            with redirect_stdout(out):
                table.flush()
        return out.getvalue()

    def test_headers_in_a_row(self):
        output = self.flush(Row(Header('Name'), Header('Count')),
                            Row(Cell('test'), Cell(3)))
        self.assertIn('| Name | Count |', output)
        self.assertIn('| test | 3     |', output)

    def test_header_as_a_complete_row(self):
        output = self.flush(Header('Name', Cell('Count', width=8)),
                            Row(Cell('test'), Cell(3)))
        self.assertIn('| Name | Count  |', output)

    def test_header_cells_keep_their_formatting(self):
        output = self.flush(Header(Cell('A', width=6, halign='right')))
        self.assertIn('|    A |', output)

    def test_no_header(self):
        self.assertIn('| value |', self.flush(Row(Cell('value'))))
