

// Main rendering function
window.drawShape = function(ctx, shapeName, dimensions) {
    // Clear canvas
    ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
    
    // Set default styles
    ctx.fillStyle = '#e3f2fd';
    ctx.strokeStyle = '#1976d2';
    ctx.lineWidth = 2;
    ctx.font = '14px Arial';
    ctx.textAlign = 'center';
    
    const centerX = ctx.canvas.width / 2;
    const centerY = ctx.canvas.height / 2;
    
    // Draw based on shape
    switch(shapeName) {
        case 'Triangle':
            drawTriangle(ctx, centerX, centerY, dimensions);
            break;
        case 'Circle':
            drawCircle(ctx, centerX, centerY, dimensions);
            break;
        case 'Rectangle':
            drawRectangle(ctx, centerX, centerY, dimensions);
            break;
        case 'Parallelogram':
            drawParallelogram(ctx, centerX, centerY, dimensions);
            break;
        case 'Trapezoid':
            drawTrapezoid(ctx, centerX, centerY, dimensions);
            break;
        case 'Rhombus':
            drawRhombus(ctx, centerX, centerY, dimensions);
            break;
        default:
            ctx.fillText('Shape not supported', centerX, centerY);
    }
};

// Triangle
function drawTriangle(ctx, cx, cy, dim) {
    const base = (dim.base || 10) * 8;
    const height = (dim.height || 8) * 8;
    
    ctx.beginPath();
    ctx.moveTo(cx - base/2, cy + height/2);
    ctx.lineTo(cx + base/2, cy + height/2);
    ctx.lineTo(cx, cy - height/2);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
    
    // Labels
    const baseText = dim.base ? `base = ${dim.base} cm` : 'base = ? cm';
    const heightText = dim.height ? `height = ${dim.height} cm` : 'height = ? cm';
    
    ctx.fillStyle = '#000';
    ctx.fillText(baseText, cx, cy + height/2 + 20);
    ctx.fillText(heightText, cx - base/2 - 40, cy);
}

// Circle
function drawCircle(ctx, cx, cy, dim) {
    const radius = (dim.radius || 5) * 10;
    
    ctx.beginPath();
    ctx.arc(cx, cy, radius, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
    
    // Draw radius line
    ctx.beginPath();
    ctx.strokeStyle = '#d32f2f';
    ctx.moveTo(cx, cy);
    ctx.lineTo(cx + radius, cy);
    ctx.stroke();
    ctx.strokeStyle = '#1976d2';
    
    // Label
    const radiusText = dim.radius ? `radius = ${dim.radius} cm` : 'radius = ? cm';
    ctx.fillStyle = '#000';
    ctx.fillText(radiusText, cx + radius/2, cy - 10);
}

// Rectangle
function drawRectangle(ctx, cx, cy, dim) {
    const length = (dim.length || 10) * 8;
    const width = (dim.width || 6) * 8;
    
    const x = cx - length/2;
    const y = cy - width/2;
    
    ctx.fillRect(x, y, length, width);
    ctx.strokeRect(x, y, length, width);
    
    // Labels
    const lengthText = dim.length ? `length = ${dim.length} cm` : 'length = ? cm';
    const widthText = dim.width ? `width = ${dim.width} cm` : 'width = ? cm';
    
    ctx.fillStyle = '#000';
    ctx.fillText(lengthText, cx, y + width + 20);
    ctx.fillText(widthText, x - 50, cy);
}

// Parallelogram
function drawParallelogram(ctx, cx, cy, dim) {
    const base = (dim.base || 10) * 8;
    const height = (dim.height || 6) * 8;
    const skew = 30;
    
    ctx.beginPath();
    ctx.moveTo(cx - base/2 + skew, cy - height/2);
    ctx.lineTo(cx + base/2 + skew, cy - height/2);
    ctx.lineTo(cx + base/2 - skew, cy + height/2);
    ctx.lineTo(cx - base/2 - skew, cy + height/2);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
    
    // Labels
    const baseText = dim.base ? `base = ${dim.base} cm` : 'base = ? cm';
    const heightText = dim.height ? `height = ${dim.height} cm` : 'height = ? cm';
    
    ctx.fillStyle = '#000';
    ctx.fillText(baseText, cx, cy + height/2 + 20);
    ctx.fillText(heightText, cx - base/2 - 60, cy);
}

// Trapezoid
function drawTrapezoid(ctx, cx, cy, dim) {
    const a = (dim.parallel_side_a || 8) * 8;
    const b = (dim.parallel_side_b || 12) * 8;
    const height = (dim.height || 6) * 8;
    
    ctx.beginPath();
    ctx.moveTo(cx - b/2, cy + height/2);
    ctx.lineTo(cx + b/2, cy + height/2);
    ctx.lineTo(cx + a/2, cy - height/2);
    ctx.lineTo(cx - a/2, cy - height/2);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
    
    // Labels
    const aText = dim.parallel_side_a ? `a = ${dim.parallel_side_a} cm` : 'a = ? cm';
    const bText = dim.parallel_side_b ? `b = ${dim.parallel_side_b} cm` : 'b = ? cm';
    const heightText = dim.height ? `height = ${dim.height} cm` : 'height = ? cm';
    
    ctx.fillStyle = '#000';
    ctx.fillText(aText, cx, cy - height/2 - 15);
    ctx.fillText(bText, cx, cy + height/2 + 20);
    ctx.fillText(heightText, cx - b/2 - 50, cy);
}

// Rhombus
function drawRhombus(ctx, cx, cy, dim) {
    const d1 = (dim.diagonal1 || 10) * 8;
    const d2 = (dim.diagonal2 || 8) * 8;
    
    ctx.beginPath();
    ctx.moveTo(cx, cy - d2/2);
    ctx.lineTo(cx + d1/2, cy);
    ctx.lineTo(cx, cy + d2/2);
    ctx.lineTo(cx - d1/2, cy);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
    
    // Draw diagonals
    ctx.beginPath();
    ctx.strokeStyle = '#d32f2f';
    ctx.setLineDash([5, 5]);
    ctx.moveTo(cx, cy - d2/2);
    ctx.lineTo(cx, cy + d2/2);
    ctx.moveTo(cx - d1/2, cy);
    ctx.lineTo(cx + d1/2, cy);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.strokeStyle = '#1976d2';
    
    // Labels
    const d1Text = dim.diagonal1 ? `d1 = ${dim.diagonal1} cm` : 'd1 = ? cm';
    const d2Text = dim.diagonal2 ? `d2 = ${dim.diagonal2} cm` : 'd2 = ? cm';
    
    ctx.fillStyle = '#000';
    ctx.fillText(d1Text, cx, cy + d2/2 + 20);
    ctx.fillText(d2Text, cx - d1/2 - 45, cy);
}

console.log('Shape renderer loaded successfully');
