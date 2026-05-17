import matplotlib.pyplot as plt

def generate_2d_plan(bedroom, hall, kitchen):
    rooms = ['Bedroom', 'Hall', 'Kitchen']
    sizes = [bedroom, hall, kitchen]

    plt.figure(figsize=(6,4))
    plt.bar(rooms, sizes)
    plt.xlabel("Rooms")
    plt.ylabel("Area (sq.ft)")
    plt.title("2D Floor Plan Representation")
    plt.savefig("static/images/2d_plan.png")
    plt.close()
