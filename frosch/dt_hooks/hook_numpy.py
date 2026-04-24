"""

    frosch - Better runtime errors

    Patrick Haller
    patrickhaller40@googlemail.com

    License MIT

"""
import numpy as np


def display_np_array(np_array) -> str:
    """Display function for np.array"""
    pass


hooks = {np.array: display_np_array, np.ndarray: display_np_array}
