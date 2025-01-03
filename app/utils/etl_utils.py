""
ETL utility functions and helpers.

This module provides utility functions that are commonly used in ETL processes.
"""

import hashlib
import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Type, TypeVar, Union

import pandas as pd
from pydantic import BaseModel

T = TypeVar('T', bound=BaseModel)

def generate_etl_id(name: str, prefix: str = "etl") -> str:
    """Generate a unique ID for an ETL process.
    
    Args:
        name: Name of the ETL process
        prefix: Optional prefix for the ID
        
    Returns:
        A unique ID string
    """
    timestamp = datetime.utcnow().isoformat()
    hash_input = f"{name}_{timestamp}".encode()
    hash_digest = hashlib.md5(hash_input).hexdigest()
    return f"{prefix}_{hash_digest[:8]}"

def load_json_file(file_path: Union[str, Path]) -> Dict[str, Any]:
    """Load data from a JSON file.
    
    Args:
        file_path: Path to the JSON file
        
    Returns:
        Dictionary containing the parsed JSON data
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json_file(data: Any, file_path: Union[str, Path], **kwargs) -> None:
    """Save data to a JSON file.
    
    Args:
        data: Data to save (must be JSON-serializable)
        file_path: Path where to save the JSON file
        **kwargs: Additional arguments to pass to json.dump()
    """
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2, **kwargs)

def dataframe_to_dicts(df: pd.DataFrame) -> List[Dict[str, Any]]:
    """Convert a pandas DataFrame to a list of dictionaries.
    
    Args:
        df: Input DataFrame
        
    Returns:
        List of dictionaries, one per row in the DataFrame
    """
    return df.to_dict('records')

def dicts_to_dataframe(data: List[Dict[str, Any]]) -> pd.DataFrame:
    """Convert a list of dictionaries to a pandas DataFrame.
    
    Args:
        data: List of dictionaries to convert
        
    Returns:
        A pandas DataFrame
    """
    return pd.DataFrame(data)

def validate_data_against_model(
    data: Dict[str, Any], 
    model_class: Type[T]
) -> T:
    """Validate data against a Pydantic model.
    
    Args:
        data: Data to validate
        model_class: Pydantic model class to validate against
        
    Returns:
        An instance of the model class if validation succeeds
        
    Raises:
        pydantic.ValidationError: If validation fails
    """
    return model_class(**data)

def chunk_list(lst: List[Any], chunk_size: int) -> List[List[Any]]:
    """Split a list into chunks of a specified size.
    
    Args:
        lst: List to split
        chunk_size: Maximum size of each chunk
        
    Returns:
        List of chunks (lists)
    """
    return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]

def format_timestamp(
    dt: Optional[datetime] = None, 
    format_str: str = "%Y-%m-%dT%H:%M:%S"
) -> str:
    """Format a datetime object as a string.
    
    Args:
        dt: Datetime object to format (defaults to current UTC time)
        format_str: Format string (defaults to ISO 8601)
        
    Returns:
        Formatted date string
    """
    if dt is None:
        dt = datetime.utcnow()
    return dt.strftime(format_str)
