""
CSV data extractor implementation.

This module provides a concrete implementation of an extractor for CSV files.
"""

import csv
import io
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

import aiofiles
import pandas as pd

from app.etl.base import ETLConfig, Extractor


class CSVExtractorConfig(ETLConfig):
    """Configuration for the CSV extractor."""
    
    file_path: str
    delimiter: str = ","
    encoding: str = "utf-8"
    has_header: bool = True
    chunk_size: int = 1000


class CSVExtractor(Extractor[List[Dict[str, Any]]]):
    ""
    Extracts data from CSV files.
    
    This extractor can handle both local files and file-like objects,
    and supports reading in chunks for memory efficiency.
    """
    
    def __init__(self, config: CSVExtractorConfig):
        """Initialize the CSV extractor with configuration."""
        super().__init__(config)
        self.config = config
        
    async def _read_file(self) -> str:
        """Read the file content asynchronously."""
        async with aiofiles.open(self.config.file_path, mode='r', 
                               encoding=self.config.encoding) as f:
            return await f.read()
    
    async def extract(self) -> List[Dict[str, Any]]:
        """
        Extract data from a CSV file.
        
        Returns:
            A list of dictionaries, where each dictionary represents a row in the CSV.
        """
        try:
            # Read the file content asynchronously
            content = await self._read_file()
            
            # Use StringIO to create a file-like object for pandas
            with io.StringIO(content) as f:
                # Read the CSV into a pandas DataFrame
                df = pd.read_csv(
                    f,
                    delimiter=self.config.delimiter,
                    header=0 if self.config.has_header else None,
                    chunksize=self.config.chunk_size
                )
                
                # If chunksize is specified, process in chunks
                if isinstance(df, pd.io.parsers.TextFileReader):
                    result = []
                    for chunk in df:
                        result.extend(chunk.to_dict('records'))
                    return result
                # Otherwise, process the whole DataFrame at once
                return df.to_dict('records')
                
        except FileNotFoundError as e:
            raise FileNotFoundError(
                f"CSV file not found: {self.config.file_path}"
            ) from e
        except Exception as e:
            raise Exception(
                f"Error extracting data from CSV file: {str(e)}"
            ) from e

    @classmethod
    def from_file(
        cls, 
        file_path: Union[str, Path],
        **kwargs
    ) -> 'CSVExtractor':
        """
        Create a CSVExtractor instance from a file path.
        
        Args:
            file_path: Path to the CSV file
            **kwargs: Additional configuration parameters
            
        Returns:
            An instance of CSVExtractor
        """
        config = CSVExtractorConfig(
            name=f"csv_extractor_{Path(file_path).stem}",
            description=f"Extract data from {file_path}",
            file_path=str(file_path),
            **kwargs
        )
        return cls(config)
