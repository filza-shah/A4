import phylib;
import sqlite3
from math import sqrt
import os

################################################################################
# import constants from phylib to global varaibles
FRAME_INTERVAL = 0.01
BALL_RADIUS   = phylib.PHYLIB_BALL_RADIUS;
BALL_DIAMETER = phylib.PHYLIB_BALL_DIAMETER;
PHYLIB_HOLE_RADIUS = phylib.PHYLIB_HOLE_RADIUS;
TABLE_LENGTH = phylib.PHYLIB_TABLE_LENGTH;
TABLE_WIDTH = phylib.PHYLIB_TABLE_WIDTH;
PHYLIB_SIM_RATE = phylib.PHYLIB_SIM_RATE;
PHYLIB_VEL_EPSILON = phylib.PHYLIB_VEL_EPSILON;
PHYLIB_DRAG = phylib.PHYLIB_DRAG;
PHYLIB_MAX_TIME = phylib.PHYLIB_MAX_TIME;
MAX_OBJECTS = phylib.PHYLIB_MAX_OBJECTS ;

# add more here

################################################################################
# the standard colours of pool balls
# if you are curious check this out:  
# https://billiards.colostate.edu/faq/ball/colors/

BALL_COLOURS = [ 
    "WHITE",
    "YELLOW",
    "BLUE",
    "RED",
    "PURPLE",
    "ORANGE",
    "GREEN",
    "BROWN",
    "BLACK",
    "LIGHTYELLOW",
    "LIGHTBLUE",
    "PINK",             # no LIGHTRED
    "MEDIUMPURPLE",     # no LIGHTPURPLE
    "LIGHTSALMON",      # no LIGHTORANGE
    "LIGHTGREEN",
    "SANDYBROWN",       # no LIGHTBROWN 
    ];

################################################################################
class Coordinate( phylib.phylib_coord ):
    """
    This creates a Coordinate subclass, that adds nothing new, but looks
    more like a nice Python class.
    """
    pass;


################################################################################
class StillBall( phylib.phylib_object ):
    """
    Python StillBall class.
    """

    def __init__( self, number, pos ):
        """
        Constructor function. Requires ball number and position (x,y) as
        arguments.
        """

        # this creates a generic phylib_object
        phylib.phylib_object.__init__( self, 
                                       phylib.PHYLIB_STILL_BALL, 
                                       number, 
                                       pos, None, None, 
                                       0.0, 0.0 );
      
        # this converts the phylib_object into a StillBall class
        self.__class__ = StillBall;
    def svg(self):
        """
        Generate SVG representation of the still ball.
        """
        fill_color = BALL_COLOURS[self.obj.still_ball.number % len(BALL_COLOURS)]
        return f'<circle cx="{self.obj.still_ball.pos.x}" cy="{self.obj.still_ball.pos.y}" r="{BALL_RADIUS}" fill="{fill_color}" />\n'


    # add an svg method here
class RollingBall(phylib.phylib_object):
    """
    Python RollingBall class.
    """

    def __init__(self, number, pos, vel, acc):
        """
        Constructor function. Requires ball number, position (x,y), velocity (vx, vy), and acceleration (ax, ay) as
        arguments.
        """

        # Call the parent class constructor
        phylib.phylib_object.__init__(self,
                                       phylib.PHYLIB_ROLLING_BALL,
                                       number,
                                       pos,
                                       vel, acc,
                                       0.0,0.0)

        # Set the class to RollingBall
        self.__class__ = RollingBall
    def svg(self):
        """
        Generate SVG representation of the rolling ball.
        """
        fill_color = BALL_COLOURS[self.obj.rolling_ball.number % len(BALL_COLOURS)]
        return f'<circle cx="{self.obj.rolling_ball.pos.x}" cy="{self.obj.rolling_ball.pos.y}" r="{BALL_RADIUS}" fill="{fill_color}" />\n'
