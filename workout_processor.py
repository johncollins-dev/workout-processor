# workout_processor.py

# imports
import sys
from pathlib import Path
import pandas as pd
import pdb
from config import ACCEPTED_EXTENSIONS
from data.data import Exercise, Muscle, Equipment, Adaptation, Movement, Tag
from reader import read
from builder import build_set, build_tag, build_exercise, build_line
from printer import Printer

USAGE_MESSAGE = "usage: workout-processor 'Exercise Program.xlsx"

# returns true if the filename is a File that exists
def validate_file(filename):
    p = Path(filename)
    if not (p.is_file()):
        raise FileNotFoundError
    return True

# returns the file extension of filename
def check_extension(filename):
    extension = Path(filename).suffix
    if extension not in ACCEPTED_EXTENSIONS:
        # raise a custom exception
        print("Extension not accepted")

    return extension

# run() function that basically just keeps main clean
def run(input_file):
    validate_file(input_file)
    if(check_extension(Path(input_file)) == '.xlsx'):
        print("The program recognizes the file as .xlsx")

if __name__ == "__main__":
    #sample1 = Path.cwd() / "tests" / "samples" / "Sample 1.xlsx"
    #sample2 = Path.cwd() / "tests" / "samples" / "Sample 2.xlsx"
    #sample3 = Path.cwd() / "tests" / "samples" / "Sample 3.xlsx"
    #sample4 = Path.cwd() / "tests" / "samples" / "Sample 4.xlsx"
    #if len(sys.argv) != 2:
    #    print(USAGE_MESSAGE)

    #run(sys.argv[1])
    #data = pd.read_excel(sys.argv[1], index_col=0)
    #print(data)
    #read(sample1)

    # ad hoc test for printer
    exercise1 = build_exercise('WGS', 'youtube url', 'instructions', 'description', 'yt url')
    exercise2 = build_exercise('Corner Pec Stretch', 'youtube url', 'instructions', 'description', 'yt url')
    exercise3 = build_exercise('Quad/Hamstring Stretch', 'youtube url', 'instructions', 'description', 'yt url')
    exercise4 = build_exercise('TFL Stretch', 'youtube url', 'instructions', 'description', 'yt url')
    exercise5 = build_exercise('Glute Bridge', 'youtube url', 'instructions', 'description', 'yt url')
    exercise6 = build_exercise('Shoulder Taps and Mountain Climbers', 'youtube url', 'instructions', 'description', 'yt url')
    exercise7 = build_exercise('DB Incline Press', 'youtube url', 'instructions', 'description', 'yt url')
    exercise8 = build_exercise('DB Incline Row', 'youtube url', 'instructions', 'description', 'yt url')
    exercise9 = build_exercise('BB Back Squat', '', '', '', '')
    exercise10 = build_exercise('BB Deadlift', '', '', '', '')
    exercise11 = build_exercise('MB Decline Crunch', '', '', '', '')
    exercise12 = build_exercise('MB Russian Twist', '', '', '', '')
    sets1 = [build_set('Set 1', 8, 0, 0.0, 'slow', 0)]  #wgs
    sets2 = [build_set('Set 1', 8, 0, 0.0, 'slow', 0)]  #corner pec stretch
    sets3 = [build_set('Set 1', 8, 0, 0.0, 'slow', 0)]  #quad/hamstring
    sets4 = [build_set('Set 1', 8, 0, 0.0, 'slow', 0)]  #TFL
    sets5 = [build_set('Set 1', 8, 0, 0.0, 'slow', 0)]  #glute bridge
    sets6 = [build_set('Set 1', 8, 0, 0.0, 'slow', 0)]  #shoulder taps mountain climbers

    # db incline press
    sets7 = [
            build_set('Set 1', 8, 40.0, 0.0, 'slow', 0),
            build_set('Set 2', 8, 50.0, 0.0, 'slow', 1),
            build_set('Set 3', 8, 60.0, 0.0, 'slow', 2),
            build_set('Set 4', 8, 80.0, 0.0, 'slow', 3)
    
    ]

    # db incline row
    sets8 = [
            build_set('Set 1', 8, 45.0, 0.0, 'slow', 0),
            build_set('Set 2', 8, 55.0, 0.0, 'slow', 1),
            build_set('Set 3', 6, 60.0, 0.0, 'slow', 2),
            build_set('Set 4', 6, 65.0, 0.0, 'slow', 3)
    ]

    # bb back squat
    sets9 = [
            build_set('Set 1', 10, 60.0, 0.0, 'slow', 0),
            build_set('Set 2', 10, 70.0, 0.0, 'slow', 1),
            build_set('Set 3', 8, 80.0, 0.0, 'slow', 2),
            build_set('Set 4', 8, 85.0, 0.0, 'slow', 3)
    ]

    # bb deadlift
    sets10 = [
            build_set('Set 1', 8, 60.0, 0.0, 'slow', 0),
            build_set('Set 2', 8, 60.0, 0.0, 'slow', 1),
            build_set('Set 3', 8, 70.0, 0.0, 'slow', 2),
            build_set('Set 4', 8, 70.0, 0.0, 'slow', 3)
    ]

    # mb decline crunch
    sets11 = [
            build_set('Set 1', 12, 5, 0.0, 'slow', 0),
            build_set('Set 2', 12, 5, 0.0, 'slow', 1),
            build_set('Set 3', 12, 5, 0.0, 'slow', 2)
    ]

    # mb russian twist
    sets12 = [
            build_set('Set 1', 12, 5, 0.0, 'slow', 0),
            build_set('Set 2', 12, 5, 0.0, 'slow', 1),
            build_set('Set 3', 12, 5, 0.0, 'slow', 2)
    ]

    line1 = build_line(30, 0, exercise1, sets1)


    tags = [
            build_tag('quads'),
            build_tag('squat')
    ]
    line = build_line(30, 0, exercise, sets)
    Printer(line).write("line.html")
