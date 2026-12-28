name = ["Pranav", "Lavisha", "Aditi"]
marks = [100, 0, 0]

score_card= {
    name: marks
    for name, marks in zip(name, marks)
}
    
print(score_card)