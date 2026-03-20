import os

# Auto-detected project root (directory containing this src/ folder)
ROOT_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Set this to your actual data directory, or use DATA_ROOT_PATH env variable
DATA_ROOT_PATH = os.environ.get("STATEDELTA_DATA_PATH", "path_to_data")