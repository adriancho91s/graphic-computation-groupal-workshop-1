# Computer Graphics Partial 1 - Image Processing

This project implements the solutions for **Parcial 1 de Computación Gráfica** with image processing operations for grid combination and watermark fusion, following clean architecture principles.

## Project Overview

This workshop implements two specific image processing functions as required by the partial exam:

1. **Exercise 1**: Create a function that receives 4 images and returns a JPG image with all 4 images combined in a 2x2 grid, separated by colored frames
2. **Exercise 2**: Create a function that receives 2 images of different sizes and returns a JPG image with the fusion of the 2 images from the center of the larger image, with the larger image having a watermark effect

## Project Structure

```
groupal-workshop-1/
├── domain/                    # Business logic layer
│   ├── entities/             # Core entities (ImageInfo, Configuration classes)
│   └── use_cases/           # Business operations (GridCombiner, WatermarkFusion)
├── infrastructure/          # External dependencies
│   ├── adapters/           # Image processing and display adapters
│   └── repositories/       # File system operations
├── presentation/           # User interface layer
│   └── controllers/       # Main controller for the partial
├── images/                # Input images directory
├── results/              # Output images directory
├── create_sample_images.py  # Utility to create test images
├── main.py              # Application entry point
├── pyproject.toml      # Poetry configuration
└── README.md          # This file
```

## Features

### Exercise 1: 4-Image Grid Combination
- **Input**: 4 images (top-left.jpg, top-right.jpg, bottom-left.jpg, bottom-right.jpg)
- **Process**:
  - Standardizes image sizes to the minimum dimensions
  - Creates a 2x2 grid layout with configurable colored frames
  - Combines all images with consistent spacing
- **Output**: Single JPG image with the 4-image grid
- **Configurable**: Frame color, frame width, image positioning

### Exercise 2: Image Fusion with Watermark Effect
- **Input**: 2 images of different sizes
- **Process**:
  - Automatically determines which image is larger (by area)
  - Applies watermark effect to the larger image (reduces brightness and contrast)
  - Centers the smaller image on top of the watermarked base
  - Handles automatic resizing if images don't fit
- **Output**: Single JPG image with fused result
- **Configurable**: Watermark opacity, brightness factor, contrast factor

### Required Subroutine
- **Display Function**: Shows results on screen as specified in the partial requirements
- **Automatic Execution**: Runs both exercises and displays results
- **File Management**: Saves results to the `results/` directory

## Installation

### Prerequisites
- Python 3.11 or higher
- Poetry (for dependency management)

### Setup
1. Clone or navigate to the project directory:
   ```bash
   cd groupal-workshop-1
   ```

2. Install dependencies using Poetry:
   ```bash
   poetry install
   ```

3. Activate the virtual environment:
   ```bash
   poetry shell
   ```

## Usage

### Running the Workshop
Execute the main program:
```bash
poetry run python main.py
```

### Menu Options
- **Option 1**: Run Exercise 1 (Basic Geometric Transformations)
- **Option 2**: Run Exercise 2 (Matrix Operations and Transformations)  
- **Option 3**: Run Exercise 3 (3D Transformations and Projections)
- **Option 4**: Run all exercises sequentially
- **Option 0**: Exit the program

### Running Individual Exercises
You can also run individual exercises directly:
```bash
# Exercise 1
poetry run python -c "from presentation.controllers.exercise_1 import Exercise1Controller; Exercise1Controller().run_basic_transformations()"

# Exercise 2
poetry run python -c "from presentation.controllers.exercise_2 import Exercise2Controller; Exercise2Controller().run_matrix_operations()"

# Exercise 3  
poetry run python -c "from presentation.controllers.exercise_3 import Exercise3Controller; Exercise3Controller().run_3d_transformations()"
```

## Testing

Run the test suite:
```bash
poetry run pytest
```

Run tests with coverage:
```bash
poetry run pytest --cov=domain --cov=infrastructure --cov=presentation
```

## Development

### Code Quality Tools
Format code:
```bash
poetry run black .
```

Lint code:
```bash
poetry run flake8
```

Type checking:
```bash
poetry run mypy .
```

## Key Concepts Demonstrated

### Mathematical Foundations
- **Homogeneous Coordinates**: Using 3x3 matrices for 2D transformations and 4x4 for 3D
- **Matrix Multiplication**: Non-commutative nature of transformation composition
- **Determinants**: Understanding area/volume preservation properties
- **Inverse Matrices**: Undoing transformations

### Computer Graphics Principles
- **Transformation Pipeline**: Sequential application of transformations
- **Coordinate Systems**: World, view, and projection coordinates
- **Projections**: Converting 3D scenes to 2D display
- **Viewing**: Camera positioning and orientation

### Software Architecture
- **Clean Architecture**: Domain-driven design with clear layer separation
- **Dependency Inversion**: Infrastructure depends on domain, not vice versa
- **Single Responsibility**: Each class has one clear purpose
- **Open/Closed Principle**: Easy to extend with new transformations

## Educational Value

This workshop teaches:
1. **Mathematical rigor** in implementing geometric transformations
2. **Software engineering best practices** through clean architecture
3. **Computer graphics fundamentals** with hands-on examples
4. **Linear algebra applications** in practical scenarios
5. **Visualization techniques** for understanding abstract concepts

## Dependencies

- **numpy**: Mathematical operations and matrix calculations
- **matplotlib**: 2D and 3D plotting and visualization
- **pytest**: Unit testing framework
- **black**: Code formatting
- **flake8**: Code linting  
- **mypy**: Static type checking

## Output Examples

Each exercise provides:
- **Console output** with detailed explanations and matrix displays
- **Interactive visualizations** showing transformation effects
- **Mathematical verification** of transformation properties
- **Step-by-step breakdowns** of complex operations

## Contributing

To extend this workshop:
1. Add new transformation types in `domain/entities/transformation.py`
2. Implement corresponding use cases in `domain/use_cases/`
3. Create visualization adapters in `infrastructure/adapters/`
4. Build new exercise controllers in `presentation/controllers/`
5. Add comprehensive tests in `tests/`

## License

This educational project is provided as-is for learning purposes.