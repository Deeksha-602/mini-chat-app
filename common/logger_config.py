import logging
import os
from common.config import DEBUG

def setup_logger(name : str, log_file : str):
    
    # create logger object and return 
    logger = logging.getLogger(name)
    
    # Prevent duplicate logs
    if logger.hasHandlers():
        logger.handlers.clear()
    
    # Set logging level
    level = logging.DEBUG if DEBUG else logging.INFO
    logger.setLevel(level)
    
    # Create logs directory if not exists
    os.makedirs("logs", exist_ok = True)
    
    # Create file handler
    file_handler = logging.FileHandler(f"logs/{log_file}")
    file_handler.setLevel(level)
    
    # Create console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    
    # Define log format
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    #Attach handlers
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger