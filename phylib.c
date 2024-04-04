
// phylib.c
#include "phylib.h"
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdio.h>
#include <float.h>


// Constructor functions (Part I)
//function to create a new still ball on the table
phylib_object *phylib_new_still_ball(unsigned char number, phylib_coord *pos) {  //creating a new object representing still ball on table

    //allocating memory for new phylib_object
    phylib_object *new_object = malloc(sizeof(phylib_object));
    //check if the memory allocation was successfull
    if (new_object == NULL) {
        return NULL; // Memory allocation failed
    }
    //set the type of the new_object to PHYLIB-STILL-BALL
    new_object->type = PHYLIB_STILL_BALL;
    //set the ball number
    new_object->obj.still_ball.number = number;
    //set the ball position 
    new_object->obj.still_ball.pos.x = pos->x;
    new_object->obj.still_ball.pos.y = pos->y;


    return new_object;  //returning a pointer to new still ball object
}

phylib_object *phylib_new_rolling_ball(unsigned char number, phylib_coord *pos, phylib_coord *vel, phylib_coord *acc) {
    //allocate a memory for a new rolling object
    phylib_object *new_object = malloc(sizeof(phylib_object));
    
    if (new_object == NULL) {
        return NULL; // Memory allocation failed
    }
    //setting the type of the object
    new_object->type = PHYLIB_ROLLING_BALL;
    //setting the ball number
    new_object->obj.rolling_ball.number = number;
    //setting the ball position
    new_object->obj.rolling_ball.pos.x = pos->x;
    new_object->obj.rolling_ball.pos.y = pos->y;

    //setting the ball velocity
    new_object->obj.rolling_ball.vel.x = vel->x;
    new_object->obj.rolling_ball.vel.y = vel->y;
    //setting the ball acceleration
    new_object->obj.rolling_ball.acc.x = acc->x;
    new_object->obj.rolling_ball.acc.y = acc->y;
    //returning a pointer to newly created phylib_obj
    return new_object;
}

phylib_object *phylib_new_hole(phylib_coord *pos) {
    //allocating a memory for a new hole
    phylib_object *new_object = malloc(sizeof(phylib_object));
   
    if (new_object == NULL) {
        return NULL; // Memory allocation failed
    }
    //etting the hole type
    new_object->type = PHYLIB_HOLE;
    //setting the hole position
    new_object->obj.hole.pos.x = pos->x;
    new_object->obj.hole.pos.y = pos->y;
    //returing a pointer to newly created object
    return new_object;
}

phylib_object *phylib_new_hcushion(double y) {
    //allocate a memory for a new phylib object
    phylib_object *new_object = malloc(sizeof(phylib_object));
    
    if (new_object == NULL) {
        return NULL; // Memory allocation failed
    }
    //setting the type
    new_object->type = PHYLIB_HCUSHION;
    // Transfer information into the phylib_hcushion structure within the phylib_object
    new_object->obj.hcushion.y = y;
    //returning a pointer to newly created object
    return new_object;
}

phylib_object *phylib_new_vcushion(double x) {
    //allocate a memory for a new phylib_obj
    phylib_object *new_object = malloc(sizeof(phylib_object));
    

    if (new_object == NULL) {
        return NULL; // Memory allocation failed
    }
    //setting the type of the object
    new_object->type = PHYLIB_VCUSHION;
    // Transfer information into the phylib_vcushion structure within the phylib_object
    new_object->obj.vcushion.x = x;
    //returning a pointer to newly created object
    return new_object;
}

