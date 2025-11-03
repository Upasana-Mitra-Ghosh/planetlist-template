#import 

# Base Class with Encapsulation
class Planet:
    def __init__(self, name, diameter, distance, moons):
        

    def get_info(self):
        return (f"Planet Name: {self.__name}\n"
                
# Derived Classes
class Earth(Planet):
    def __init__(self):
        super().__init__("Earth", 12742, 149.6, 1)

class Mars(Planet):
  
class Jupiter(Planet):
    

# GUI Application
class PlanetApp:
    def __init__(self, master):
        self.master = master
        master.title("🌌 Space Explorer App")
      
        self.label = tk.Label(master, text="Choose a Planet", font=("Arial", 14))
        self.label.pack(pady=10)

        self.planet_var = tk.StringVar()
        self.planet_var.set("Earth")

        planets = ["Earth", "Mars", "Jupiter"]
        for p in planets:
            tk.Radiobutton(master, text=p, variable=self.planet_var, value=p).pack(anchor='w')

        tk.Button(master, text="Show Info", command=self.show_info).pack(pady=10)
        self.result = tk.Label(master, text="", font=("Arial", 12), justify="left")
        self.result.pack()

    def show_info(self):
        

# Driver Code
root = tk.Tk()
app = PlanetApp(root)
root.mainloop()
