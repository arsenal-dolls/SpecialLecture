import unittest

from speciallecture.CSVPrinter import CSVPrinter


class TestCSVPrinter(unittest.TestCase):
    def test_row_count(self):
        printer = CSVPrinter("sample.csv")
        line = printer.read()
        self.assertEqual(3, len(line))
        
    def test_column_count(self):
        printer = CSVPrinter("sample.csv")
        line = printer.read()
        
        for row in line:
            self.assertEqual(4, len(row))
            
    def test_file_not_found(self):
        printer = CSVPrinter("sample2.csv")
        
        with self.assertRaises(FileNotFoundError):
            printer.read()