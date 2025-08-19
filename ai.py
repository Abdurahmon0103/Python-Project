from google import genai
from single_news import  news
client = genai.Client(api_key="AIzaSyDCYRBoyDrNEf154YntSmY92XQvthVRO-8")
def ai():
    

        
    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=f"""{input("Ai ga savolingizni yozing:")}"""
    )
    return response.text
                