class Hole(phylib.phylib_object):
    """
    Python Hole class.
    """

    def __init__(self, pos):
        """
        Constructor function. Requires position (x,y) as arguments.
        """

        # Call the parent class constructor
        phylib.phylib_object.__init__(self,
                                       phylib.PHYLIB_HOLE,
                                       0,  # Number for hole is not applicable
                                       pos,
                                       None, None,
                                       0.0, 0.0,
                                       0, 0.0)

        # Set the class to Hole
        self.__class__ = Hole
    def svg(self):
        """
        Generate SVG representation of the hole.
        """
        return f'<circle cx="{self.obj.hole.pos.x}" cy="{self.obj.hole.pos.y}" r="{phylib.PHYLIB_HOLE_RADIUS}" fill="black" />\n'


class HCushion(phylib.phylib_object):
    """
    Python HCushion class.
    """

    def __init__(self, y):
        """
        Constructor function. Requires y-coordinate as argument.
        """

        # Call the parent class constructor
        phylib.phylib_object.__init__(self,
                                       phylib.PHYLIB_HCUSHION,
                                       0,  # Number for cushion is not applicable
                                       phylib.phylib_coord(0, y),  # Create a dummy coordinate
                                       None, None,
                                       0, 0,
                                       0, 0)

        # Set the class to HCushion
        self.__class__ = HCushion
    def svg(self):
        """
        Generate SVG representation of the horizontal cushion.
        """
        y_position = -25 if self.obj.hcushion.y== 0 else 2700
        return f'<rect width="1400" height="25" x="-25" y="{y_position}" fill="darkgreen" />\n'



class VCushion(phylib.phylib_object):
    """
    Python VCushion class.
    """

    def __init__(self, x):
        """
        Constructor function. Requires x-coordinate as argument.
        """

        # Call the parent class constructor
        phylib.phylib_object.__init__(self,
                                       phylib.PHYLIB_VCUSHION,
                                       0,  # Number for cushion is not applicable
                                       phylib.phylib_coord(x, 0),  # Create a dummy coordinate
                                       None, None,
                                       0, 0,
                                       0, 0)

        # Set the class to VCushion
        self.__class__ = VCushion
    def svg(self):
        """
        Generate SVG representation of the vertical cushion.
        """
        x_position = -25 if self.obj.vcushion.x == 0 else 1350
        return f'<rect width="25" height="2750" x="{x_position}" y="-25" fill="darkgreen" />\n'


################################################################################

