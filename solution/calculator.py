import collections
import math
from . import treap
from .parser import RESET, SLAT, SUAT, SLPT, SUPT, SWS, NEW_SAMPLES

class TrimmedAverageCalculator:
    """
    Maintains a moving window of samples and calculates the trimmed average
    based on the current configuration.
    """
    def __init__(self):
        self.window_size = 0
        self.n_abs_low = 0
        self.n_abs_high = 0
        self.n_prop_low = 0
        self.n_prop_high = 0
        self.sample_index = 0
        self.window_deque = collections.deque()
        self.treap_root = None
        
    def reset_window(self):
        """
        Clears the current window data. Called when configuration changes.
        """
        self.window_deque.clear()
        self.treap_root = None
        self.sample_index = 0
     
    def process_command(self, command, value):
        """
        Updates state or processes new samples based on the command.
        Returns a list of formatted strings to be printed.
        """
        results = []
        if command == RESET:
            self.reset_window()
        elif command == SLAT:
            if self.n_abs_low != value:
                self.n_abs_low = value
                self.reset_window()
        elif command == SUAT:
            if self.n_abs_high != value:
                self.n_abs_high = value
                self.reset_window()
        elif command == SLPT:
            if self.n_prop_low != value:
                self.n_prop_low = value
                self.reset_window()
        elif command == SUPT:
            if self.n_prop_high != value:
                self.n_prop_high = value
                self.reset_window()
        elif command == SWS:
            if self.window_size != value:
                self.window_size = value
                self.reset_window()
        elif command == NEW_SAMPLES:
            new_samples_list = value
            if self.window_size <= 0:
                return results
            for sample_val in new_samples_list:
                self.sample_index += 1
                unique_id = self.sample_index
                self.window_deque.append((sample_val, unique_id))
                self.treap_root = treap.insert(self.treap_root, sample_val, unique_id)
                if len(self.window_deque) > self.window_size:
                    old_val, old_uid = self.window_deque.popleft()
                    self.treap_root = treap.remove(self.treap_root, old_val, old_uid)
                if len(self.window_deque) == self.window_size:
                    formatted_avg = self._compute_trimmed_average()
                    results.append(f"{self.sample_index:>7}: {formatted_avg}")
        return results

    def _compute_trimmed_average(self):
        """
        Calculates the trimmed average for the current full window.
        """
        trim_prop_low_count = math.ceil(self.n_prop_low * self.window_size / 100)
        k_drop_low = max(self.n_abs_low, trim_prop_low_count)
        trim_prop_high_count = math.ceil(self.n_prop_high * self.window_size / 100)
        l_drop_high = max(self.n_abs_high, trim_prop_high_count)
        remaining_count = self.window_size - k_drop_low - l_drop_high
        if remaining_count <= 0:
            return "NaN"
        total_sum = treap.query_trimmed_sum(self.treap_root, k_drop_low, l_drop_high)
        average = total_sum / remaining_count
        return f"{average:.3f}"
