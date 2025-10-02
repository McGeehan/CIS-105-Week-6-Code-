# A small example demonstrating Python imports and how to use them.
# An import brings names (modules, functions, classes) from other files/packages
# into the current module so you can reuse code without rewriting it.

import math                     # import the whole module; use with module.name
from datetime import datetime   # import a specific name directly
import json as json_lib          # import and give it a local alias

def area_of_circle(radius):
    # use math imported above; math.pi provides the constant π
    return math.pi * (radius ** 2)

def timestamped_payload(value):
    # use datetime to get a timestamp, json to serialize a payload
    payload = {
        "time": datetime.now().isoformat(),
        "value": value
    }
    return json_lib.dumps(payload)

if __name__ == "__main__":
    r = 3.5
    print("Area for radius", r, "=", area_of_circle(r))
    print("Payload:", timestamped_payload({"radius": r, "area": area_of_circle(r)}))