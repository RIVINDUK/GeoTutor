// GeoTutor ITS v2 - Main JavaScript

// Global state
let currentProblem = null;
let hintLevel = 0;

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    console.log('GeoTutor v2 initialized');
    
    // Check if coming from home page - reset test
    const urlParams = new URLSearchParams(window.location.search);
    if (urlParams.get('reset') === 'true') {
        resetTest(true);  // true = silent mode
    } else {
        loadShapes();
        loadProgress();
    }
    
    // Event listeners
    document.getElementById('new-problem-btn').addEventListener('click', generateNewProblem);
    document.getElementById('submit-btn').addEventListener('click', submitAnswer);
    document.getElementById('hint-btn').addEventListener('click', getHint);
    document.getElementById('formula-btn').addEventListener('click', showFormula);
    document.getElementById('reset-test-btn').addEventListener('click', confirmReset);
    
    // Allow Enter key to submit answer
    document.getElementById('answer-input').addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            submitAnswer();
        }
    });
});

// Reset test functionality
function confirmReset() {
    if (confirm('Are you sure you want to reset the test? All progress will be lost.')) {
        resetTest(false);
    }
}

async function resetTest(silent = false) {
    try {
        const response = await fetch('/api/reset_test', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        const data = await response.json();
        
        if (data.success) {
            console.log('Test reset successfully');
            
            // Clear UI
            currentProblem = null;
            hintLevel = 0;
            
            document.getElementById('problem-section').style.display = 'none';
            document.getElementById('answer-section').style.display = 'none';
            document.getElementById('action-buttons').style.display = 'none';
            document.getElementById('feedback-section').style.display = 'none';
            document.getElementById('hint-section').style.display = 'none';
            document.getElementById('formula-section').style.display = 'none';
            document.getElementById('answer-input').value = '';
            
            // Clear canvas
            const canvas = document.getElementById('shape-canvas');
            const ctx = canvas.getContext('2d');
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            
            // Reload shapes and progress
            await loadShapes();
            await loadProgress();
            
            if (!silent) {
                alert('✅ Test reset successfully! Start fresh with a new problem.');
            }
        } else {
            await loadShapes();
            await loadProgress();
            
            if (!silent) {
                console.log('Reset completed with warnings');
            }
        }
    } catch (error) {
        console.error('Error resetting test:', error);
        await loadShapes();
        await loadProgress();
    }
}

// Load available shapes from ontology
async function loadShapes() {
    try {
        const response = await fetch('/api/get_shapes');
        const data = await response.json();
        
        const shapeSelect = document.getElementById('shape-select');
        shapeSelect.innerHTML = '';
        
        if (data.shapes && data.shapes.length > 0) {
            data.shapes.forEach(shape => {
                const option = document.createElement('option');
                option.value = shape;
                option.textContent = shape;
                shapeSelect.appendChild(option);
            });
            console.log(`✅ Loaded ${data.shapes.length} shapes from ontology`);
        } else {
            shapeSelect.innerHTML = '<option>No shapes available</option>';
            console.error('No shapes returned from API');
        }
    } catch (error) {
        console.error('Error loading shapes:', error);
        document.getElementById('shape-select').innerHTML = '<option>Error loading shapes</option>';
    }
}

// Generate new problem
async function generateNewProblem() {
    const shape = document.getElementById('shape-select').value;
    const difficulty = document.getElementById('difficulty-select').value;
    
    if (!shape) {
        alert('Please select a shape first!');
        return;
    }
    
    try {
        const response = await fetch('/api/get_problem', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ shape, difficulty })
        });
        
        const data = await response.json();
        
        if (data.error) {
            alert('Error: ' + data.error);
            return;
        }
        
        // Store current problem
        currentProblem = data;
        hintLevel = 0;
        
        // Display problem
        document.getElementById('problem-text').innerHTML = `<strong>${data.question}</strong>`;
        document.getElementById('problem-section').style.display = 'block';
        
        // Show answer section and action buttons
        document.getElementById('answer-section').style.display = 'block';
        document.getElementById('action-buttons').style.display = 'flex';
        
        // Clear previous feedback and hints
        document.getElementById('feedback-section').style.display = 'none';
        document.getElementById('hint-section').style.display = 'none';
        document.getElementById('formula-section').style.display = 'none';
        document.getElementById('answer-input').value = '';
        
        // Render shape
        renderShape(data.shape, data.dimensions);
        
        console.log('Problem generated:', data);
    } catch (error) {
        console.error('Error generating problem:', error);
        alert('Error generating problem. Please try again.');
    }
}