phylib_table *phylib_new_table(void) {
    phylib_table *new_table = malloc(sizeof(phylib_table));
    

    if (new_table == NULL) {
        return NULL; // Memory allocation failed
    }

    
    new_table->time = 0.0;

    // Initialize array elements to NULL
    for (int i = 0; i < PHYLIB_MAX_OBJECTS; i++) {
        new_table->object[i] = NULL;
    }

    // Assign values to the first five elements
    new_table->object[0] = phylib_new_hcushion(0.0);
    new_table->object[1] = phylib_new_hcushion(PHYLIB_TABLE_LENGTH);
    new_table->object[2] = phylib_new_vcushion(0.0);
    new_table->object[3] = phylib_new_vcushion(PHYLIB_TABLE_WIDTH);
    // Hole in the top-left corner
    new_table->object[4] = phylib_new_hole(&(phylib_coord){0.0, 0.0});
    // Hole in the top-right corner
    new_table->object[5] = phylib_new_hole(&(phylib_coord){0.0, PHYLIB_TABLE_WIDTH});
    // Hole in the bottom-left corner
    new_table->object[6] = phylib_new_hole(&(phylib_coord){0.0, PHYLIB_TABLE_LENGTH});
    // Hole in the bottom-right corner
    new_table->object[7] = phylib_new_hole(&(phylib_coord){PHYLIB_TABLE_WIDTH, 0.0});
    // Hole midway between top holes
    new_table->object[8] = phylib_new_hole(&(phylib_coord){PHYLIB_TABLE_WIDTH, PHYLIB_TABLE_WIDTH});
    // Hole midway between bottom holes
    new_table->object[9] = phylib_new_hole(&(phylib_coord){PHYLIB_TABLE_WIDTH, PHYLIB_TABLE_LENGTH});

        return new_table;
}

// Utility functions (Part II)

void phylib_copy_object(phylib_object **dest, phylib_object **src) {
    if (*src == NULL) {
        *dest = NULL;
        return;
    }

    *dest = malloc(sizeof(phylib_object));
    if (*dest == NULL) {
        return; // Memory allocation failed
    }
    


    memcpy(*dest, *src, sizeof(phylib_object));

}


phylib_table *phylib_copy_table(phylib_table *table) {
    phylib_table *new_table = malloc(sizeof(phylib_table));
    if (table == NULL) {
        return NULL;
    }

    if (new_table == NULL) {
        return NULL; // Memory allocation failed
    }
    

    new_table->time = table->time;

    for (int i = 0; i < PHYLIB_MAX_OBJECTS; i++) {
        phylib_copy_object(&(new_table->object[i]), &(table->object[i]));


    }
   
    return new_table;
}





void phylib_add_object(phylib_table *table, phylib_object *object) {
    // uses a loop to iterate over each element in the object array of the table.
    for (int i = 0; i < PHYLIB_MAX_OBJECTS; i++) {
        //checks if the current element is NULL, 
        if (table->object[i] == NULL) {
             //assigns the address of the new object to that array element 
            table->object[i] = object;
            break;
        }
    }
}

void phylib_free_table(phylib_table *table) {
     // Iterate over every element in the object array of the table
    for (int i = 0; i < PHYLIB_MAX_OBJECTS; i++) {
        // Check if the current element is not NULL
        if (table->object[i] != NULL) {
            
            // Free the memory allocated for the current object
            free(table->object[i]);
            table->object[i] = NULL;  
        }
    }
    // Free the memory allocated for the table itself
    free(table);
}


phylib_coord phylib_sub(phylib_coord c1, phylib_coord c2) {
    //declares a new structure
    phylib_coord result;
    // Calculates the difference between the x values of c1 and c2 and assigns it to the x component of the result structure.
    result.x = c1.x - c2.x;
    //Calculates the difference between the y values of c1 and c2 and assigns it to the y component of the result structure.
    result.y = c1.y - c2.y;
    //result structure containing the differences of c1 and c2
    return result;
}

double phylib_length(phylib_coord c) {
    // Calculate the length using Pythagorean theorem and sqrt function
    return sqrt(c.x * c.x + c.y * c.y);
}

double phylib_dot_product(phylib_coord a, phylib_coord b) {
    //calculates the dot product
    return a.x * b.x + a.y * b.y;
}

