"""
Infrastructure repository for image file operations.
Handles file system interactions and image metadata retrieval.
"""

from PIL import Image
from pathlib import Path
from typing import Optional

from domain.entities.image_data import ImageInfo


class FileSystemImageRepository:
    """
    Repository for image file operations using the file system.
    Provides access to image files and their metadata.
    """

    def exists(self, image_path: Path) -> bool:
        """
        Check if an image file exists.

        Args:
            image_path: Path to the image file

        Returns:
            bool: True if the file exists and is accessible
        """
        return image_path.exists() and image_path.is_file()

    def get_image_info(self, image_path: Path) -> Optional[ImageInfo]:
        """
        Get basic information about an image file.

        Args:
            image_path: Path to the image file

        Returns:
            ImageInfo: Basic image information, or None if error
        """
        try:
            with Image.open(image_path) as img:
                return ImageInfo(
                    path=image_path,
                    width=img.width,
                    height=img.height,
                    format=img.format or "UNKNOWN",
                )
        except Exception as e:
            print(f"Error getting image info for {image_path}: {e}")
            return None

    def save_image(
        self,
        image: Image.Image,
        output_path: Path,
        format: str = "JPEG",
        quality: int = 95,
    ) -> bool:
        """
        Save an image to the file system.

        Args:
            image: PIL Image object to save
            output_path: Path where to save the image
            format: Image format (JPEG, PNG, etc.)
            quality: Quality for JPEG images (1-100)

        Returns:
            bool: True if successfully saved, False otherwise
        """
        try:
            # Ensure output directory exists
            output_path.parent.mkdir(parents=True, exist_ok=True)

            # Save the image
            if format.upper() == "JPEG":
                image.save(output_path, format, quality=quality)
            else:
                image.save(output_path, format)

            return True
        except Exception as e:
            print(f"Error saving image to {output_path}: {e}")
            return False

    def list_images_in_directory(self, directory_path: Path) -> list[Path]:
        """
        List all image files in a directory.

        Args:
            directory_path: Path to the directory to search

        Returns:
            list[Path]: List of image file paths
        """
        if not directory_path.exists() or not directory_path.is_dir():
            return []

        image_extensions = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff"}
        image_files = []

        for file_path in directory_path.iterdir():
            if file_path.is_file() and file_path.suffix.lower() in image_extensions:
                image_files.append(file_path)

        return sorted(image_files)
