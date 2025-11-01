# implementing the flyweight pattern

class GameFlyweight:
    # intrinsic properties
    def __init__(self, color: str, image_url: str):
        self.color = color
        self.image_url = image_url
        print(f"Flyweight created for: {self.color} ball with image {self.image_url}")


# Verification
if __name__ == '__main__':
    GameFlyweight(color="Red", image_url="red.png")