double phylib_distance(phylib_object *obj1, phylib_object *obj2) {
    
    // Check if obj1 is a PHYLIB_ROLLING_BALL
    if (obj1->type != PHYLIB_ROLLING_BALL) {

        return -1.0;
    }

    // Extract positions of obj1 and obj2
    phylib_coord pos1 = obj1->obj.rolling_ball.pos;
    phylib_coord pos2;

    // Calculate distance based on the type of obj2
    switch (obj2->type) {
    case PHYLIB_STILL_BALL:
        pos2 = obj2->obj.rolling_ball.pos;
        return phylib_length(phylib_sub(pos1, pos2)) - PHYLIB_BALL_DIAMETER;
        
        
    case PHYLIB_ROLLING_BALL:
        pos2 = obj2->obj.rolling_ball.pos;
        return phylib_length(phylib_sub(pos1, pos2)) - PHYLIB_BALL_DIAMETER;
       break;
        

    case PHYLIB_HOLE:
        pos2 = obj2->obj.hole.pos;
        return phylib_length(phylib_sub(pos1, pos2)) - PHYLIB_HOLE_RADIUS;
        
        

    case PHYLIB_HCUSHION:
        return fabs(pos1.y - obj2->obj.hcushion.y) - PHYLIB_BALL_RADIUS;
        
        

    case PHYLIB_VCUSHION:
        return fabs(pos1.x - obj2->obj.vcushion.x) - PHYLIB_BALL_RADIUS;
        
        

    default:
        return -1.0; // Return -1.0 for an invalid type of obj2

}

}

// Dynamics functions (Part III)


// Update the rolling ball after a period of time
void phylib_roll(phylib_object *new, phylib_object *old, double time)
{   
   
    // Check if both new and old are PHYLIB_ROLLING_BALLs
    if (new->type != PHYLIB_ROLLING_BALL || old->type != PHYLIB_ROLLING_BALL)
    {
        return; // Do nothing if not rolling balls
    }
        
        //new->obj.rolling_ball.acc.x = 0.0;
        //new->obj.rolling_ball.acc.y = 0.0;

    
   
    // Calculate new position 
    new->obj.rolling_ball.pos.x = old->obj.rolling_ball.pos.x + old->obj.rolling_ball.vel.x * time + 0.5 * old->obj.rolling_ball.acc.x * time * time;
    new->obj.rolling_ball.pos.y = old->obj.rolling_ball.pos.y + old->obj.rolling_ball.vel.y * time + 0.5 * old->obj.rolling_ball.acc.y * time * time;

    // Calculate new velocity 
    new->obj.rolling_ball.vel.x = old->obj.rolling_ball.vel.x + old->obj.rolling_ball.acc.x * time;
    new->obj.rolling_ball.vel.y = old->obj.rolling_ball.vel.y + old->obj.rolling_ball.acc.y * time;

    

    // Check if velocities change sign and reset corresponding values if needed
    if ((old->obj.rolling_ball.vel.x * new->obj.rolling_ball.vel.x) < 0)
    {
        
        new->obj.rolling_ball.vel.x = 0;
        new->obj.rolling_ball.acc.x = 0;
    }

    if ((old->obj.rolling_ball.vel.y * new->obj.rolling_ball.vel.y) < 0)
    {
        
        new->obj.rolling_ball.vel.y = 0;
        new->obj.rolling_ball.acc.y = 0;
    }
      
   
}