class Table( phylib.phylib_table ):
    """
    Pool table class.
    """
    HEADER = """<?xml version="1.0" encoding="UTF-8" standalone="no"?>
    <!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"
    "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
    <svg width="700" height="1375" viewBox="-25 -25 1400 2750"
    xmlns="http://www.w3.org/2000/svg"
    xmlns:xlink="http://www.w3.org/1999/xlink">
    <rect width="1350" height="2700" x="0" y="0" fill="#C0D0C0" />"""

    FOOTER = "</svg>\n"

    def __init__( self ):
        """
        Table constructor method.
        This method call the phylib_table constructor and sets the current
        object index to -1.
        """
        phylib.phylib_table.__init__( self );
        self.current = -1;

    def __iadd__( self, other ):
        """
        += operator overloading method.
        This method allows you to write "table+=object" to add another object
        to the table.
        """
        self.add_object( other );
        return self;

    def __iter__( self ):
        """
        This method adds iterator support for the table.
        This allows you to write "for object in table:" to loop over all
        the objects in the table.
        """
        return self;

    def __next__( self ):
        """
        This provides the next object from the table in a loop.
        """
        self.current += 1;  # increment the index to the next object
        if self.current < MAX_OBJECTS:   # check if there are no more objects
            return self[ self.current ]; # return the latest object

        # if we get there then we have gone through all the objects
        self.current = -1;    # reset the index counter
        raise StopIteration;  # raise StopIteration to tell for loop to stop

    def __getitem__( self, index ):
        """
        This method adds item retreivel support using square brackets [ ] .
        It calls get_object (see phylib.i) to retreive a generic phylib_object
        and then sets the __class__ attribute to make the class match
        the object type.
        """
        result = self.get_object( index ); 
    
        if result==None:
            return None;
        if result.type == phylib.PHYLIB_STILL_BALL:
            result.__class__ = StillBall;
        if result.type == phylib.PHYLIB_ROLLING_BALL:
            result.__class__ = RollingBall;
        if result.type == phylib.PHYLIB_HOLE:
            result.__class__ = Hole;
        if result.type == phylib.PHYLIB_HCUSHION:
            result.__class__ = HCushion;
        if result.type == phylib.PHYLIB_VCUSHION:
            result.__class__ = VCushion;
        return result;

    def __str__( self ):
        """
        Returns a string representation of the table that matches
        the phylib_print_table function from A1Test1.c.
        """
        result = "";    # create empty string
        result += "time = %6.1f;\n" % self.time;    # append time
        for i,obj in enumerate(self): # loop over all objects and number them
            result += "  [%02d] = %s\n" % (i,obj);  # append object description
        return result;  # return the string

    def segment( self ):
        """
        Calls the segment method from phylib.i (which calls the phylib_segment
        functions in phylib.c.
        Sets the __class__ of the returned phylib_table object to Table
        to make it a Table object.
        """
        
        result = phylib.phylib_table.segment( self );
        if result:
            result.__class__ = Table;
            result.current = -1;
        return result;
    def svg(self):
        """
        Generate SVG representation of the table.
        """
        svg_string = self.HEADER  # Initialize SVG string with header
        # Add SVG representation of each object in the table
        for obj in self:
            if  obj:
              svg_string += obj.svg()
        svg_string += self.FOOTER  # Add footer to SVG string
        return svg_string;

    def roll( self, t ):
        new = Table();
        for ball in self:
            if isinstance( ball, RollingBall ):
            # create4 a new ball with the same number as the old ball
                new_ball = RollingBall( ball.obj.rolling_ball.number,
                                            Coordinate(0,0),
                                            Coordinate(0,0),
                                            Coordinate(0,0) );
                # compute where it rolls to
                phylib.phylib_roll( new_ball, ball, t );
                # add ball to table
                new += new_ball;
            if isinstance( ball, StillBall ):
                 # create a new ball with the same number and pos as the old ball
                new_ball = StillBall( ball.obj.still_ball.number,
                Coordinate( ball.obj.still_ball.pos.x,
                ball.obj.still_ball.pos.y ) );
                # add ball to table
                new += new_ball;
        # return table
        return new;
    def cueBall(self):
        for obj in self:
            if obj.type == phylib.PHYLIB_ROLLING_BALL:
              if obj.obj.rolling_ball.number == 0:
                return obj
            elif obj.type == phylib.PHYLIB_STILL_BALL: 
              if obj.obj.still_ball.number == 0:
                return obj
            # else:
        return None
   
