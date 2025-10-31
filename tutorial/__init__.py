from strands_course.utils.doppler_utils import doppler_map
from strands_course.utils.logger_utils import setup_logger


def init():
    doppler_map()
    setup_logger()