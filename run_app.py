"""
CarBot Startup and Bootstrap Script
Owner: Arshid Ahmad Malik
"""

import os
import sys
import socket
import logging
import signal

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("CarBot-Runner")

# Load environment variables early
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


def is_port_in_use(port: int, host: str = '127.0.0.1') -> bool:
    """Test whether a given host and port are already occupied."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        try:
            s.bind((host, port))
            return False
        except OSError:
            return True


def models_exist() -> bool:
    models_dir = os.path.join(os.path.dirname(__file__), 'models')
    expected = ['engine_health_model.h5', 'chatbot_model.h5']
    return all(os.path.isfile(os.path.join(models_dir, name)) for name in expected)


def init_environment():
    """Ensure database and required directories exist before launch."""
    logger.info("Initializing CarBot environment and database...")
    try:
        import database
        database.init_db()
        logger.info("Database initialized successfully.")
    except Exception as e:
        logger.warning(f"Database pre-initialization note: {e}")


def handle_exit(sig, frame):
    logger.info("Shutdown signal received. CarBot stopped gracefully by user.")
    sys.exit(0)


def main():
    # Register graceful termination handlers
    signal.signal(signal.SIGINT, handle_exit)
    try:
        signal.signal(signal.SIGTERM, handle_exit)
    except (AttributeError, ValueError):
        pass

    logger.info("==================================================")
    logger.info("Starting CarBot - Smart Automotive Assistant")
    logger.info("Owner: Arshid Ahmad Malik")
    logger.info("==================================================")

    # Step 1: Initialize Database & Models Check
    init_environment()

    if models_exist():
        logger.info("Machine learning models verified in models/ directory.")
    else:
        logger.info("Model files not found. Heuristic inference engines will operate seamlessly.")

    # Step 2: Validate Port Availability
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '127.0.0.1')

    if is_port_in_use(port, host):
        logger.error(
            f"Port {port} on {host} is already in use by another process!\n"
            f"Please terminate the existing process or choose a different port via PORT environment variable.\n"
            f"On Windows PowerShell run: Get-NetTCPConnection -LocalPort {port} | Format-Table OwningProcess"
        )
        sys.exit(1)

    # Step 3: Launch Flask Server
    logger.info("CarBot active and listening:")
    logger.info(f" -> Homepage:              http://{host}:{port}/")
    logger.info(f" -> Performance Dashboard: http://{host}:{port}/performance")
    logger.info(f" -> Health Endpoint:       http://{host}:{port}/api/health")
    logger.info("Press CTRL+C to stop.")

    try:
        from app import app
        debug_mode = os.environ.get('FLASK_ENV') == 'development'
        # Run Flask server directly and block cleanly until interrupted
        app.run(host=host, port=port, debug=debug_mode, use_reloader=False, threaded=True)
    except KeyboardInterrupt:
        logger.info("CarBot stopped by user.")
    except Exception as e:
        logger.error(f"Fatal server runtime exception: {e}", exc_info=True)
        sys.exit(1)

    logger.info("CarBot shutdown complete.")


if __name__ == "__main__":
    main()