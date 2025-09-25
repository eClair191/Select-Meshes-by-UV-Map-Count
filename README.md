# Select Meshes by UV Map Count

A Blender addon to quickly select mesh objects based on their number of UV maps.

## Features

- **UV Map Filtering**: Select all meshes with a specified number of UV maps or fewer
- **Smart Filtering**: Automatically skips non-mesh objects and linked/library objects
- **Flexible Threshold**: Set any UV map count threshold (0-8)
- **Detailed Console Output**: See all selected objects with their UV map counts
- **Safe Selection**: Only affects local mesh objects, preserving linked assets

## Installation

1. Download `select_meshes_by_uv_count.py`
2. Open Blender
3. Go to `Edit` → `Preferences` → `Add-ons`
4. Click `Install...` button
5. Select the downloaded `.py` file
6. Enable the checkbox next to "Select Meshes by UV Map Count"

## Usage

### Method 1: F3 Search Menu
1. Press `F3` to open the search menu
2. Type "Select Meshes by UV Map Count"
3. Press Enter

### Method 2: Select Menu
1. In Object Mode, go to the top menu bar
2. Click `Select` → `Select Meshes by UV Map Count`

### Dialog Options

- **UV Map Threshold**: Enter the maximum number of UV maps (default: 1)
  - Objects with this many UV maps **or fewer** will be selected
  - Range: 0-8

## How It Works

The addon:

1. **Scans all objects** in the current blend file
2. **Filters mesh objects** only (skips cameras, lights, empties, etc.)
3. **Checks UV map count** for each mesh
4. **Selects meshes** with UV map count <= threshold
5. **Skips linked objects** to protect library assets

## Use Cases

- Finding meshes missing UV maps (threshold = 0)
- Identifying objects with only one UV channel (threshold = 1)
- Quality control for game asset pipelines
- Preparing meshes for UV unwrapping
- Cleaning up scenes before export

## Console Output

The addon provides detailed terminal output:
```
======================================================================
Select Meshes by UV Map Count
Threshold: <= 1 UV map(s)
======================================================================
Selected 3 mesh object(s):
  • Cube (UV maps: 0)
  • Sphere.001 (UV maps: 1)
  • Cylinder (UV maps: 0)

Skipped 2 linked/library-override object(s):
  • LinkedAsset.001
  • LinkedAsset.002

Skipped 5 non-mesh object(s)
======================================================================
```

## Requirements

- Blender 4.5.0 or higher
- Works only with mesh objects

**Development Note:** This addon was developed with the assistance of AI.

