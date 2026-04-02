import google.generativeai as genai
import os
from dotenv import load_dotenv
load_dotenv()

key = os.getenv('GOOGLE_API_KEY')

genai.configure(api_key=key)
model = genai.GenerativeModel('gemini-2.5-flash')

def generate_summary(results_df):
    prompt = f'''You are a data scientist expert 
    Here are the model results:
    
    {results_df.to_string()}
    1. Identify the best model
    2. explain why it is best
    3. Summarixe the performance of the mkdels'''
    
    response = model.generate_content(prompt)
    return response.text

def suggest_improvements(results_df):
    prompt = f''' You are a data scientist expert here are the model results:
    {results_df.to_string()}
    Suggest:
    - Ways to improve the model Performance
    -better algorithms if needed
    - Data preprocessing improvement
    '''
    response=model.generate_content(prompt)
    return response.text