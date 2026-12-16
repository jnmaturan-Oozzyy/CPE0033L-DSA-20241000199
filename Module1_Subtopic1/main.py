
from record_adt import LibraryBookADT

full_name = "Joarie Jabes N. Maturan"
student_id = "20241000199"

library = LibraryBookADT(full_name, student_id)

library.initialize()

readings = [19, 30, 41, 52, 63, 74, 85, 96, 107]

for value in readings:
    library.insert_record(value)

# Test whether the ADT rejects an extra record.
library.insert_record(118)

library.display_all()

metrics = library.compute_refined_metric()

print("Average:", metrics["average"])
print("Maximum:", metrics["maximum"])