// Check if a rolling ball has stopped and convert it to a still ball
unsigned char phylib_stopped(phylib_object *object) {
    // Check if the object is a PHYLIB_ROLLING_BALL
    if (object->type == PHYLIB_ROLLING_BALL) {
        // Calculate the speed (length of velocity)
        double speed = phylib_length(object->obj.rolling_ball.vel);

        // Check if the speed is less than PHYLIB_VEL_EPSILON
        if (speed < PHYLIB_VEL_EPSILON) {

            int number = object->obj.rolling_ball.number;
            double x = object->obj.rolling_ball.pos.x;
            double y = object->obj.rolling_ball.pos.y;

            object->type = PHYLIB_STILL_BALL;
            object->obj.still_ball.number = number;
            object->obj.still_ball.pos.x = x;
            object->obj.still_ball.pos.y = y;
            return 1; // Ball has stopped and converted
        }
    }

    return 0; // Ball has not stopped
}
void phylib_bounce(phylib_object **a, phylib_object **b) {
    // Check if a is a ROLLING_BALL
    
    if ((*a)->type != PHYLIB_ROLLING_BALL) {
        return; // Do nothing if not a ROLLING_BALL
    }
    

    // Switch based on the type of object b
    switch ((*b)->type) {
        
        
        case PHYLIB_HCUSHION:
            // Reverse y velocity and y acceleration of ball a
            (*a)->obj.rolling_ball.vel.y = -(*a)->obj.rolling_ball.vel.y;
            (*a)->obj.rolling_ball.acc.y = -(*a)->obj.rolling_ball.acc.y;
            
            break;

        case PHYLIB_VCUSHION:
            // Reverse x velocity and x acceleration of ball a
            (*a)->obj.rolling_ball.vel.x = -(*a)->obj.rolling_ball.vel.x;
            (*a)->obj.rolling_ball.acc.x = -(*a)->obj.rolling_ball.acc.x;
            
            break;

        case PHYLIB_HOLE:
            // Free memory of a and set it to NULL
            free(*a);
            *a = NULL;
            
            break;

        case PHYLIB_STILL_BALL:
            // Upgrade STILL_BALL to ROLLING_BALL and proceed to CASE 
            // unsigned char ballNumber = (*b)->obj.still_ball.number;
            // Set the type to PHYLIB_ROLLING_BALL
            (*b)->type = PHYLIB_ROLLING_BALL;

            // Set the ball number for the ROLLING_BALL
            (*b)->obj.rolling_ball.number = (*b)->obj.still_ball.number;

            // Set your  initial position for the ROLLING_BALL
            (*b)->obj.rolling_ball.pos.x = (*b)->obj.still_ball.pos.x;
            (*b)->obj.rolling_ball.pos.y = (*b)->obj.still_ball.pos.y;
            // Set your  initial velocity for the ROLLING_BALL
            (*b)->obj.rolling_ball.vel.x = 0;
            (*b)->obj.rolling_ball.vel.y = 0;
            // Set your  initial acceleration for the ROLLING_BALL
            (*b)->obj.rolling_ball.acc.x = 0;
            (*b)->obj.rolling_ball.acc.y = 0;
            
            

        case PHYLIB_ROLLING_BALL: {
            
            // Compute position difference r_ab and relative velocity v_rel
            
            phylib_coord r_ab = phylib_sub((*a)->obj.rolling_ball.pos, (*b)->obj.rolling_ball.pos);
            phylib_coord v_rel = phylib_sub((*a)->obj.rolling_ball.vel, (*b)->obj.rolling_ball.vel);
            
            // Calculate the normal vector n
            double length_r_ab = phylib_length(r_ab);
            phylib_coord n = {r_ab.x / length_r_ab, r_ab.y / length_r_ab};

            // Calculate dot product v_rel_n
            double v_rel_n = v_rel.x * n.x + v_rel.y * n.y;
            
            // Update velocities based on the collision formula
            (*a)->obj.rolling_ball.vel.x -= v_rel_n * n.x;
            (*a)->obj.rolling_ball.vel.y -= v_rel_n * n.y;
            (*b)->obj.rolling_ball.vel.x += v_rel_n * n.x;
            (*b)->obj.rolling_ball.vel.y += v_rel_n * n.y;

            // Calculate speeds
            double speed_a = phylib_length((*a)->obj.rolling_ball.vel);
            double speed_b = phylib_length((*b)->obj.rolling_ball.vel);

            // Check if speed is greater than PHYLIB_VEL_EPSILON
            if (speed_a > PHYLIB_VEL_EPSILON) {
               
                // Set acceleration of ball a
                (*a)->obj.rolling_ball.acc.x = -(*a)->obj.rolling_ball.vel.x / speed_a * PHYLIB_DRAG;
                (*a)->obj.rolling_ball.acc.y = -(*a)->obj.rolling_ball.vel.y / speed_a * PHYLIB_DRAG;
            }
            else {
                (*a)->obj.rolling_ball.acc.x = 0.0;
                (*a)->obj.rolling_ball.acc.y = 0.0;
            }

            if (speed_b > PHYLIB_VEL_EPSILON) {
            
                // Set acceleration of ball b
                (*b)->obj.rolling_ball.acc.x = -(*b)->obj.rolling_ball.vel.x / speed_b * PHYLIB_DRAG;
                (*b)->obj.rolling_ball.acc.y = -(*b)->obj.rolling_ball.vel.y / speed_b * PHYLIB_DRAG;
            }
            else{
                (*b)->obj.rolling_ball.acc.x = 0.0;
                (*b)->obj.rolling_ball.acc.y = 0.0;

            }
            

            break; // End of CASE 5
        }
    }
}


