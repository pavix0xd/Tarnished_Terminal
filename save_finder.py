import os
import platform
from pathlib import Path
from typing import Optional

def find_elden_ring_save() -> Optional[Path]:
    """
    Searches for the Elden Ring save file.
    On Windows: Checks %APPDATA%/EldenRing
    On Mac/Linux: Checks common Wine/Proton prefixes (optional, but good to have).
    """
    system = platform.system()
    
    search_paths = []

    if system == "Windows":
        app_data = os.getenv('APPDATA')
        if app_data:
            search_paths.append(Path(app_data) / "EldenRing")
            
    elif system == "Darwin": # macOS
        # Common Wine/CrossOver paths could go here in the future
        # For now, we assume it's not natively installed
        home = Path.home()
        # Example: search_paths.append(home / "Library/Application Support/com.crossover/...")
        pass

    # Scan all potential paths
    for base_path in search_paths:
        if base_path.exists():
            save_files = list(base_path.rglob("ER0000.sl2"))
            if save_files:
                save_files.sort(key=lambda p: p.stat().st_mtime, reverse=True)
                return save_files[0]
    
    return None