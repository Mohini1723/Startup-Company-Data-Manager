import os
import json
import time
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(api_version='v1')
)

def generate_startup_data():
    industries = ["FinTech", "HealthTech", "EdTech", "E-commerce", "SaaS"]
    all_data = {"companies": []}

    for i, industry in enumerate(industries):
        print(f"Generating data for industry: {industry} ({i+1}/5)...")
        
        prompt = f"""
        Generate 2 realistic startup companies for the {industry} industry.
        For each company, generate 3-4 products.
        Return ONLY a JSON object with this exact structure:
        {{
          "companies": [
            {{
              "name": "string",
              "tagline": "string",
              "description": "2-3 paragraphs",
              "industry": "{industry}",
              "founded_year": 2024,
              "employee_count": 50,
              "headquarters": "City, Country",
              "website_url": "https://example.com",
              "products": [
                {{
                  "name": "string",
                  "description": "text",
                  "target_audience": "string",
                  "key_features": "• bullet point 1\\n• bullet point 2",
                  "pricing_model": "Subscription"
                }}
              ]
            }}
          ]
        }}
        """

        max_retries = 3
        retry_delay = 5 
        
        for attempt in range(max_retries):
            try:
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=prompt
                )
                
                raw_text = response.text.strip()
                if "```json" in raw_text:
                    raw_text = raw_text.split("```json")[1].split("```")[0].strip()
                
                data = json.loads(raw_text)
                
                if "companies" in data:
                    all_data["companies"].extend(data["companies"])
                else:
                    all_data["companies"].append(data)
                    
                print(f"✅ Successfully generated {industry}")
                time.sleep(1) 
                break  # Success, exit retry loop
                
            except Exception as e:
                if attempt < max_retries - 1:
                    print(f"⚠️ Attempt {attempt + 1}/{max_retries} failed for {industry}: {e}")
                    print(f"   Retrying in {retry_delay} seconds...")
                    time.sleep(retry_delay)
                    retry_delay *= 2  # Exponential backoff
                else:
                    print(f"❌ Error generating {industry} after {max_retries} attempts: {e}")

    with open("startup_data.json", "w") as f:
        json.dump(all_data, f, indent=2)
    
    print(f"\n🚀 Done! Generated {len(all_data['companies'])} companies in startup_data.json")

if __name__ == "__main__":
    generate_startup_data()