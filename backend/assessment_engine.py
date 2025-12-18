

import math


class AssessmentEngine:
    
    
    def __init__(self, ontology_handler):
        self.ontology = ontology_handler
    
    def check_answer(self, student_answer, correct_answer, problem):
        
        difference = abs(float(student_answer) - float(correct_answer))
        tolerance = abs(float(correct_answer) * 0.01)
        if tolerance < 0.1:
            tolerance = 0.1
        is_correct = (difference <= tolerance)
        return is_correct
    
    def detect_common_error(self, student_answer, correct_answer, problem):
        
        shape = problem.get('shape')
        dimensions = problem.get('dimensions', {})
        problem_type = problem.get('problem_type', 'direct')
        
        # Only detect for direct problems (calculating area)
        if problem_type != 'direct':
            return None
        
        try:
            student_ans = float(student_answer)
        except:
            return None
        
       
        if shape == 'Triangle':
            base = dimensions.get('base', 0)
            height = dimensions.get('height', 0)
            
           
            if abs(student_ans - (base * height)) < 0.5:
                return {
                    'type': 'forgot_half',
                    'message': ' **Misconception Detected:** You forgot to multiply by ½ (or divide by 2)!',
                    'explanation': f'You calculated {base} × {height} = {base * height}, but the triangle formula is **Area = ½ × base × height**.'
                }
            
            
            if abs(student_ans - (base + height)) < 0.5:
                return {
                    'type': 'added_instead_multiply',
                    'message': ' **Misconception Detected:** You added the dimensions instead of multiplying!',
                    'explanation': f'You calculated {base} + {height} = {base + height}, but you need to **multiply**: ½ × {base} × {height}.'
                }
        
        # CIRCLE misconceptions
        elif shape == 'Circle':
            radius = dimensions.get('radius', 0)
            
            # Forgot π - calculated just r²
            if abs(student_ans - (radius ** 2)) < 0.5:
                return {
                    'type': 'forgot_pi',
                    'message': ' **Misconception Detected:** You forgot to multiply by π (pi)!',
                    'explanation': f'You calculated {radius}² = {radius**2}, but the circle formula is **Area = π × r²**. You need to multiply by π ≈ 3.14159.'
                }
            
            # Used diameter instead of radius
            diameter = radius * 2
            area_with_diameter = math.pi * (diameter ** 2)
            if abs(student_ans - area_with_diameter) < 1:
                return {
                    'type': 'used_diameter',
                    'message': ' **Misconception Detected:** You used the diameter instead of the radius!',
                    'explanation': f'The formula uses **radius**, not diameter. The radius is {radius} cm (diameter ÷ 2).'
                }
            
            # Forgot to square the radius
            if abs(student_ans - (math.pi * radius)) < 0.5:
                return {
                    'type': 'forgot_square',
                    'message': ' **Misconception Detected:** You forgot to square the radius!',
                    'explanation': f'You calculated π × {radius} = {math.pi * radius:.2f}, but you need to **square the radius**: π × {radius}².'
                }
        
        # RECTANGLE misconceptions
        elif shape == 'Rectangle':
            length = dimensions.get('length', 0)
            width = dimensions.get('width', 0)
            
            # Added instead of multiplied
            if abs(student_ans - (length + width)) < 0.5:
                return {
                    'type': 'added_instead_multiply',
                    'message': ' **Misconception Detected:** You added the dimensions instead of multiplying!',
                    'explanation': f'You calculated {length} + {width} = {length + width}, but the formula is **Area = length × width**. You need to multiply, not add!'
                }
            
            # Calculated perimeter instead of area
            perimeter = 2 * (length + width)
            if abs(student_ans - perimeter) < 0.5:
                return {
                    'type': 'calculated_perimeter',
                    'message': ' **Misconception Detected:** You calculated the perimeter, not the area!',
                    'explanation': f'You calculated 2 × ({length} + {width}) = {perimeter}, which is the **perimeter**. For area, use: length × width.'
                }
        
        # PARALLELOGRAM misconceptions
        elif shape == 'Parallelogram':
            base = dimensions.get('base', 0)
            height = dimensions.get('height', 0)
            
            # Added instead of multiplied
            if abs(student_ans - (base + height)) < 0.5:
                return {
                    'type': 'added_instead_multiply',
                    'message': ' **Misconception Detected:** You added the dimensions instead of multiplying!',
                    'explanation': f'You calculated {base} + {height} = {base + height}, but the formula is **Area = base × height**. You need to multiply!'
                }
        
        # TRAPEZOID misconceptions
        elif shape == 'Trapezoid':
            a = dimensions.get('parallel_side_a', 0)
            b = dimensions.get('parallel_side_b', 0)
            height = dimensions.get('height', 0)
            
            # Forgot the ½ - calculated (a + b) × h without dividing by 2
            if abs(student_ans - ((a + b) * height)) < 0.5:
                return {
                    'type': 'forgot_half',
                    'message': ' **Misconception Detected:** You forgot to multiply by ½ (or divide by 2)!',
                    'explanation': f'You calculated ({a} + {b}) × {height} = {(a+b)*height}, but the trapezoid formula is **Area = ½ × (a + b) × height**.'
                }
            
            # Just added all three dimensions
            if abs(student_ans - (a + b + height)) < 0.5:
                return {
                    'type': 'added_all',
                    'message': ' **Misconception Detected:** You simply added all the dimensions!',
                    'explanation': f'You calculated {a} + {b} + {height} = {a+b+height}, but you need to use the formula: ½ × (a + b) × height.'
                }
        
        # RHOMBUS misconceptions
        elif shape == 'Rhombus':
            d1 = dimensions.get('diagonal1', 0)
            d2 = dimensions.get('diagonal2', 0)
            
            # Forgot the ½ - calculated d1 × d2 without dividing by 2
            if abs(student_ans - (d1 * d2)) < 0.5:
                return {
                    'type': 'forgot_half',
                    'message': ' **Misconception Detected:** You forgot to multiply by ½ (or divide by 2)!',
                    'explanation': f'You calculated {d1} × {d2} = {d1*d2}, but the rhombus formula is **Area = ½ × d₁ × d₂**.'
                }
            
            # Added instead of multiplied
            if abs(student_ans - (d1 + d2)) < 0.5:
                return {
                    'type': 'added_instead_multiply',
                    'message': ' **Misconception Detected:** You added the diagonals instead of multiplying!',
                    'explanation': f'You calculated {d1} + {d2} = {d1+d2}, but you need to **multiply** the diagonals: ½ × {d1} × {d2}.'
                }
        
        return None
    
    def generate_hint(self, problem, hint_level, last_wrong_answer=None):
        
        shape = problem.get('shape')
        problem_type = problem.get('problem_type', 'direct')
        
        if last_wrong_answer and hint_level == 1:
            error = self.detect_common_error(last_wrong_answer, problem['correct_answer'], problem)
            if error:
                return f"{error['message']}\n\n{error['explanation']}"
        
        if problem_type == 'direct':
            hints = self.ontology.get_direct_hints(shape)
        else:
            hints = self.ontology.get_reverse_hints(shape)
        
        if hints and len(hints) >= hint_level:
            return hints[hint_level - 1]
        
        return "Think about the formula for this shape."
    
    def generate_solution(self, problem):
        """Generate step-by-step solution for a problem"""
        shape = problem.get('shape')
        problem_type = problem.get('problem_type', 'direct')
        dimensions = problem.get('dimensions', {})
        correct_answer = problem.get('correct_answer')
        
        solution = "<div class='solution-steps'>"
        solution += "<h4>📝 Step-by-Step Solution:</h4>"
        
        if problem_type == 'direct':
            # Direct problems: Calculate area from dimensions
            if shape == 'Triangle':
                base = dimensions.get('base')
                height = dimensions.get('height')
                solution += f"<div class='step'><strong>Step 1:</strong> Identify the formula<br>"
                solution += f"<span class='formula-highlight'>Area = ½ × base × height</span></div>"
                solution += f"<div class='step'><strong>Step 2:</strong> Substitute the values<br>"
                solution += f"Area = ½ × {base} × {height}</div>"
                solution += f"<div class='step'><strong>Step 3:</strong> Calculate<br>"
                solution += f"Area = ½ × {base * height}<br>"
                solution += f"Area = <span class='answer-highlight'>{correct_answer} cm²</span></div>"
            
            elif shape == 'Circle':
                radius = dimensions.get('radius')
                solution += f"<div class='step'><strong>Step 1:</strong> Identify the formula<br>"
                solution += f"<span class='formula-highlight'>Area = π × r²</span></div>"
                solution += f"<div class='step'><strong>Step 2:</strong> Substitute the values<br>"
                solution += f"Area = π × ({radius})²<br>"
                solution += f"Area = π × {radius * radius}</div>"
                solution += f"<div class='step'><strong>Step 3:</strong> Calculate (using π ≈ 3.14159)<br>"
                solution += f"Area = 3.14159 × {radius * radius}<br>"
                solution += f"Area = <span class='answer-highlight'>{correct_answer} cm²</span></div>"
            
            elif shape == 'Rectangle':
                length = dimensions.get('length')
                width = dimensions.get('width')
                solution += f"<div class='step'><strong>Step 1:</strong> Identify the formula<br>"
                solution += f"<span class='formula-highlight'>Area = length × width</span></div>"
                solution += f"<div class='step'><strong>Step 2:</strong> Substitute the values<br>"
                solution += f"Area = {length} × {width}</div>"
                solution += f"<div class='step'><strong>Step 3:</strong> Calculate<br>"
                solution += f"Area = <span class='answer-highlight'>{correct_answer} cm²</span></div>"
            
            elif shape == 'Parallelogram':
                base = dimensions.get('base')
                height = dimensions.get('height')
                solution += f"<div class='step'><strong>Step 1:</strong> Identify the formula<br>"
                solution += f"<span class='formula-highlight'>Area = base × height</span></div>"
                solution += f"<div class='step'><strong>Step 2:</strong> Substitute the values<br>"
                solution += f"Area = {base} × {height}</div>"
                solution += f"<div class='step'><strong>Step 3:</strong> Calculate<br>"
                solution += f"Area = <span class='answer-highlight'>{correct_answer} cm²</span></div>"
            
            elif shape == 'Trapezoid':
                a = dimensions.get('parallel_side_a')
                b = dimensions.get('parallel_side_b')
                height = dimensions.get('height')
                solution += f"<div class='step'><strong>Step 1:</strong> Identify the formula<br>"
                solution += f"<span class='formula-highlight'>Area = ½ × (a + b) × height</span></div>"
                solution += f"<div class='step'><strong>Step 2:</strong> Substitute the values<br>"
                solution += f"Area = ½ × ({a} + {b}) × {height}</div>"
                solution += f"<div class='step'><strong>Step 3:</strong> Add parallel sides<br>"
                solution += f"Area = ½ × {a + b} × {height}</div>"
                solution += f"<div class='step'><strong>Step 4:</strong> Multiply<br>"
                solution += f"Area = ½ × {(a + b) * height}</div>"
                solution += f"<div class='step'><strong>Step 5:</strong> Final answer<br>"
                solution += f"Area = <span class='answer-highlight'>{correct_answer} cm²</span></div>"
            
            elif shape == 'Rhombus':
                d1 = dimensions.get('diagonal1')
                d2 = dimensions.get('diagonal2')
                solution += f"<div class='step'><strong>Step 1:</strong> Identify the formula<br>"
                solution += f"<span class='formula-highlight'>Area = ½ × d₁ × d₂</span></div>"
                solution += f"<div class='step'><strong>Step 2:</strong> Substitute the values<br>"
                solution += f"Area = ½ × {d1} × {d2}</div>"
                solution += f"<div class='step'><strong>Step 3:</strong> Multiply diagonals<br>"
                solution += f"Area = ½ × {d1 * d2}</div>"
                solution += f"<div class='step'><strong>Step 4:</strong> Final answer<br>"
                solution += f"Area = <span class='answer-highlight'>{correct_answer} cm²</span></div>"
        
        else:  # Reverse problems
            if shape == 'Triangle':
                area = dimensions.get('area')
                if 'base' in dimensions:
                    base = dimensions.get('base')
                    solution += f"<div class='step'><strong>Step 1:</strong> Start with the formula<br>"
                    solution += f"<span class='formula-highlight'>Area = ½ × base × height</span></div>"
                    solution += f"<div class='step'><strong>Step 2:</strong> Rearrange to solve for height<br>"
                    solution += f"height = (2 × Area) ÷ base</div>"
                    solution += f"<div class='step'><strong>Step 3:</strong> Substitute the values<br>"
                    solution += f"height = (2 × {area}) ÷ {base}</div>"
                    solution += f"<div class='step'><strong>Step 4:</strong> Calculate<br>"
                    solution += f"height = {2 * area} ÷ {base}<br>"
                    solution += f"height = <span class='answer-highlight'>{correct_answer} cm</span></div>"
                else:
                    height = dimensions.get('height')
                    solution += f"<div class='step'><strong>Step 1:</strong> Start with the formula<br>"
                    solution += f"<span class='formula-highlight'>Area = ½ × base × height</span></div>"
                    solution += f"<div class='step'><strong>Step 2:</strong> Rearrange to solve for base<br>"
                    solution += f"base = (2 × Area) ÷ height</div>"
                    solution += f"<div class='step'><strong>Step 3:</strong> Substitute the values<br>"
                    solution += f"base = (2 × {area}) ÷ {height}</div>"
                    solution += f"<div class='step'><strong>Step 4:</strong> Calculate<br>"
                    solution += f"base = {2 * area} ÷ {height}<br>"
                    solution += f"base = <span class='answer-highlight'>{correct_answer} cm</span></div>"
            
            elif shape == 'Circle':
                area = dimensions.get('area')
                solution += f"<div class='step'><strong>Step 1:</strong> Start with the formula<br>"
                solution += f"<span class='formula-highlight'>Area = π × r²</span></div>"
                solution += f"<div class='step'><strong>Step 2:</strong> Rearrange to solve for radius<br>"
                solution += f"r² = Area ÷ π<br>"
                solution += f"r = √(Area ÷ π)</div>"
                solution += f"<div class='step'><strong>Step 3:</strong> Substitute the values<br>"
                solution += f"r = √({area} ÷ 3.14159)</div>"
                solution += f"<div class='step'><strong>Step 4:</strong> Calculate<br>"
                solution += f"r = √{round(area / 3.14159, 2)}<br>"
                solution += f"r = <span class='answer-highlight'>{correct_answer} cm</span></div>"
            
            elif shape == 'Rectangle':
                area = dimensions.get('area')
                if 'length' in dimensions:
                    length = dimensions.get('length')
                    solution += f"<div class='step'><strong>Step 1:</strong> Start with the formula<br>"
                    solution += f"<span class='formula-highlight'>Area = length × width</span></div>"
                    solution += f"<div class='step'><strong>Step 2:</strong> Rearrange to solve for width<br>"
                    solution += f"width = Area ÷ length</div>"
                    solution += f"<div class='step'><strong>Step 3:</strong> Substitute the values<br>"
                    solution += f"width = {area} ÷ {length}</div>"
                    solution += f"<div class='step'><strong>Step 4:</strong> Calculate<br>"
                    solution += f"width = <span class='answer-highlight'>{correct_answer} cm</span></div>"
                else:
                    width = dimensions.get('width')
                    solution += f"<div class='step'><strong>Step 1:</strong> Start with the formula<br>"
                    solution += f"<span class='formula-highlight'>Area = length × width</span></div>"
                    solution += f"<div class='step'><strong>Step 2:</strong> Rearrange to solve for length<br>"
                    solution += f"length = Area ÷ width</div>"
                    solution += f"<div class='step'><strong>Step 3:</strong> Substitute the values<br>"
                    solution += f"length = {area} ÷ {width}</div>"
                    solution += f"<div class='step'><strong>Step 4:</strong> Calculate<br>"
                    solution += f"length = <span class='answer-highlight'>{correct_answer} cm</span></div>"
            
            elif shape == 'Parallelogram':
                area = dimensions.get('area')
                if 'base' in dimensions:
                    base = dimensions.get('base')
                    solution += f"<div class='step'><strong>Step 1:</strong> Start with the formula<br>"
                    solution += f"<span class='formula-highlight'>Area = base × height</span></div>"
                    solution += f"<div class='step'><strong>Step 2:</strong> Rearrange<br>"
                    solution += f"height = Area ÷ base</div>"
                    solution += f"<div class='step'><strong>Step 3:</strong> Calculate<br>"
                    solution += f"height = {area} ÷ {base}<br>"
                    solution += f"height = <span class='answer-highlight'>{correct_answer} cm</span></div>"
                else:
                    height = dimensions.get('height')
                    solution += f"<div class='step'><strong>Step 1:</strong> Start with the formula<br>"
                    solution += f"<span class='formula-highlight'>Area = base × height</span></div>"
                    solution += f"<div class='step'><strong>Step 2:</strong> Rearrange<br>"
                    solution += f"base = Area ÷ height</div>"
                    solution += f"<div class='step'><strong>Step 3:</strong> Calculate<br>"
                    solution += f"base = {area} ÷ {height}<br>"
                    solution += f"base = <span class='answer-highlight'>{correct_answer} cm</span></div>"
            
            elif shape == 'Trapezoid':
                area = dimensions.get('area')
                a = dimensions.get('parallel_side_a')
                b = dimensions.get('parallel_side_b')
                solution += f"<div class='step'><strong>Step 1:</strong> Start with the formula<br>"
                solution += f"<span class='formula-highlight'>Area = ½ × (a + b) × height</span></div>"
                solution += f"<div class='step'><strong>Step 2:</strong> Rearrange to solve for height<br>"
                solution += f"height = (2 × Area) ÷ (a + b)</div>"
                solution += f"<div class='step'><strong>Step 3:</strong> Substitute the values<br>"
                solution += f"height = (2 × {area}) ÷ ({a} + {b})</div>"
                solution += f"<div class='step'><strong>Step 4:</strong> Calculate<br>"
                solution += f"height = {2 * area} ÷ {a + b}<br>"
                solution += f"height = <span class='answer-highlight'>{correct_answer} cm</span></div>"
            
            elif shape == 'Rhombus':
                area = dimensions.get('area')
                d1 = dimensions.get('diagonal1')
                solution += f"<div class='step'><strong>Step 1:</strong> Start with the formula<br>"
                solution += f"<span class='formula-highlight'>Area = ½ × d₁ × d₂</span></div>"
                solution += f"<div class='step'><strong>Step 2:</strong> Rearrange to solve for d₂<br>"
                solution += f"d₂ = (2 × Area) ÷ d₁</div>"
                solution += f"<div class='step'><strong>Step 3:</strong> Substitute the values<br>"
                solution += f"d₂ = (2 × {area}) ÷ {d1}</div>"
                solution += f"<div class='step'><strong>Step 4:</strong> Calculate<br>"
                solution += f"d₂ = {2 * area} ÷ {d1}<br>"
                solution += f"d₂ = <span class='answer-highlight'>{correct_answer} cm</span></div>"
        
        solution += "</div>"
        return solution