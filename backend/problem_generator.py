

import random
import math


class ProblemGenerator:
    
    
    def __init__(self, ontology_handler):
        self.ontology = ontology_handler
        
        # Difficulty-based ranges
        self.ranges = {
            'Beginner': {
                'min': 4,
                'max': 15,
                'use_decimals': False
            },
            'Intermediate': {
                'min': 5,
                'max': 20,
                'use_decimals': True
            },
            'Advanced': {
                'min': 6,
                'max': 25,
                'use_decimals': True
            }
        }
    
    def generate_problem(self, shape_name, difficulty='Beginner'):
        """
        Generate a problem for the specified shape and difficulty
        
        Args:
            shape_name: Name of the geometric shape
            difficulty: Beginner, Intermediate, or Advanced
        
        Returns:
            dict: Problem data with question, dimensions, answer, etc.
        """
        if difficulty == 'Advanced':
            problem_type = 'reverse'
        else:
            problem_type = 'direct'
        
        generators = {
            'Triangle': self._generate_triangle,
            'Circle': self._generate_circle,
            'Rectangle': self._generate_rectangle,
            'Parallelogram': self._generate_parallelogram,
            'Trapezoid': self._generate_trapezoid,
            'Rhombus': self._generate_rhombus
        }
        
        generator = generators.get(shape_name)
        if not generator:
            return None
        
        return generator(difficulty, problem_type)
    
    def _get_random_value(self, difficulty):
        """Get random value based on difficulty (whole or decimal)"""
        config = self.ranges.get(difficulty, self.ranges['Beginner'])
        
        if config['use_decimals']:
            value = random.uniform(config['min'], config['max'])
            return round(value, 1)
        else:
            return random.randint(config['min'], config['max'])
    
    def _generate_triangle(self, difficulty, problem_type):
        """Generate triangle problem"""
        if problem_type == 'direct':
            base = self._get_random_value(difficulty)
            height = self._get_random_value(difficulty)
            area = 0.5 * base * height
            
            return {
                'shape': 'Triangle',
                'problem_type': 'direct',
                'difficulty': difficulty,
                'question': f'A triangle has a base of {base} cm and a height of {height} cm. Calculate its area.',
                'dimensions': {'base': base, 'height': height},
                'correct_answer': round(area, 2),
                'formula': 'Area = ½ × base × height'
            }
        else:
            area = self._get_random_value(difficulty) * 10
            
            if random.choice([True, False]):
                height = self._get_random_value(difficulty)
                base = (2 * area) / height
                
                return {
                    'shape': 'Triangle',
                    'problem_type': 'reverse',
                    'difficulty': difficulty,
                    'question': f'A triangle has an area of {area} cm² and a height of {height} cm. Find the base.',
                    'dimensions': {'height': height},
                    'correct_answer': round(base, 2),
                    'formula': 'base = (2 × Area) ÷ height'
                }
            else:
                base = self._get_random_value(difficulty)
                height = (2 * area) / base
                
                return {
                    'shape': 'Triangle',
                    'problem_type': 'reverse',
                    'difficulty': difficulty,
                    'question': f'A triangle has an area of {area} cm² and a base of {base} cm. Find the height.',
                    'dimensions': {'base': base},
                    'correct_answer': round(height, 2),
                    'formula': 'height = (2 × Area) ÷ base'
                }
    
    def _generate_circle(self, difficulty, problem_type):
        """Generate circle problem"""
        if problem_type == 'direct':
            radius = self._get_random_value(difficulty)
            area = math.pi * radius ** 2
            
            return {
                'shape': 'Circle',
                'problem_type': 'direct',
                'difficulty': difficulty,
                'question': f'A circle has a radius of {radius} cm. Calculate its area.',
                'dimensions': {'radius': radius},
                'correct_answer': round(area, 2),
                'formula': 'Area = π × r²'
            }
        else:
            area = self._get_random_value(difficulty) * 20
            radius = math.sqrt(area / math.pi)
            
            return {
                'shape': 'Circle',
                'problem_type': 'reverse',
                'difficulty': difficulty,
                'question': f'A circle has an area of {area} cm². Find the radius.',
                'dimensions': {},
                'correct_answer': round(radius, 2),
                'formula': 'radius = √(Area ÷ π)'
            }
    
    def _generate_rectangle(self, difficulty, problem_type):
        """Generate rectangle problem"""
        if problem_type == 'direct':
            length = self._get_random_value(difficulty)
            width = self._get_random_value(difficulty)
            area = length * width
            
            return {
                'shape': 'Rectangle',
                'problem_type': 'direct',
                'difficulty': difficulty,
                'question': f'A rectangle has a length of {length} cm and a width of {width} cm. Calculate its area.',
                'dimensions': {'length': length, 'width': width},
                'correct_answer': round(area, 2),
                'formula': 'Area = length × width'
            }
        else:
            area = self._get_random_value(difficulty) * 10
            
            if random.choice([True, False]):
                width = self._get_random_value(difficulty)
                length = area / width
                
                return {
                    'shape': 'Rectangle',
                    'problem_type': 'reverse',
                    'difficulty': difficulty,
                    'question': f'A rectangle has an area of {area} cm² and a width of {width} cm. Find the length.',
                    'dimensions': {'width': width},
                    'correct_answer': round(length, 2),
                    'formula': 'length = Area ÷ width'
                }
            else:
                length = self._get_random_value(difficulty)
                width = area / length
                
                return {
                    'shape': 'Rectangle',
                    'problem_type': 'reverse',
                    'difficulty': difficulty,
                    'question': f'A rectangle has an area of {area} cm² and a length of {length} cm. Find the width.',
                    'dimensions': {'length': length},
                    'correct_answer': round(width, 2),
                    'formula': 'width = Area ÷ length'
                }
    
    def _generate_parallelogram(self, difficulty, problem_type):
        """Generate parallelogram problem"""
        if problem_type == 'direct':
            base = self._get_random_value(difficulty)
            height = self._get_random_value(difficulty)
            area = base * height
            
            return {
                'shape': 'Parallelogram',
                'problem_type': 'direct',
                'difficulty': difficulty,
                'question': f'A parallelogram has a base of {base} cm and a height of {height} cm. Calculate its area.',
                'dimensions': {'base': base, 'height': height},
                'correct_answer': round(area, 2),
                'formula': 'Area = base × height'
            }
        else:
            area = self._get_random_value(difficulty) * 10
            
            if random.choice([True, False]):
                height = self._get_random_value(difficulty)
                base = area / height
                
                return {
                    'shape': 'Parallelogram',
                    'problem_type': 'reverse',
                    'difficulty': difficulty,
                    'question': f'A parallelogram has an area of {area} cm² and a height of {height} cm. Find the base.',
                    'dimensions': {'height': height},
                    'correct_answer': round(base, 2),
                    'formula': 'base = Area ÷ height'
                }
            else:
                base = self._get_random_value(difficulty)
                height = area / base
                
                return {
                    'shape': 'Parallelogram',
                    'problem_type': 'reverse',
                    'difficulty': difficulty,
                    'question': f'A parallelogram has an area of {area} cm² and a base of {base} cm. Find the height.',
                    'dimensions': {'base': base},
                    'correct_answer': round(height, 2),
                    'formula': 'height = Area ÷ base'
                }
    
    def _generate_trapezoid(self, difficulty, problem_type):
        """Generate trapezoid problem"""
        if problem_type == 'direct':
            a = self._get_random_value(difficulty)
            b = self._get_random_value(difficulty)
            if b < a:
                a, b = b, a
            height = self._get_random_value(difficulty)
            area = 0.5 * (a + b) * height
            
            return {
                'shape': 'Trapezoid',
                'problem_type': 'direct',
                'difficulty': difficulty,
                'question': f'A trapezoid has parallel sides of {a} cm and {b} cm, and a height of {height} cm. Calculate its area.',
                'dimensions': {'parallel_side_a': a, 'parallel_side_b': b, 'height': height},
                'correct_answer': round(area, 2),
                'formula': 'Area = ½ × (a + b) × height'
            }
        else:
            area = self._get_random_value(difficulty) * 10
            a = self._get_random_value(difficulty)
            b = self._get_random_value(difficulty)
            if b < a:
                a, b = b, a
            height = (2 * area) / (a + b)
            
            return {
                'shape': 'Trapezoid',
                'problem_type': 'reverse',
                'difficulty': difficulty,
                'question': f'A trapezoid has an area of {area} cm² and parallel sides of {a} cm and {b} cm. Find the height.',
                'dimensions': {'parallel_side_a': a, 'parallel_side_b': b},
                'correct_answer': round(height, 2),
                'formula': 'height = (2 × Area) ÷ (a + b)'
            }
    
    def _generate_rhombus(self, difficulty, problem_type):
        """Generate rhombus problem"""
        if problem_type == 'direct':
            d1 = self._get_random_value(difficulty)
            d2 = self._get_random_value(difficulty)
            area = 0.5 * d1 * d2
            
            return {
                'shape': 'Rhombus',
                'problem_type': 'direct',
                'difficulty': difficulty,
                'question': f'A rhombus has diagonals of {d1} cm and {d2} cm. Calculate its area.',
                'dimensions': {'diagonal1': d1, 'diagonal2': d2},
                'correct_answer': round(area, 2),
                'formula': 'Area = ½ × d1 × d2'
            }
        else:
            area = self._get_random_value(difficulty) * 10
            d1 = self._get_random_value(difficulty)
            d2 = (2 * area) / d1
            
            return {
                'shape': 'Rhombus',
                'problem_type': 'reverse',
                'difficulty': difficulty,
                'question': f'A rhombus has an area of {area} cm² and one diagonal of {d1} cm. Find the other diagonal.',
                'dimensions': {'diagonal1': d1},
                'correct_answer': round(d2, 2),
                'formula': 'd2 = (2 × Area) ÷ d1'
            }