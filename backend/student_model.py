


class StudentModel:
    
    
    def __init__(self):
        self.current_difficulty = 'Beginner'
        self.total_attempts = 0
        self.correct_answers = 0
        self.incorrect_answers = 0
        self.hints_used = 0
        self.shape_performance = {}
    
    @classmethod
    def from_dict(cls, data):
       
        model = cls()
        model.current_difficulty = data.get('current_difficulty', 'Beginner')
        model.total_attempts = data.get('total_attempts', 0)
        model.correct_answers = data.get('correct_answers', 0)
        model.incorrect_answers = data.get('incorrect_answers', 0)
        model.hints_used = data.get('hints_used', 0)
        model.shape_performance = data.get('shape_performance', {})
        return model
    
    def record_attempt(self, shape, is_correct):
        """Record a student's attempt"""
        self.total_attempts += 1
        
        if is_correct:
            self.correct_answers += 1
        else:
            self.incorrect_answers += 1
        
        # Track per-shape performance
        if shape not in self.shape_performance:
            self.shape_performance[shape] = {
                'attempts': 0,
                'correct': 0
            }
        
        self.shape_performance[shape]['attempts'] += 1
        if is_correct:
            self.shape_performance[shape]['correct'] += 1
    
    def get_accuracy(self):
        """Calculate overall accuracy percentage"""
        if self.total_attempts == 0:
            return 0
        return (self.correct_answers / self.total_attempts) * 100
    
    def should_increase_difficulty(self):
        """Determine if student should advance to next difficulty level"""
        if self.current_difficulty == 'Advanced':
            return False
        
        accuracy = self.get_accuracy()
        
        
        if self.total_attempts < 5:
            return False
        
        # Thresholds for advancement
        thresholds = {
            'Beginner': 80,      # 80% to move to Intermediate
            'Intermediate': 85   # 85% to move to Advanced
        }
        
        threshold = thresholds.get(self.current_difficulty, 100)
        return accuracy >= threshold
    
    def increase_difficulty(self):
        """Move to next difficulty level"""
        if self.current_difficulty == 'Beginner':
            self.current_difficulty = 'Intermediate'
        elif self.current_difficulty == 'Intermediate':
            self.current_difficulty = 'Advanced'
        
        return self.current_difficulty
    
    def get_progress(self):
        """Get comprehensive progress data"""
        accuracy = self.get_accuracy()
        
        return {
            'current_difficulty': self.current_difficulty,
            'total_attempts': self.total_attempts,
            'correct_answers': self.correct_answers,
            'incorrect_answers': self.incorrect_answers,
            'score_percentage': round(accuracy, 1),
            'hints_used': self.hints_used,
            'shape_performance': self.shape_performance
        }