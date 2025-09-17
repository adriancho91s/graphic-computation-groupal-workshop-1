"""
Infrastructure adapter for image processing using Pillow (PIL).
Implements the technical details of image manipulation.
"""

from PIL import Image, ImageEnhance
from typing import List, Tuple
from pathlib import Path

from domain.entities.image_data import WatermarkConfiguration


class PillowImageProcessor:
    """
    Adapter for image processing using Pillow library.
    Handles the technical implementation of the image operations.
    """

    def combine_images_in_grid(
        self,
        image_paths: List[Path],
        grid_size: Tuple[int, int],
        image_size: Tuple[int, int],
        frame_color: Tuple[int, int, int],
        frame_width: int,
        output_size: Tuple[int, int],
        output_path: Path,
    ) -> bool:
        """
        Combines images in a grid layout with frames.

        This implements the technical details for Exercise 1:
        Creating a 2x2 grid of images with colored frames.
        """
        try:
            # Load and resize all images
            images = []
            for path in image_paths:
                img = Image.open(path).convert("RGB")
                img = img.resize(image_size, Image.Resampling.LANCZOS)
                images.append(img)

            # Create the base canvas with frame color
            grid_canvas = Image.new("RGB", output_size, frame_color)

            # Calculate positions for each image in the 2x2 grid
            positions = self._calculate_grid_positions(
                grid_size, image_size, frame_width
            )

            # Paste each image at its calculated position
            for i, img in enumerate(images):
                if i < len(positions):
                    grid_canvas.paste(img, positions[i])

            # Save the result as JPG
            grid_canvas.save(output_path, "JPEG", quality=95)
            return True

        except Exception as e:
            print(f"Error in grid combination: {e}")
            return False

    def fuse_with_watermark(
        self,
        large_image_path: Path,
        small_image_path: Path,
        large_image_size: Tuple[int, int],
        small_image_size: Tuple[int, int],
        watermark_config: WatermarkConfiguration,
        output_path: Path,
    ) -> bool:
        """
        Fuses two images with watermark effect on the base image.

        This implements the technical details for Exercise 2:
        Overlaying a small image on a large image with watermark effect.
        """
        try:
            # Load images
            large_img = Image.open(large_image_path).convert("RGB")
            small_img = Image.open(small_image_path).convert("RGB")

            # Apply watermark effect to the large image
            watermarked_base = self._apply_watermark_effect(large_img, watermark_config)

            # Calculate center position for small image
            center_x = (large_img.width - small_img.width) // 2
            center_y = (large_img.height - small_img.height) // 2

            # Ensure small image fits, resize if necessary
            if center_x < 0 or center_y < 0:
                small_img = self._resize_to_fit(
                    small_img, large_img.size, watermark_config.margin
                )
                center_x = (large_img.width - small_img.width) // 2
                center_y = (large_img.height - small_img.height) // 2

            # Paste small image on watermarked base
            watermarked_base.paste(small_img, (center_x, center_y))

            # Save the result as JPG
            watermarked_base.save(output_path, "JPEG", quality=95)
            return True

        except Exception as e:
            print(f"Error in watermark fusion: {e}")
            return False

    def _calculate_grid_positions(
        self, grid_size: Tuple[int, int], image_size: Tuple[int, int], frame_width: int
    ) -> List[Tuple[int, int]]:
        """Calculate positions for images in the grid."""
        positions = []
        img_width, img_height = image_size
        cols, rows = grid_size

        for row in range(rows):
            for col in range(cols):
                x = frame_width + col * (img_width + frame_width)
                y = frame_width + row * (img_height + frame_width)
                positions.append((x, y))

        return positions

    def _apply_watermark_effect(
        self, image: Image.Image, config: WatermarkConfiguration
    ) -> Image.Image:
        """Apply watermark effect to make the image appear faded."""
        # Create a copy to avoid modifying the original
        watermarked = image.copy()

        # Apply a more subtle watermark effect as shown in PDF
        # Reduce brightness more significantly
        brightness_enhancer = ImageEnhance.Brightness(watermarked)
        watermarked = brightness_enhancer.enhance(0.4)  # More faded

        # Reduce contrast
        contrast_enhancer = ImageEnhance.Contrast(watermarked)
        watermarked = contrast_enhancer.enhance(0.6)  # Lower contrast

        # Add slight transparency effect by blending with white
        white_overlay = Image.new("RGB", watermarked.size, (255, 255, 255))
        watermarked = Image.blend(watermarked, white_overlay, 0.3)  # 30% white blend

        return watermarked

    def _resize_to_fit(
        self, image: Image.Image, container_size: Tuple[int, int], margin: int
    ) -> Image.Image:
        """Resize image to fit within container with specified margin."""
        max_width = container_size[0] - 2 * margin
        max_height = container_size[1] - 2 * margin

        # Calculate scaling ratio to maintain aspect ratio
        width_ratio = max_width / image.width
        height_ratio = max_height / image.height
        scale_ratio = min(width_ratio, height_ratio)

        new_width = int(image.width * scale_ratio)
        new_height = int(image.height * scale_ratio)

        return image.resize((new_width, new_height), Image.Resampling.LANCZOS)
