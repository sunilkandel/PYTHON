#Creating Weather checking program using python



import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt

#API key of weather app(OpenWeather)
API = "b1998e2014b4fa58fbb300c44b839a5f"





class WeatherApp(QWidget):
    def __init__(self):
        super().__init__ ()
        
        self.city_label = QLabel("Please! Enter Your City Name :", self) #Title
        self.city_input = QLineEdit(self)       #Show place to input anything
        self.get_weather_btn = QPushButton("Get Weather")  #Show button named Check Weather
        self.separator = QLabel("───────────────────────")
        self.separator2 = QLabel("───────────────────────")
        self.temperature_label = QLabel(self) #Print temperature label
        self.emoji_label = QLabel(self) 
        self.description_label = QLabel(self)
        
        self.initUI() #Call function initUI(self), where we set the interface for User
        
    def initUI(self):
        
        #Title of the App
        self.setWindowTitle("Python Weather App!")
        
        
        #Show them line by line (Avoiding Overlapping)
        vbox = QVBoxLayout()
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_btn)
        vbox.addWidget(self.separator)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)
        vbox.addWidget(self.separator2)
        
        
        self.setLayout(vbox)
        
        
        #Align Them in center
        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.separator.setAlignment(Qt.AlignCenter)
        self.separator.setAlignment(Qt.AlignCenter)
        self.separator2.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)
        
        
        #creating a object name to indicate each function
        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_btn.setObjectName("get_weather_btn")
        self.separator.setObjectName("separator")
        self.separator2.setObjectName("separator2")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")
        
        
        
        self.setStyleSheet(
            
            """            
            QPushButton{
                font-family:Impact;
                letter-spacing: 1.3px;
                font-size: 36px;
                border-radius: 20px;
                padding: 15px;
                margin: 20px 100px 0px 100px;
                border: 2px solid #39403b;
                background-color: #1f1a26;
                color: white;
            }
            
            QLineEdit{
                margin: 10px 30px;
                padding: 15px;
                font-family: Corbel;
                font-size: 30px;
                border: 1px solid blue;
            }            
            
            
            QLabel#city_label{
                font-family: Constantia;
                font-size: 50px;
                margin: 10px;
                font-weight: 600;
                
            }
            
            QLabel#temperature_label{
                font-family:Cambria;
                font-size: 70px;
                font-weight: 600;
                margin-top: 25px;
                
            }
            
            QLabel#separator{
                
                font-size: 50px;
                font-weight: 400;
                margin: 0px 10px;
            }
            
            QLabel#separator2{
                
                font-size: 50px;
                font-weight: 400;
                margin: 0px 10px;
            }
            
            QLabel#emoji_label{
                font-family: segoe UI emoji;
                font-size: 100px;
                font-weight: 500;
                margin-top: 40px;
                
            }
            
            QLabel#description_label{
                font-family:Cambria;
                font-size: 50px;
                font-weight: 600;
                
            }
            """    
        )
        self.get_weather_btn.clicked.connect(self.get_weather)
        
        
    def get_weather(self):
        api_key = "b1998e2014b4fa58fbb300c44b839a5f"
        city_name = self.city_input.text()
        
        # Get the weather of city all over the world
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}"
        
        #Get the weather of Nepal
        # country_code = "NP"
        # url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name},{country_code}&appid={api_key}"
        
        #Get the weather of any state of nepal  Ir won't work on nepal because OpenWeather doesn't have any kind of codes for any provence and subdivision
        # state_code = "	NP-P4"
        # url= f"https://api.openweathermap.org/data/2.5/weather?q={city_name},{state_code},{country_code}&appid={api_key}"
        
        try:    
            
            response = requests.get(url)
            data = response.json()
            
            response.raise_for_status()
            
            if data["cod"] == 200:
                self.display_weather(data)
                
                
            
            
        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.display_error("Error: Bad Request!\nPlease check your input.")

                case 401:
                    self.display_error("Error: Unauthorized!\nInvalid API Key.")

                case 403:
                    self.display_error("Error: Forbidden!\nAccess is denied.")

                case 404:
                    self.display_error("Error: Not Found!\nCity not found.")

                case 500:
                    self.display_error("Error: Internal Server Error!\nPlease try again later.")

                case 502:
                    self.display_error("Error: Bad Gateway!\nInvalid Response from the server.")

                case 503:
                    self.display_error("Error: Service unavailable!\nServer is down.")

                case 504:
                    self.display_error("Error: Gateway Timeout!\nNo response from the server.")
                    
                case _:
                    self.display_error("Error: HTTP Error occurred!\n",http_error)

                
            
        
        except requests.exceptions.ConnectionError:
            self.display_error("Error: Connection Error!\nPlease check your internet connection.")
            
            
        except requests.exceptions.Timeout:
            self.display_error("Error: Timeout!\nThe request timed out.")
            
            
        except requests.exceptions.TooManyRedirects:
            self.display_error("Error: Too many redirect! \nPlease check your URL.")
            
            
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Error: Request Error!\n{req_error}")
               
            
        

        
        
    def display_error(self, message):
        self.temperature_label.setStyleSheet("""
                                             font-size: 40px;
                                             color: red;
                                             ;
                                             
                                             """)
        self.temperature_label.setText(message)
        
        
        #Clear the screen of emoji and description, cuz whenever we get the weather of valid city and after that we get error then the emoji and description stays remain
        # self.emoji_label.setText("")
        # self.description_label.setText("")
        
        #OR
        
        self.emoji_label.clear()
        self.description_label.clear()
        
    
    
    def display_weather(self, data):
        self.temperature_label.setStyleSheet("font-size: 70px;")   # No need to write stylesheet again but whenever it show error message and we try again then it will show small size of letter like in error msg.
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15
        temperature_f = (temperature_k * 9/5) - 459.64
        
        weather_id = data["weather"][0]["id"]
        weather_description =(data["weather"][0]["description"])
        
        
        self.temperature_label.setText(f"{temperature_c:.0f}°C") 
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setText(f"{weather_description}")
        
    
    @staticmethod
    def get_weather_emoji(weather_id):
        if 200<= weather_id <=232:
            return "🌩️"
        
        elif 300<= weather_id <=321:
            return "🌦️"
        
        elif 500<= weather_id <=531:
            return "🌧️"
        
        elif 600<= weather_id <=622:
            return "🌨️"
        
        elif 701<= weather_id <=781:
            
            if weather_id == 701: #Mist, smoke, haze, dust, fog, sand, dust, ash, squall, tornado
                return "🌫️"
            
            elif weather_id == 711:
                return "😶‍🌫️"
            
            elif weather_id == 721:
                return "😶‍🌫️"
            
            elif weather_id == 731:
                return "💨"
            
            elif weather_id == 741:
                return "🌫️"
            
            elif weather_id == 751:
                return "💨"
            
            elif weather_id == 761:
                return "💨"
            
            elif weather_id == 762:
                return "🌋☁️"
            
            elif weather_id == 771:
                return "☁️💨"
            
            elif weather_id == 781:
                return "🌪️"
            
        
        elif weather_id == 800:
            return "☀️"
        
        elif 801 <= weather_id <=804:
            if weather_id == 801:
                return "🌤️"
            elif weather_id == 802:
                return "⛅"
            elif weather_id == 803:
                return "🌥️"
            elif weather_id == 804:
                return "☁️"
            
        else: 
            return ""
        
        
        
        
        
    
    
    
#Run this statement at first   
if __name__ == "__main__":
    App = QApplication(sys.argv)
    Weather_app = WeatherApp()  #Call the function
    Weather_app.show()      #Show the interface for brief second
    sys.exit(App.exec_())   #Allow to exit from app (Show the interface until press exit button)
        