# Database class to interact with SQLite database
class Database:
   
    def __init__(self, reset=False):
        # Check if reset flag is True, if yes, delete existing database file
        if reset:
            if os.path.exists("phylib.db"):
                os.remove("phylib.db")
        
        # Create/open a connection to the database file
        self.conn= sqlite3.connect("phylib.db")

    def createDB(self):
        with self.conn:
            cursor = self.conn.execute("""
                CREATE TABLE IF NOT EXISTS Ball (
                    BALLID INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                    BALLNO INTEGER NOT NULL,
                    XPOS FLOAT NOT NULL,
                    YPOS FLOAT NOT NULL,
                    XVEL FLOAT,
                    YVEL FLOAT
                )
            """)
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS TTable (
                    TABLEID INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                    TIME FLOAT NOT NULL
                )
            """)
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS BallTable (
                    BALLID INTEGER NOT NULL,
                    TABLEID INTEGER NOT NULL,
                    FOREIGN KEY (BALLID) REFERENCES Ball(BALLID),
                    FOREIGN KEY (TABLEID) REFERENCES TTable(TABLEID)
                )
            """)
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS Shot (
                    SHOTID INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                    PLAYERID INTEGER NOT NULL,
                    GAMEID INTEGER NOT NULL,
                    FOREIGN KEY (PLAYERID) REFERENCES Player(PLAYERID),
                    FOREIGN KEY (GAMEID) REFERENCES Game(GAMEID)
                )
            """)
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS TableShot (
                    TABLEID INTEGER NOT NULL,
                    SHOTID INTEGER NOT NULL,
                    FOREIGN KEY (TABLEID) REFERENCES TTable(TABLEID),
                    FOREIGN KEY (SHOTID) REFERENCES Shot(SHOTID)
                )
            """)
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS Game (
                    GAMEID INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                    GAMENAME VARCHAR(64) NOT NULL
                )
            """)
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS Player (
                    PLAYERID INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                    GAMEID INTEGER NOT NULL,
                    PLAYERNAME VARCHAR(64) NOT NULL,
                    FOREIGN KEY (GAMEID) REFERENCES Game(GAMEID)
                )
            """)
        # Commit the changes made to the database
        self.conn.commit()
        # Close the cursor
        cursor.close()

    def recordTableShot(self, table_id, shot_id):
        with self.conn:
            cursor = self.conn.cursor()
            cursor.execute("INSERT INTO TableShot (TABLEID, SHOTID) VALUES (?, ?)", (table_id, shot_id))
            self.conn.commit()
            cursor.close()
    def readTable(self, tableID):
        with self.conn:
            # Retrieve the time attribute from the TTable SQL table
            cursor = self.conn.execute("SELECT TIME FROM TTable WHERE TABLEID = ?", (tableID + 1,))
            table_time = cursor.fetchone()
            if table_time is None:
                return None  # If TABLEID does not exist, return None
            
            # Retrieve all balls for the given table using a single SQL SELECT statement with a JOIN clause
            cursor = self.conn.execute("""
                SELECT Ball.BALLID, Ball.BALLNO, Ball.XPOS, Ball.YPOS, Ball.XVEL, Ball.YVEL
                FROM BallTable
                JOIN Ball ON BallTable.BALLID = Ball.BALLID
                WHERE BallTable.TABLEID = ?
            """, (tableID + 1,))
            balls_data = cursor.fetchall()

            # Create a new Table object
            table = Table()

            # Set the time attribute of the table
            table.time = table_time[0]

            # Iterate over the retrieved balls data and add them to the table
            for ball_data in balls_data:
                ball_id, ball_no, xpos, ypos, xvel, yvel = ball_data
                print(xpos, ypos, xvel, yvel)
                
                position = Coordinate(xpos, ypos)
                

                # Check if the ball has velocity and instantiate as StillBall or RollingBall accordingly
                if xvel is None or yvel is None:
                    ball = StillBall(ball_no, position)
                else:
                    # Calculate acceleration for RollingBall 
                    velocity = Coordinate(float(xvel), float(yvel))
                    #Calculate speed of the ball using Pythagoras theorem
                    speed = (xvel ** 2 + yvel ** 2) ** 0.5
                    
                    # Calculate the magnitude of the acceleration due to drag
                    acceleration_magnitude = PHYLIB_DRAG * speed
                    
                    # Calculate the direction of the acceleration (opposite to the velocity vector)
                    acceleration_direction = Coordinate(-xvel / speed, -yvel / speed)
                    
                    # Calculate the acceleration vector
                    acceleration = Coordinate(
                        acceleration_direction.x * acceleration_magnitude,
                        acceleration_direction.y * acceleration_magnitude
                    )
                    ball = RollingBall(ball_no, position, velocity, acceleration)

                table += ball  # Add the ball to the table

        # Commit the changes made to the database
        self.conn.commit()

        # Close the cursor
        cursor.close()

        return table


    def writeTable(self, table):
        cursor = self.conn.cursor()
        
        # Insert time attribute of the table into TTable table
        cursor.execute("INSERT INTO TTable (TIME) VALUES (?)", (table.time,))
        table_id = cursor.lastrowid
        print("TABLE ID: ", table_id, "LAST ROW: ", cursor.lastrowid)
        

        # Iterate over each ball in the table and insert its data into Ball and BallTable tables
        for ball in table:
            if ball is not None:
                added = False
                # Insert data for rolling_ball objects
                if isinstance(ball,RollingBall):

                    #print("Adding rolling ball: ", ball)
                    cursor.execute("""
                        INSERT INTO Ball (BALLNO, XPOS, YPOS, XVEL, YVEL) 
                        VALUES (?, ?, ?, ?, ?)
                    """, (ball.obj.rolling_ball.number, ball.obj.rolling_ball.pos.x, 
                        ball.obj.rolling_ball.pos.y, ball.obj.rolling_ball.vel.x, 
                        ball.obj.rolling_ball.vel.y))
                    
                    added=True
                # Insert data for still_ball objects
                elif isinstance(ball, StillBall):

                    #print("Adding still ball #", ball.obj.rolling_ball.number)
                    cursor.execute("""
                        INSERT INTO Ball (BALLNO, XPOS, YPOS) 
                        VALUES (?, ?, ?)
                    """, (ball.obj.still_ball.number, ball.obj.still_ball.pos.x, 
                        ball.obj.still_ball.pos.y))

                    added=True
                    

                if added:
                    # Get the last inserted row id (BALLID)
                    ball_id = cursor.lastrowid
                        
                    # Insert mapping between BALLID and TABLEID
                    cursor.execute("INSERT INTO BallTable (BALLID, TABLEID) VALUES (?, ?)", 
                                (ball_id, table_id))

        # Commit changes and close cursor
        self.conn.commit()
        cursor.close()

        # Return the autoincremented TABLEID value minus 1
        print("2. TABLE ID: ", table_id - 1, "LAST ROW: ", cursor.lastrowid)
        return table_id - 1


    def close(self):
        # Commit any pending changes to the database
        self.conn.commit()
        
        # Close the connection
        self.conn.close()
    def getGame(self, gameID):
        with self.conn:
            cursor = self.connection.execute("""
                SELECT GAMEID, GAMENAME, PLAYER1NAME, PLAYER2NAME FROM Game WHERE GAMEID = ?
            """, (gameID + 1,))
            game_data = cursor.fetchone()
            if game_data is None:
                return None
            
            game_id, game_name, player1_name, player2_name = game_data
            game = Game(gameID=game_id - 1, gameName=game_name, player1Name=player1_name, player2Name=player2_name)

            # Commit changes and close cursor
            self.conn.commit()
            cursor.close()
            return game

    def setGame(self, gameName, player1Name, player2Name):
        cursor = self.conn.cursor()

        # Insert gameName into Game table if not already present
        cursor.execute("INSERT INTO Game (GAMENAME) VALUES (?)", (gameName,))

        # Get the GAMEID for the provided gameName
        cursor.execute("SELECT GAMEID FROM Game WHERE GAMENAME = ?", (gameName,))
        gameID = cursor.fetchone()[0]

        # Check if player1Name exists in the Player table
        cursor.execute("SELECT PLAYERID FROM Player WHERE PLAYERNAME = ?", (player1Name,))
        player1ID = cursor.fetchone()
        if player1ID is None:
            # Insert player1Name into Player table with the corresponding GAMEID
            cursor.execute("INSERT INTO Player (PLAYERNAME, GAMEID) VALUES (?, ?)", (player1Name, gameID))
            player1ID = cursor.lastrowid
        else:
            player1ID = player1ID[0]

        # Check if player2Name exists in the Player table
        cursor.execute("SELECT PLAYERID FROM Player WHERE PLAYERNAME = ?", (player2Name,))
        player2ID = cursor.fetchone()
        if player2ID is None:
            # Insert player2Name into Player table with the corresponding GAMEID
            cursor.execute("INSERT INTO Player (PLAYERNAME, GAMEID) VALUES (?, ?)", (player2Name, gameID))
            player2ID = cursor.lastrowid
        else:
            player2ID = player2ID[0]

        # Commit changes and close cursor
        self.conn.commit()
        cursor.close()

        

    def newShot(self, gameName, playerName):
        
            cursor = self.conn.cursor()
            cursor.execute("""
                SELECT PLAYERID FROM Player WHERE PLAYERNAME = ? AND GAMEID = (
                    SELECT GAMEID FROM Game WHERE GAMENAME = ?
                )
            """, (playerName, gameName))
            player_id = cursor.fetchone()
            if player_id is None:
                raise ValueError("Player not found in the game")
            
            cursor.execute("""
                INSERT INTO Shot (PLAYERID, GAMEID) VALUES (?, (
                    SELECT GAMEID FROM Game WHERE GAMENAME = ?
                ))
            """, (player_id[0], gameName))
            shot_id = cursor.lastrowid

            self.conn.commit()
            cursor.close()

            return shot_id
    
