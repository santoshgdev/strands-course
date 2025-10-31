import logging
from langfuse import Langfuse

def setup_logger():
    # Enables Strands debug log level
    logging.getLogger("strands").setLevel(logging.DEBUG) # or logging.INFO

    # Sets the logging format and streams logs to stderr
    logging.basicConfig(
        format="%(levelname)s | %(name)s | %(message)s",
        handlers=[logging.StreamHandler()]
    )

def setup_langfuse():
    langfuse = Langfuse(
        public_key=os.environ["LANGFUSE_PUBLIC_KEY"],

    )