light=(input("enter the color of traffic light\n"))
light=light.lower()
if light!="red" and light!="yellow" and light!="green":
    print("please enter a valid color")
else:
    if light=="red":
        print("stop")
    elif light=="yellow":
        print("ready")
    elif light=="green":
        print("go")