row1=['🤫','🤫','🤫']
row2=['🤫','🤫','🤫']
row3=['🤫','🤫','🤫']
print(f"{row1}\n{row2}\n{row3}")
position=input("enter the position where you want to put money:")
#32
row_number=int(position[0])
column_number=int(position[1])
row_number=matrix[row_number-1]
row_selected[column_number-1]='X'