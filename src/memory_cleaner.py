"""Memory Cleaner Module

This module cleans temporary files and caches after test case execution.
Removes __pycache__ directories and .pytest_cache to free up disk space.
"""

import os
import shutil
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def clear_pycache_directories():
    """Remove __pycache__ directories from project.
    
    Walks through all directories and removes Python cache directories
    to clean up disk space after test runs.
    
    Returns:
        int: Number of __pycache__ directories removed.
    """
    cache_count = 0
    try:
        for root, dirs, files in os.walk('.'):
            if '__pycache__' in dirs:
                cache_path = os.path.join(root, '__pycache__')
                try:
                    shutil.rmtree(cache_path)
                    cache_count += 1
                    logger.debug(f"Removed: {cache_path}")
                except PermissionError:
                    logger.warning(f"Permission denied: {cache_path}")
                except Exception as e:
                    logger.error(f"Error removing {cache_path}: {e}")
        
        if cache_count > 0:
            logger.info(f"Memory cleared: {cache_count} __pycache__ directories removed.")
        else:
            logger.info("No __pycache__ directories found.")
        
        return cache_count
    except Exception as e:
        logger.error(f"Error during pycache cleanup: {e}")
        return 0


def clear_pytest_cache():
    """Remove pytest cache directory.
    
    Removes the .pytest_cache directory created by pytest during test runs.
    
    Returns:
        bool: True if cache was removed, False otherwise.
    """
    cache_path = '.pytest_cache'
    try:
        if os.path.exists(cache_path):
            shutil.rmtree(cache_path)
            logger.info("Memory cleared: .pytest_cache directory removed.")
            return True
        else:
            logger.debug(".pytest_cache not found.")
            return False
    except PermissionError:
        logger.warning(f"Permission denied: {cache_path}")
        return False
    except Exception as e:
        logger.error(f"Error removing {cache_path}: {e}")
        return False


def clear_trash_files():
    """Remove files from system trash (optional, Linux-only).
    
    Attempts to clear files from Linux system trash. Only executes on Linux.
    Requires appropriate permissions.
    
    Returns:
        int: Number of items removed from trash, 0 if not on Linux or on error.
    """
    import platform
    
    # Only attempt on Linux systems
    if platform.system() != 'Linux':
        logger.debug("Trash cleanup skipped: not on Linux system.")
        return 0
    
    trash_path = os.path.expanduser('~/.local/share/Trash/files')
    removed_count = 0
    
    try:
        if os.path.exists(trash_path):
            for item in os.listdir(trash_path):
                item_path = os.path.join(trash_path, item)
                try:
                    if os.path.isfile(item_path):
                        os.remove(item_path)
                    elif os.path.isdir(item_path):
                        shutil.rmtree(item_path)
                    removed_count += 1
                    logger.debug(f"Removed from trash: {item}")
                except PermissionError:
                    logger.warning(f"Permission denied: {item_path}")
                except Exception as e:
                    logger.error(f"Error removing {item_path}: {e}")
            
            if removed_count > 0:
                logger.info(f"Memory cleared: {removed_count} trash items removed.")
            else:
                logger.info("No trash items found.")
        else:
            logger.debug("Trash directory not found.")
    except Exception as e:
        logger.error(f"Error during trash cleanup: {e}")
    
    return removed_count


def clear_memory(clean_trash=False):
    """Clear all temporary files and caches.
    
    Main function that orchestrates cleanup of __pycache__, pytest cache,
    and optionally trash files.
    
    Args:
        clean_trash (bool): Whether to also clean system trash (default: False)
        
    Returns:
        dict: Summary of cleanup operations with counts.
    """
    logger.info("Starting memory cleanup...")
    
    results = {
        'pycache_removed': clear_pycache_directories(),
        'pytest_cache_removed': clear_pytest_cache(),
        'trash_removed': clear_trash_files() if clean_trash else 0,
    }
    
    total_items = sum(results.values())
    logger.info(f"Cleanup complete. Total items removed: {total_items}")
    
    return results


def clean():
    """Entry point for memory cleaner script.
    
    Can be run as: python memory_cleaner.py [--trash]
    """
    import sys
    
    clean_trash = '--trash' in sys.argv or '-t' in sys.argv
    
    try:
        results = clear_memory(clean_trash=clean_trash)
        print("\n✅ Memory cleanup completed successfully!")
        print(f"  - __pycache__ directories removed: {results['pycache_removed']}")
        print(f"  - .pytest_cache removed: {'Yes' if results['pytest_cache_removed'] else 'No'}")
        if clean_trash:
            print(f"  - Trash items removed: {results['trash_removed']}")
    except Exception as e:
        logger.error(f"Fatal error during cleanup: {e}")
        print(f"\n❌ Memory cleanup failed: {e}")
        sys.exit(1)


