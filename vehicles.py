# Polymorphism Example: Different vehicles, same action (move)

class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")


class Car(Vehicle):
    def move(self):
        print("🚗 The car is driving on the road.")


class Plane(Vehicle):
    def move(self):
        print("✈️ The plane is flying in the sky.")


class Boat(Vehicle):
    def move(self):
        print("🚤 The boat is sailing on the water.")


# --- Example usage ---
if __name__ == "__main__":
    # Create a list of vehicles
    vehicles = [Car(), Plane(), Boat()]

    # Call move() on each one
    for v in vehicles:
        v.move()