unsigned char phylib_rolling(phylib_table *t) {
    unsigned char count = 0;

    // Ensure that t is not NULL
    if (t == NULL) {
        return count;
    }

    // Iterate over the valid range of indices for the object array
    for (int i = 0; i < PHYLIB_MAX_OBJECTS; i++) {
         if (t->object[i] != NULL) {
            
            // Check if the object is not NULL and is of type PHYLIB_ROLLING_BALL
            if (t->object[i]->type == PHYLIB_ROLLING_BALL) {
                count++;
            }
        }
    }
    

    return count;
}
phylib_table *phylib_segment(phylib_table *table) {
    // Check if there are no ROLLING_BALLs on the table
    if (!phylib_rolling(table)) {
        
        return NULL;
    }

    // Create a copy of the table
    phylib_table *segmentTable = phylib_copy_table(table);
    if (segmentTable == NULL) {
         
        return NULL;
    }

    // Initialize time to PHYLIB_SIM_RATE
    double currentTime = PHYLIB_SIM_RATE;

    while (currentTime < PHYLIB_MAX_TIME) {
       
        for (int i = 0; i < PHYLIB_MAX_OBJECTS; i++) {
            if (segmentTable->object[i] != NULL &&
                segmentTable->object[i]->type == PHYLIB_ROLLING_BALL) {

                // Apply phylib_roll with the current time to each ROLLING_BALL
                phylib_roll( segmentTable->object[i], table->object[i],currentTime);   
                
            }
        }

        segmentTable->time = table->time + currentTime;

        // Check for collisions and apply phylib_bounce function
        for (int j = 0; j < PHYLIB_MAX_OBJECTS; j++) {
            if (segmentTable->object[j] != NULL &&
                segmentTable->object[j]->type == PHYLIB_ROLLING_BALL) {
                        // Check if the ROLLING_BALL has stopped
                if (phylib_stopped(segmentTable->object[j])) {
                    return segmentTable;
                }
                for (int i = 0; i < PHYLIB_MAX_OBJECTS; i++) {

                    if (segmentTable->object[i]!=NULL && i!=j){
                        
                        double distance = phylib_distance(segmentTable->object[j], segmentTable->object[i]);
                        if (distance < 0.0) {
                            phylib_bounce(&(segmentTable->object[j]), &(segmentTable->object[i]));
                            
                            return segmentTable;
                            
                        }

                    }
                    
                    
                }
            }
        }
                
        currentTime = currentTime + PHYLIB_SIM_RATE;
        // // Check if any ROLLING_BALL has stopped
        // if (!phylib_rolling(segmentTable)) {
        //     break;
        // }
    }
   
    // Set the final time in the segmentTable
    // segmentTable->time = table->time + currentTime;
    

    return segmentTable;
}



char *phylib_object_string( phylib_object *object){
    static char string[80];
        if (object==NULL)
        {
        snprintf( string, 80, "NULL;" );
        return string;
        }
    switch (object->type){
        case PHYLIB_STILL_BALL:
            snprintf( string, 80,"STILL_BALL (%d,%6.1lf,%6.1lf)",
            object->obj.still_ball.number,
            object->obj.still_ball.pos.x,
            object->obj.still_ball.pos.y );
            break;
         case PHYLIB_ROLLING_BALL:
            snprintf( string, 80,"ROLLING_BALL (%d,%6.1lf,%6.1lf,%6.1lf,%6.1lf,%6.1lf,%6.1lf)",
            object->obj.rolling_ball.number,
            object->obj.rolling_ball.pos.x,
            object->obj.rolling_ball.pos.y,
            object->obj.rolling_ball.vel.x,
            object->obj.rolling_ball.vel.y,
            object->obj.rolling_ball.acc.x,
            object->obj.rolling_ball.acc.y );
            break;
        case PHYLIB_HOLE:
            snprintf( string, 80,
            "HOLE (%6.1lf,%6.1lf)",
            object->obj.hole.pos.x,
            object->obj.hole.pos.y );
            break;
        case PHYLIB_HCUSHION:
            snprintf( string, 80,
            "HCUSHION (%6.1lf)",
            object->obj.hcushion.y );
            break;
        case PHYLIB_VCUSHION:
            snprintf( string, 80,
            "VCUSHION (%6.1lf)",
            object->obj.vcushion.x );
            break;
    }
    return string;
}

