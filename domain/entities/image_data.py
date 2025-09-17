"""
Domain entities for image processing operations.
Contains the core business objects for the image processing partial.
"""

from typing import Tuple, Optional
from dataclasses import dataclass
from pathlib import Path


@dataclass
class ImageInfo:
    """Represents basic information about an image."""

    path: Path
    width: int
    height: int
    format: str

    @property
    def size(self) -> Tuple[int, int]:
        """Returns the image size as a tuple (width, height)."""
        return (self.width, self.height)

    @property
    def area(self) -> int:
        """Returns the total area of the image in pixels."""
        return self.width * self.height


@dataclass
class GridConfiguration:
    """Configuration for 4-image grid combination."""

    frame_color: Tuple[int, int, int]
    frame_width: int = 10
    target_size: Optional[Tuple[int, int]] = None

    def __post_init__(self):
        """Validate configuration parameters."""
        if not (
            0 <= self.frame_color[0] <= 255
            and 0 <= self.frame_color[1] <= 255
            and 0 <= self.frame_color[2] <= 255
        ):
            raise ValueError("Frame color values must be between 0 and 255")

        if self.frame_width < 0:
            raise ValueError("Frame width must be non-negative")


@dataclass
class WatermarkConfiguration:
    """Configuration for watermark fusion operation."""

    opacity: float = 0.3
    brightness_factor: float = 0.7
    contrast_factor: float = 0.8
    center_position: bool = True
    margin: int = 10

    def __post_init__(self):
        """Validate configuration parameters."""
        if not (0.0 <= self.opacity <= 1.0):
            raise ValueError("Opacity must be between 0.0 and 1.0")

        if self.brightness_factor < 0:
            raise ValueError("Brightness factor must be non-negative")

        if self.contrast_factor < 0:
            raise ValueError("Contrast factor must be non-negative")

        if self.margin < 0:
            raise ValueError("Margin must be non-negative")


@dataclass
class ProcessingResult:
    """Represents the result of an image processing operation."""

    success: bool
    output_path: Optional[Path] = None
    error_message: Optional[str] = None
    processing_time: Optional[float] = None

    @classmethod
    def success_result(
        cls, output_path: Path, processing_time: float = None
    ) -> "ProcessingResult":
        """Creates a successful processing result."""
        return cls(
            success=True, output_path=output_path, processing_time=processing_time
        )

    @classmethod
    def error_result(cls, error_message: str) -> "ProcessingResult":
        """Creates an error processing result."""
        return cls(success=False, error_message=error_message)
