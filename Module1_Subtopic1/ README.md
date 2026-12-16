Module 1 - Subtopic 1 User-Defined Python ADT

Student Information

- Full Name: Joarie Jabes N. Maturan
- Student ID: 20241000199
- Assigned ADT: LibraryBookADT

Personalized Parameters:

Parameter                       Value
Capacity                        9
Starting Value                  19
Increment                       11
Dataset                         19, 30, 41, 52, 63, 74, 85, 96, 107

Program Description
    THe program implements a user defined Abstract Data Type using a python class and an internal list. It supports initialization, record insertion, overflow handling, computation of refined metrics, and displaying of the stored reords.

Terminal Execution Output
    "Overflow: Maximum capacity reached.
    Full Name: Joarie Jabes N. Maturan
    Student ID: 20241000199
    Checksum: 82
    Stored Records: [19, 30, 41, 52, 63, 74, 85, 96, 107]
    Average: 63.0
    Maximum: 107

AI Disclosure
    AI tool used for the activity: ChatGPT - GPT-6.2

Prompts Included:
    1. Can you please help me with this activity? Guide me through it.

    2. Alright, let's proceed with the next part of the activity. Guide me through the implementation of the ADT, including the required methods and personalized parameters.

    3. Alright, for the updated record_adt.py and main.py, let's finalize the code and verify whether the program produces the expected results, including the overflow handling, refined metrics, and checksum.

    AI assistance was used to understand the activity requirements, derive the personalized parameters, develop the initial class structure, implementing the required methods and other parameters, and preparing the documentation. 


Verification and Edge Cases

    Overflow test:
        When attempting to add the additional value of 118, it was rejected during execution as the size of the list was not sufficient enough to add one more. 
    
    Empty list test:
        The compute_refined_metric() method includes a condition that checks whether the list is empty. If no records are stored, it returns {"average": None, "maximum": None}, preventing division-by-zero errors and errors when finding the maximum value. This behavior was verified through code inspection. 
    
    Metric Verification
        The program's output was compared with the manually calculated results
        - Sum: 19 + 30 + 41 + 52 + 63 + 74 + 85 + 96 + 107 = 567
        - Average: 567 / 9 = 63.0
        - Maximum: 107
        - Checksum: 567 % 97 = 82
        All manually calculated results matched the terminal execution output, confirming the accuracy of the program's computations.


Five Criteria of an Algorithm
Criterion                           Application
Input                               Personalized numerical readings given in the activity
Output                              Average, maximum, checksum, and stored records
Definiteness                        Clearly defined methods and conditions
Finiteness                          All operations terminated
Effectiveness                       Operations are executable using Python

