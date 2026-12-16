
"""
Pseudocode for compute_refined_metric():

START
    1. Check whether the list is empty
    2. If empty, return no average or maximum
    3. Calculate the sum of all stored values
    4. Divide the sum by the number of values
    5. Find the maximum stored value
    6. Return the average and maximum in a dictionary
END
"""

class LibraryBookADT:

    def __init__(self, full_name, student_id):
        self._data = []
        self._capacity = 9
        self._full_name = full_name
        self._student_id = student_id

    def initialize(self):
        self._data = []

    def insert_record(self, value):
        if len(self._data) < self._capacity:
            self._data.append(value)
        else:
            print("Overflow: Maximum capacity reached.")

    def compute_refined_metric(self):
        if len(self._data) == 0:
            return {"average": None, "maximum": None}

        average = sum(self._data) / len(self._data)
        maximum = max(self._data)

        return {
            "average": average,
            "maximum": maximum
        }

    def display_all(self):
        checksum = sum(self._data) % 97

        print("Full Name:", self._full_name)
        print("Student ID:", self._student_id)
        print("Checksum:", checksum)
        print("Stored Records:", self._data)