class Game:
    def __init__(self, gameID=None, gameName=None, player1Name=None, player2Name=None):
        if gameID is not None and all(arg is None for arg in [gameName, player1Name, player2Name]):
            # First constructor version
            self.db = Database(reset=True)
            self.db.createDB()
            game_data = self.db.getGame(gameID + 1)  # Adding 1 to gameID as SQL starts numbering from 1
            if game_data is None:
                raise ValueError("Game with the provided ID does not exist")
            self.gameID = game_data[0]
            self.gameName = game_data[1]
            self.player1Name = game_data[2]
            self.player2Name = game_data[3]
        elif gameID is None and isinstance(gameName, str) and isinstance(player1Name, str) and isinstance(player2Name, str):
            # Second constructor version
            self.db = Database(reset=True)
            self.db.createDB()
            self.gameID = self.db.setGame(gameName, player1Name, player2Name)
            self.gameName = gameName
            self.player1Name = player1Name
            self.player2Name = player2Name
        else:
            raise TypeError("Invalid combination of arguments provided to the constructor")

    
    def shoot(self, gameName, playerName, table, xvel, yvel):
        # Add a new entry to the Shot table for the current game and player
        db = Database()
        shot_id = db.newShot(gameName, playerName)

        # Find the cue ball
        cue_ball = table.cueBall()

        if cue_ball:
            cue_ball.obj.still_ball.number = 0
            # Retrieve the current position of the cue ball
            xpos = cue_ball.obj.still_ball.pos.x
            ypos = cue_ball.obj.still_ball.pos.y
            #print ("CUE BALL X: ", xpos, "CUE BALL Y: ", ypos)

            # Set the type attribute of the cue ball to phylib.ROLLING_BALL
            cue_ball.type = phylib.PHYLIB_ROLLING_BALL

            # Set the position attributes
            cue_ball.obj.rolling_ball.pos.x = xpos
            cue_ball.obj.rolling_ball.pos.y = ypos

            # Set the velocity attributes
            cue_ball.obj.rolling_ball.vel.x = xvel
            cue_ball.obj.rolling_ball.vel.y = yvel

            
            # Calculate speed of the cue ball
            speed_cue_ball = sqrt(xvel**2 + yvel**2)

            # Check if speed is greater than PHYLIB_VEL_EPSILON
            if speed_cue_ball > PHYLIB_VEL_EPSILON:
                # Set acceleration of the cue ball
                cue_ball.obj.rolling_ball.acc.x = -xvel / speed_cue_ball * PHYLIB_DRAG
                cue_ball.obj.rolling_ball.acc.y = -yvel / speed_cue_ball * PHYLIB_DRAG
            else:
                cue_ball.obj.rolling_ball.acc.x = 0.0
                cue_ball.obj.rolling_ball.acc.y = 0.0

            # Call segment method from A2
            segment = table.segment()
            

            
        while segment is not None:
            # Determine the length of the segment in seconds
            segment_length = int((segment.time - table.time) / FRAME_INTERVAL)
            
            print("SEG LENGTH:", segment_length, "SEG TIME: ", segment.time, "TABLE TIME: ", table.time)

            # Loop over the segment length
            for i in range(segment_length):
                #print("w")
                # Multiply the integer by FRAME_INTERVAL and pass it to the roll method
                new_table = table.roll(i * FRAME_INTERVAL)

                # Set the time of the returned table
                new_table.time = table.time + (i * FRAME_INTERVAL)

                # Save the table using writeTable to the database
                table_id = self.db.writeTable(new_table)

                # Record the table in the TableShot
                #print("SHOT ID: ", shot_id, "TABLE ID: ", table_id)
                self.db.recordTableShot(shot_id, table_id)

            # Move to the next segment
            table = segment
            segment = table.segment()

        return shot_id

        

    