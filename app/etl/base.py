"""
Base classes and interfaces for the ETL pipeline.

This module defines the abstract base classes that all ETL components should implement.
"""
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional, TypeVar, Generic
from pydantic import BaseModel

# Define generic type variables for input and output data
T = TypeVar('T')
R = TypeVar('R')

class ETLConfig(BaseModel):
    """Base configuration class for ETL components."""
    name: str
    description: Optional[str] = None
    enabled: bool = True

class ETLComponent(ABC, Generic[T, R]):
    """Abstract base class for all ETL components."""
    
    def __init__(self, config: ETLConfig):
        """Initialize the ETL component with configuration."""
        self.config = config
    
    @abstractmethod
    async def process(self, data: T) -> R:
        """Process the input data and return the result.
        
        Args:
            data: The input data to process
            
        Returns:
            The processed output data
        """
        pass

class Extractor(ETLComponent[None, T], ABC):
    """Abstract base class for data extractors."""
    
    @abstractmethod
    async def extract(self) -> T:
        """Extract data from a source.
        
        Returns:
            The extracted data
        """
        pass
    
    async def process(self, _: None = None) -> T:
        """Process method that delegates to extract()."""
        return await self.extract()

class Transformer(ETLComponent[T, R], ABC):
    """Abstract base class for data transformers."""
    
    @abstractmethod
    async def transform(self, data: T) -> R:
        """Transform the input data.
        
        Args:
            data: The input data to transform
            
        Returns:
            The transformed data
        """
        pass
    
    async def process(self, data: T) -> R:
        """Process method that delegates to transform()."""
        return await self.transform(data)

class Loader(ETLComponent[T, None], ABC):
    """Abstract base class for data loaders."""
    
    @abstractmethod
    async def load(self, data: T) -> None:
        """Load the data to a destination.
        
        Args:
            data: The data to load
        """
        pass
    
    async def process(self, data: T) -> None:
        """Process method that delegates to load()."""
        await self.load(data)
