// phylib.h

#ifndef PHYLIB_H
#define PHYLIB_H

// Constants
#define PHYLIB_BALL_RADIUS (28.5) // mm                   	     //radius  of the ball
#define PHYLIB_BALL_DIAMETER (2 * PHYLIB_BALL_RADIUS)     	     //diameter of the ball
#define PHYLIB_HOLE_RADIUS (2 * PHYLIB_BALL_DIAMETER)            //radius of the hole
#define PHYLIB_TABLE_LENGTH (2700.0) // mm     		             //length of the billiards table
#define PHYLIB_TABLE_WIDTH (PHYLIB_TABLE_LENGTH / 2.0) // mm     //width of the billiards table
#define PHYLIB_SIM_RATE (0.0001) // s				             //sim rate (how fast the simulation updates)
#define PHYLIB_VEL_EPSILON (0.01) // mm/s			             //a small value of velocity comparisons
#define PHYLIB_DRAG (150.0) // mm/s^2
#define PHYLIB_MAX_TIME (600) // s				                 //maximum time of the simualation
#define PHYLIB_MAX_OBJECTS (26)					                 //maximum number of objects on the table

// Polymorphic object types defined as enum
//these are like the categories that can be on the billiards table
typedef enum {
    PHYLIB_STILL_BALL = 0,
    PHYLIB_ROLLING_BALL = 1,
    PHYLIB_HOLE = 2,
    PHYLIB_HCUSHION = 3,
    PHYLIB_VCUSHION = 4,
} phylib_obj;

// Structure representing a vector in 2 dimensions
//a way to represent a point into 2 dimensional space
typedef struct {
    double x;
    double y;
} phylib_coord;

// (Child) Classes representing objects on the table
//These are structures that define different types of objects on the billiards table.
//still ball
typedef struct {
    unsigned char number;
    phylib_coord pos;
} phylib_still_ball;
//rolling ball
typedef struct {
    unsigned char number;
    phylib_coord pos;
    phylib_coord vel;
    phylib_coord acc;
} phylib_rolling_ball;
//hole
typedef struct {
    phylib_coord pos;
} phylib_hole;
//horizontal cushion

typedef struct {
    double y;
} phylib_hcushion;
//vertical cushion
typedef struct {
    double x;
} phylib_vcushion;

// Polymorphic Parent Class of objects on the table
//a union that can store any of the above structures allowing flexibility
typedef union {
    phylib_still_ball still_ball;
    phylib_rolling_ball rolling_ball;
    phylib_hole hole;
    phylib_hcushion hcushion;
    phylib_vcushion vcushion;
} phylib_untyped;
//A structure representing a generic object on the billiards table. It contains an object type and the actual object.
typedef struct {
    phylib_obj type;
    phylib_untyped obj;
} phylib_object;

// Finally, the table
//A structure representing the state of the entire billiards table at a specific time.
typedef struct {
    double time;
    phylib_object *object[PHYLIB_MAX_OBJECTS];
} phylib_table;

// Function prototypes for constructor methods
phylib_object *phylib_new_still_ball(unsigned char number, phylib_coord *pos);
phylib_object *phylib_new_rolling_ball(unsigned char number, phylib_coord *pos, phylib_coord *vel, phylib_coord *acc);
phylib_object *phylib_new_hole(phylib_coord *pos);
phylib_object *phylib_new_hcushion(double y);
phylib_object *phylib_new_vcushion(double x);
phylib_table *phylib_new_table(void);
void phylib_copy_object( phylib_object **dest, phylib_object **src );
phylib_table *phylib_copy_table( phylib_table *table );
void phylib_add_object( phylib_table *table, phylib_object *object );
void phylib_free_table( phylib_table *table );
phylib_coord phylib_sub( phylib_coord c1, phylib_coord c2 );
double phylib_length( phylib_coord c );
double phylib_dot_product( phylib_coord a, phylib_coord b );
double phylib_distance( phylib_object *obj1, phylib_object *obj2 );
void phylib_roll( phylib_object *new, phylib_object *old, double time );
unsigned char phylib_stopped( phylib_object *object );
void phylib_bounce( phylib_object **a, phylib_object **b );
unsigned char phylib_rolling( phylib_table *t );
phylib_table *phylib_segment( phylib_table *table );
char *phylib_object_string(phylib_object *object);

#endif // PHYLIB_H
