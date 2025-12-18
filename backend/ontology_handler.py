

from owlready2 import *
import os


class OntologyHandler:
    
    def __init__(self, ontology_path):
    
        if not os.path.exists(ontology_path):
            raise FileNotFoundError(f"Ontology file not found: {ontology_path}")
        
        self.onto = get_ontology(f"file://{ontology_path}").load()
        print(f" Ontology loaded from: {ontology_path}")
    
    def get_all_shape_names(self):
    
        shapes = set()
        
        # Look for all individuals in the ontology
        for individual in self.onto.individuals():
            name = individual.name
            
            
            if 'Hint' not in name and 'hint' not in name:
                # Only add if it's a recognized shape
                if name in ['Triangle', 'Circle', 'Rectangle', 'Parallelogram', 'Trapezoid', 'Rhombus']:
                    shapes.add(name)
        
        # If no shapes found, return the 6 standard shapes
        if not shapes:
            shapes = {'Triangle', 'Circle', 'Rectangle', 'Parallelogram', 'Trapezoid', 'Rhombus'}
        
        return sorted(list(shapes))
    
    def get_shape_info(self, shape_name):
        """Get detailed information about a specific shape"""
        
        formulas = {
            'Triangle': 'Area = ½ × base × height',
            'Circle': 'Area = π × r²',
            'Rectangle': 'Area = length × width',
            'Parallelogram': 'Area = base × height',
            'Trapezoid': 'Area = ½ × (a + b) × height',
            'Rhombus': 'Area = ½ × d1 × d2'
        }
        
        return {
            'name': shape_name,
            'formula': formulas.get(shape_name, 'Formula not available'),
            'description': None
        }
    
    def get_hint_count(self):
        """Get total number of hints in the ontology"""
        count = 0
        for individual in self.onto.individuals():
            if 'Hint' in individual.name or 'hint' in individual.name:
                count += 1
        return count
    
    def get_direct_hints(self, shape_name):
        """Get progressive hints for direct problems"""
        hints = []
        
        
        for individual in self.onto.individuals():
            if 'Hint' in individual.name and shape_name in individual.name and 'Direct' in individual.name:
                try:
                    if hasattr(individual, 'hintText'):
                        hint_text = individual.hintText[0] if individual.hintText else None
                        hint_level = individual.hintLevel[0] if hasattr(individual, 'hintLevel') and individual.hintLevel else 1
                        if hint_text:
                            hints.append({'text': hint_text, 'level': hint_level})
                except:
                    pass
        
        # Sort by level
        hints.sort(key=lambda x: x['level'])
        hint_texts = [h['text'] for h in hints[:4]]
        
        # Add fallback hints if needed
        fallback = self._get_fallback_hints(shape_name, 'direct')
        while len(hint_texts) < 4:
            hint_texts.append(fallback[len(hint_texts)])
        
        return hint_texts
    
    def get_reverse_hints(self, shape_name):
        """Get progressive hints for reverse problems"""
        hints = []
        
       
        for individual in self.onto.individuals():
            if 'Hint' in individual.name and shape_name in individual.name and 'Reverse' in individual.name:
                try:
                    if hasattr(individual, 'hintText'):
                        hint_text = individual.hintText[0] if individual.hintText else None
                        hint_level = individual.hintLevel[0] if hasattr(individual, 'hintLevel') and individual.hintLevel else 1
                        if hint_text:
                            hints.append({'text': hint_text, 'level': hint_level})
                except:
                    pass
        
        # Sort by level
        hints.sort(key=lambda x: x['level'])
        hint_texts = [h['text'] for h in hints[:4]]
        
        # Add fallback hints if needed
        fallback = self._get_fallback_hints(shape_name, 'reverse')
        while len(hint_texts) < 4:
            hint_texts.append(fallback[len(hint_texts)])
        
        return hint_texts
    
    def get_error_hint(self, shape_name, error_type):
        """Get hint for a specific common error"""
        error_hints = {
            'forgot_half': "Remember to multiply by ½ (or divide by 2) in the formula!",
            'used_diameter': "Make sure you're using the radius, not the diameter!",
            'forgot_pi': "Don't forget to multiply by π (pi) in the formula!"
        }
        return error_hints.get(error_type, "Check the formula carefully!")
    
    def _get_fallback_hints(self, shape_name, problem_type):
        """Fallback hints"""
        if problem_type == 'direct':
            hints_map = {
                'Triangle': [
                    "Think about the formula for a triangle's area.",
                    "The area of a triangle is: ½ × base × height",
                    "Multiply the base and height, then divide by 2.",
                    "Use: Area = ½ × base × height"
                ],
                'Circle': [
                    "Remember the formula for a circle's area.",
                    "The area of a circle is: π × radius²",
                    "Square the radius and multiply by π.",
                    "Use: Area = π × r²"
                ],
                'Rectangle': [
                    "Think about a rectangle's area.",
                    "The area is: length × width",
                    "Multiply length by width.",
                    "Use: Area = length × width"
                ],
                'Parallelogram': [
                    "A parallelogram's area is similar to a rectangle.",
                    "The area is: base × height",
                    "Multiply base by height.",
                    "Use: Area = base × height"
                ],
                'Trapezoid': [
                    "A trapezoid has two parallel sides.",
                    "The area is: ½ × (a + b) × height",
                    "Add parallel sides, multiply by height, divide by 2.",
                    "Use: Area = ½ × (a + b) × height"
                ],
                'Rhombus': [
                    "A rhombus uses its diagonals.",
                    "The area is: ½ × d1 × d2",
                    "Multiply diagonals and divide by 2.",
                    "Use: Area = ½ × d1 × d2"
                ]
            }
        else:  # reverse
            hints_map = {
                'Triangle': [
                    "Rearrange the triangle formula.",
                    "If Area = ½ × base × height, solve for unknown.",
                    "Multiply area by 2, divide by known dimension.",
                    "Use: unknown = (2 × Area) ÷ known"
                ],
                'Circle': [
                    "Work backwards from the area formula.",
                    "If Area = π × r², solve for radius.",
                    "Divide area by π, then take square root.",
                    "Use: radius = √(Area ÷ π)"
                ],
                'Rectangle': [
                    "Rearrange the rectangle formula.",
                    "If Area = length × width, solve for unknown.",
                    "Divide area by known dimension.",
                    "Use: unknown = Area ÷ known"
                ],
                'Parallelogram': [
                    "Rearrange the parallelogram formula.",
                    "If Area = base × height, solve for unknown.",
                    "Divide area by known dimension.",
                    "Use: unknown = Area ÷ known"
                ],
                'Trapezoid': [
                    "Rearrange the trapezoid formula.",
                    "If Area = ½ × (a + b) × height, solve for height.",
                    "Multiply area by 2, divide by sum of parallel sides.",
                    "Use: height = (2 × Area) ÷ (a + b)"
                ],
                'Rhombus': [
                    "Rearrange the rhombus formula.",
                    "If Area = ½ × d1 × d2, solve for unknown diagonal.",
                    "Multiply area by 2, divide by known diagonal.",
                    "Use: diagonal = (2 × Area) ÷ known diagonal"
                ]
            }
        
        return hints_map.get(shape_name, [
            "Think about the formula.",
            "Consider the given values.",
            "Apply the correct formula.",
            "Calculate step by step."
        ])