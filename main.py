# import statements
import requests
import json

# Get user input for city name
user_input = input("Please enter a city: ").lower()

URL = "https://jsonplaceholder.typicode.com/users"
# fetches data from an API and filters it based on user input
class Filtering_through_data:
    def __init__(self, url):
        self.url = url
        self.data = None
        self.json_data = []
        self.filtered = []

# Fetch data from the URL    
    def fetching_data(self):
        
        self.r = requests.get(self.url, timeout=5)
        
        if self.r.status_code == 200:
            self.json_data = self.r.json()
            self.clear_json_data = json.dumps(self.json_data, indent=4)
    
        else:
            return f"failed to retrieve data, {self.r.status_code}"

# Filter data based on user input
    def filtering_by_city(self,user_input):
        self.filtered = [
             # looks for a specific city in the address field of each user       
        user for user in self.json_data
        if user['address']['city'].lower() == user_input.lower()
        ]
        return self.filtered  
            
# Show the filtered data        
    def show_data(self):
        nice_data = json.dumps(self.filtered, indent=4)
        if self.json_data:
            if self.filtered:
                return nice_data
            else:
                return "No data found for the specified city."
        
       # else:
            print("No data fetched yet ")
        

# all running code here    
a = Filtering_through_data("https://jsonplaceholder.typicode.com/users")
a.fetching_data()
a.filtering_by_city(user_input)
debuggers_view = a.show_data()
print(debuggers_view)
