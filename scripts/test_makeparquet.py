"""Tests for converting a source CSV to Parquet."""

import tempfile
import unittest
from pathlib import Path

import pandas as pd
from pandas.testing import assert_frame_equal

import makeparquet


class MakeParquetTests(unittest.TestCase):
    def test_converts_to_requested_path_and_preserves_input(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            input_csv = root / "source.csv"
            output_parquet = root / "output" / "source.parquet"
            expected = pd.DataFrame({"id": [1, 2], "name": ["alpha", "bravo"]})
            expected.to_csv(input_csv, index=False)

            makeparquet.convert_csv_to_parquet(input_csv, output_parquet)

            assert_frame_equal(pd.read_parquet(output_parquet), expected)
            self.assertTrue(input_csv.is_file())

    def test_rejects_same_input_and_output_path(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            input_csv = Path(directory) / "source.csv"
            input_csv.write_text("id\n1\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "must be different files"):
                makeparquet.convert_csv_to_parquet(input_csv, input_csv)


if __name__ == "__main__":
    unittest.main()
