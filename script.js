$(document).ready(function() {
    var svgNS = "http://www.w3.org/2000/svg";
    var svg = document.getElementById("pool-table");
    var cueBall;
    var line;

    // Function to create a line from the cue ball to the mouse position
    function createLine(x1, y1, x2, y2) {
        if (line) {
            svg.removeChild(line);
        }
        line = document.createElementNS(svgNS, "line");
        line.setAttributeNS(null, "x1", x1);
        line.setAttributeNS(null, "y1", y1);
        line.setAttributeNS(null, "x2", x2);
        line.setAttributeNS(null, "y2", y2);
        line.setAttributeNS(null, "class", "stroke-line");
        svg.appendChild(line);
    }

    // Function to handle mouse move event
    function handleMouseMove(event) {
        var rect = svg.getBoundingClientRect();
        var mouseX = event.clientX - rect.left;
        var mouseY = event.clientY - rect.top;
        createLine(cueBall.getAttribute("cx"), cueBall.getAttribute("cy"), mouseX, mouseY);
    }

    // Function to handle mouse up event
    function handleMouseUp(event) {
        var rect = svg.getBoundingClientRect();
        var mouseX = event.clientX - rect.left;
        var mouseY = event.clientY - rect.top;

        // Calculate velocity components
        var cueBallX = parseFloat(cueBall.getAttribute("cx"));
        var cueBallY = parseFloat(cueBall.getAttribute("cy"));
        var velocityX = mouseX - cueBallX;
        var velocityY = mouseY - cueBallY;

        // Make the shot (you need to implement this function)
        makeShot(velocityX, velocityY);

        // Remove the line
        svg.removeChild(line);

        // Remove event listeners
        svg.removeEventListener("mousemove", handleMouseMove);
        svg.removeEventListener("mouseup", handleMouseUp);
    }

    // Function to handle mouse down event on the cue ball
    function handleMouseDown(event) {
        // Check if the clicked element is the cue ball
        if (event.target === cueBall) {
            var rect = svg.getBoundingClientRect();
            var mouseX = event.clientX - rect.left;
            var mouseY = event.clientY - rect.top;

            // Add event listeners for mouse move and mouse up events
            svg.addEventListener("mousemove", handleMouseMove);
            svg.addEventListener("mouseup", handleMouseUp);
        }
    }

    // Function to initialize the pool table
    function initializeTable() {
        // Assuming you retrieve the SVG content from the server using AJAX
        $.get("/animate_shot", function(svgContent) {
            svg.innerHTML = svgContent;
            // Retrieve the cue ball
            cueBall = document.getElementById("cue-ball");
            // Add event listener for mouse down event on the cue ball
            cueBall.addEventListener("mousedown", handleMouseDown);
        });
    }

    // Initialize the pool table when the document is ready
    initializeTable();
});
