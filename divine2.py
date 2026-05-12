
class CMP142:
    def __init__(self, quiz_size, midterm_size, final_size):
        self.quiz_size = quiz_size
        self.midterm_size = midterm_size
        self.final_size = final_size
        
    def check_quiz(self):
        if 1 <= self.quiz_size <= 10:
            print('Quiz will be held')
        else:
            print('Quiz will not be held')
            
    def check_midterm(self):
        if 11 <= self.midterm_size <= 20:
            print('Midterm will be held')
        else:
            print('Midterm will not be held')
            
    def check_final(self):
        if 21 <= self.final_size <= 30:
            print('Final will be held')
        else:
            print('Final will not be held')

try:
    quiz_size = int(input('Enter class size for Quiz:'))
    if quiz_size < 0:
        raise ValueError()
        
    midterm_size = int(input('Enter class size for Midterm:'))
    if midterm_size < 0:
        raise ValueError()
        
    final_size = int(input('Enter class size for Final:'))  # Corrected line
    if final_size < 0:
        raise ValueError()
        
    course1 = CMP142(quiz_size, midterm_size, final_size)
    
    course1.check_quiz()
    course1.check_midterm()
    course1.check_final()
    
except ValueError:
    print('Please enter a valid size')
