"""This file acts as the main module for this script."""

import traceback
import adsk.core
import adsk.fusion


# Initialize the global variables for the Application and UserInterface objects.
app = adsk.core.Application.get()
ui  = app.userInterface

def create_dot(sketch, x,y, rad=0.5):
            sketch.sketchPoints.add(adsk.core.Point3D.create(x,y,0))

scale = 0.02 #mm per pixel


def run(_context: str):
    """This function is called by Fusion when the script is run."""

    try:
        # Your code goes here.

        design = adsk.fusion.Design.cast(app.activeProduct)
        rootComp = design.rootComponent
        sketches = rootComp.sketches
        xyPlane = rootComp.xYConstructionPlane
        sketch = sketches.add(xyPlane)
        
        x=[]
        y=[]

        #data file is a txt file with 2 columns (x,y) separated by a comma

        with open('C:\\Users\\pczjo\\OneDrive - The University of Nottingham\\code\\Fusion script\\output.txt', 'r') as f:
            for line in f.readlines():
                coords = line.split(',')
                x.append(float(coords[0])*scale)
                y.append(float(coords[1])*scale)
        
        x_av = sum(x)/len(x)
        y_av = sum(y)/len(y)

        for i in range (len(x)):
            create_dot(sketch, x[i]-x_av, y[i]-y_av)

        ui.messageBox(f'"{app.activeDocument.name}" is the active Document.')
    except:  
        app.log(f'Failed:\n{traceback.format_exc()}')