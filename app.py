import phylib;
import sqlite3
from math import sqrt
import os
from Physics import Table  # Import your Table class implementation

app = (__name__)

# Create an instance of your Table class
table = Table()

#@app.route('/get-table')
def get_table():
    # Get the time parameter from the request
    time = float(request.args.get('time', 0.0))

    # Roll the table to the specified time
    new_table = table.roll(time)

    # Generate SVG representation of the table
    svg = new_table.svg()

    # Set response content type to SVG
    response = Response(svg, mimetype='image/svg+xml')

    return response

#if __name__ == '__main__':
    #app.run(debug=True)
