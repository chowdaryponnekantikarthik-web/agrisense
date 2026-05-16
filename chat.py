import os
import time
import random

# Tries to import OpenAI for genuine ChatGPT integration if the user installs it and sets a key
try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

# Fallback intelligent templates
FARMING_KNOWLEDGE = {
    "pest": "For pest management, we recommend an integrated pest management (IPM) approach. Start by identifying the specific pest. Often, introducing beneficial insects like ladybugs or using organic neem oil spray handles most common infestations without harsh chemicals.",
    "water": "Proper irrigation is crucial. Use drip irrigation where possible to deliver water directly to the roots, reducing evaporation and preventing leaf-borne diseases. Check soil moisture daily.",
    "soil": "Healthy soil equals healthy crops. Ensure your soil pH is around 6.0 to 7.0 for most vegetables. Add compost annually and consider planting cover crops like clover during the off-season to naturally replenish nitrogen.",
    "fertilizer": "Before applying fertilizer, always test your soil! Usually, a balanced NPK (Nitrogen, Phosphorus, Potassium) mix works best. Apply during early growth stages and reduce nitrogen slightly once fruit setting begins.",
    "weather": "Always monitor the 7-day forecast. If heavy rain is expected, delay any pesticide spraying. Protect tender crops from frost if temperatures drop below 4°C at night.",
    "seed": "Use certified, disease-free seeds. Proper spacing during sowing is critical to ensure airflow and reduce fungal diseases.",
    "language": "The system features a universal neural translator! Simply click the dropdown at the top right of your screen. Farmers can instantly translate the entire app into 100+ native languages including Hindi, Marathi, Tamil, Telugu, Gujarati, Spanish, Swahili, and many more!",
    "translate": "The system features a universal neural translator! Simply click the dropdown at the top right of your screen. Farmers can instantly translate the entire app into 100+ native languages including Hindi, Marathi, Tamil, Telugu, Gujarati, Spanish, Swahili, and many more!",
    "hello": "Hello! I am your AgriSense AI assistant powered by advanced language models. Ask me any question related to crop care, disease prevention, or general farming best practices!",
    "hi": "Hello! I am your AgriSense AI assistant. How can I help you improve your farm today?",
    "default": "That's an excellent question about farm management! To optimize yield, closely track your soil health, maintain proper hydration levels, and observe your crops daily. Could you provide a bit more detail so I can give you a specific recommendation?"
}

def ask_farming_ai(question: str) -> str:
    """
    Submits a question to ChatGPT if a valid OPENAI_API_KEY is found.
    Otherwise, intelligently parses the question locally using fallback logic to simulate an advanced LLM.
    """
    api_key = os.environ.get("OPENAI_API_KEY")
    
    if OPENAI_AVAILABLE and api_key:
        try:
            client = OpenAI(api_key=api_key)
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful, expert agricultural assistant designed to help farmers with best practices, disease management, and finance setups."},
                    {"role": "user", "content": question}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"OpenAI Error: {e}")
            # Fallback will trigger if the API call fails
    
    # --- RULE-BASED MOCK CHATGPT ENGINE ---
    # We add an artificial delay to simulate "thinking" time of a large LLM
    time.sleep(1.2)
    
    lower_q = question.lower()
    
    # Attempt to match keywords
    for keyword, response in FARMING_KNOWLEDGE.items():
        if keyword in lower_q:
            return response
            
    # Default fallback
    return FARMING_KNOWLEDGE["default"]