// Submit answer - FIXED VERSION
async function submitAnswer() {
    const answer = document.getElementById('answer-input').value;
    
    if (!answer) {
        alert('Please enter an answer!');
        return;
    }
    
    if (!currentProblem) {
        alert('Please generate a problem first!');
        return;
    }
    
    try {
        const response = await fetch('/api/submit_answer', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ answer })
        });
        
        // Parse response
        const data = await response.json();
        console.log('Server response:', data);
        
        // Check for server error
        if (data.error) {
            console.error('Server error:', data.error);
            showError('Server error: ' + data.error);
            return;
        }
        
        // Display feedback
        const feedbackSection = document.getElementById('feedback-section');
        const feedbackContent = document.getElementById('feedback-content');
        
        feedbackSection.style.display = 'block';
        
        if (data.is_correct) {
            feedbackContent.className = 'feedback-content success';
            feedbackContent.innerHTML = data.feedback || '🎉 Excellent work! That\'s correct!';
            
            // Check for difficulty increase
            if (data.difficulty_increased) {
                feedbackContent.innerHTML += `<br><br>🎉 <strong>Level Up!</strong> You've been promoted to ${data.new_difficulty} difficulty!`;
            }
            
            // Reset hint level on correct answer
            hintLevel = 0;
            document.getElementById('hint-section').style.display = 'none';
        } else {
            feedbackContent.className = 'feedback-content error';
            
            // Build error feedback with misconception and solution
            let errorHTML = `<p style="font-size: 1.05em; margin-bottom: 15px; font-weight: 600;">${data.feedback || '❌ Not quite right.'}</p>`;
            
            // Add misconception message if detected
            if (data.misconception) {
                errorHTML += data.misconception;
            }
            
            // Add step-by-step solution
            if (data.solution) {
                errorHTML += data.solution;
            } else if (data.correct_answer !== undefined) {
                errorHTML += `<p style="margin-top: 10px;">The correct answer is: <strong>${data.correct_answer}</strong></p>`;
            }
            
            feedbackContent.innerHTML = errorHTML;
        }
        
        // Update progress - with safety check
        if (data.progress) {
            try {
                updateProgress(data.progress);
            } catch (progError) {
                console.error('Error updating progress:', progError);
                // Continue even if progress update fails
            }
        }
        
        console.log('✅ Answer processed successfully');
        
    } catch (error) {
        console.error('❌ Error in submitAnswer:', error);
        showError('Could not submit answer. Please check the console for details.');
    }
}

// Helper function to show errors
function showError(message) {
    const feedbackSection = document.getElementById('feedback-section');
    const feedbackContent = document.getElementById('feedback-content');
    
    feedbackSection.style.display = 'block';
    feedbackContent.className = 'feedback-content error';
    feedbackContent.innerHTML = `
        <p><strong>⚠️ Error</strong></p>
        <p>${message}</p>
        <p style="font-size: 0.85em; color: #666; margin-top: 10px;">Try generating a new problem or refreshing the page.</p>
    `;
}

// Get hint from ontology
async function getHint() {
    if (!currentProblem) {
        alert('Please generate a problem first!');
        return;
    }
    
    // Cap hint level at 4
    if (hintLevel >= 4) {
        alert('You have already received all 4 hint levels!');
        return;
    }
    
    try {
        const response = await fetch('/api/get_hint');
        const data = await response.json();
        
        if (data.error) {
            alert('Error: ' + data.error);
            return;
        }
        
        // Display hint
        const hintSection = document.getElementById('hint-section');
        const hintContent = document.getElementById('hint-content');
        const hintSource = document.getElementById('hint-source');
        
        hintSection.style.display = 'block';
        hintContent.innerHTML = data.hint;
        hintSource.textContent = `🧠 Hint from OWL Ontology (Level ${data.hint_level}/4)`;
        
        // Add fade-in animation
        hintContent.className = 'fade-in';
        
        hintLevel = data.hint_level;
        
        console.log('Hint retrieved from ontology:', data);
    } catch (error) {
        console.error('Error getting hint:', error);
        alert('Error getting hint. Please try again.');
    }
}

// Show formula
async function showFormula() {
    const shape = document.getElementById('shape-select').value;
    
    if (!shape) {
        alert('Please select a shape first!');
        return;
    }
    
    try {
        const response = await fetch('/api/get_formula', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ shape })
        });
        
        const data = await response.json();
        
        // Display formula
        const formulaSection = document.getElementById('formula-section');
        const formulaContent = document.getElementById('formula-content');
        
        formulaSection.style.display = 'block';
        formulaContent.textContent = data.formula;
        
        console.log('Formula retrieved:', data);
    } catch (error) {
        console.error('Error getting formula:', error);
        alert('Error getting formula. Please try again.');
    }
}

// Load and update progress
async function loadProgress() {
    try {
        const response = await fetch('/api/get_progress');
        const data = await response.json();
        
        updateProgress(data);
    } catch (error) {
        console.error('Error loading progress:', error);
    }
}

function updateProgress(progress) {
    try {
        // Update top bar - with safety checks
        if (document.getElementById('score-display')) {
            document.getElementById('score-display').textContent = `Score: ${progress.score_percentage || 0}%`;
        }
        if (document.getElementById('attempts-display')) {
            document.getElementById('attempts-display').textContent = `Problems: ${progress.total_attempts || 0}`;
        }
        if (document.getElementById('difficulty-display')) {
            document.getElementById('difficulty-display').textContent = `Difficulty: ${progress.current_difficulty || 'Beginner'}`;
        }
        
        // Update stats panel - with safety checks
        if (document.getElementById('stat-total')) {
            document.getElementById('stat-total').textContent = progress.total_attempts || 0;
        }
        if (document.getElementById('stat-correct')) {
            document.getElementById('stat-correct').textContent = progress.correct_answers || 0;
        }
        if (document.getElementById('stat-hints')) {
            document.getElementById('stat-hints').textContent = progress.hints_used || 0;
        }
        
        // Update difficulty select to match current level
        if (document.getElementById('difficulty-select')) {
            document.getElementById('difficulty-select').value = progress.current_difficulty || 'Beginner';
        }
    } catch (error) {
        console.error('Error in updateProgress:', error);
    }
}

// Render shape (uses shape_renderer.js)
function renderShape(shape, dimensions) {
    const canvas = document.getElementById('shape-canvas');
    const ctx = canvas.getContext('2d');
    
    // Clear canvas
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    
    // Draw shape using shape_renderer.js functions
    if (typeof window.drawShape === 'function') {
        window.drawShape(ctx, shape, dimensions);
    } else {
        console.error('Shape renderer not loaded');
    }
}

console.log('GeoTutor v2 main.js loaded');