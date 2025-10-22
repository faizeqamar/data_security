print("******************** Program Started ********************")

# Use range function to generate numbers from 1 to 5
print("******************** Range Function Details ********************")
number_sequence = range(1, 6,2)
print("Range Object:", number_sequence)
print("Range Start:", number_sequence.start)
print("Range Stop:", number_sequence.stop)
print("Range Step:", number_sequence.step)

print("******************** For Loop Execution ********************")

# For loop to print numbers from 1 to 5 using range
for current_number in range(1, 6,2):
    print("Current Iteration Number:", current_number)

print("******************** Actual Values of Variables ********************")
print("Final value of current_number:", current_number)

print("******************** Program Ended ********************")