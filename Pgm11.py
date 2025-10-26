insulin_name="Human Insulin"
molecular_weight= 5808
molecular_weight_precise= 5808.05

print("Insulin Name:", insulin_name)
print("Appropriate Molecular Weight(int):", molecular_weight)
print("Precise Molecular Weight(float):", molecular_weight_precise)
print("-"*50)

preproinsulin="MALWRLLPLLALLWGPDPAAA"\
              "FVNOHLCGSHLVEALYLVCGERGFFYTPK"\
              "TRREAEDLQVGQVELGGGPGAGSLQPLALEGSLQ"
              
print("Preproinsulin Sequence Length:", len(preproinsulin))

signal_peptide = preproinsulin[0:24]
b_chain = preproinsulin[24:54]
a_chain= preproinsulin[54:86]

insulin_sequence = b_chain+a_chain

print("Signal peptide:", signal_peptide)
print("B-chain:",b_chain)
print("A-chain:",a_chain)
print("Mature insulin sequence:", insulin_sequence)
print("."*50)

moles= 2
total_weight = molecular_weight*moles

print(f"If you have {moles} moles of insulin, total weight ={total_weight} grams")
print("-"*50)


try:

    result = molecular_weight / 0
    print("Result:", result)

except ZeroDivisionError as e:
    print("Exception caught! You cannot divide by zero")
    print("Error Message:", e)

try:
    invalid_operation = "molecular_weight"+ "50"
except TypeError as e:
    print("TypeError caught:", e)
    
print("-"*50)
print("Program Completed Sucessfully!")



