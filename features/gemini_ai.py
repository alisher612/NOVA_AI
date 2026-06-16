# # gemini_ai.py
# from google.genai import Client

# # Initialize Gemini client with your API key
# client = Client(api_key="AIzaSyDJZdxbMPlAy-x3nsXO-VIEe0Z93xgrsvk")

# def ask_gemini(prompt: str) -> str:
#     """
#     Ask Gemini AI a question and return the response text.
#     """
#     try:
#         response = client.responses.create(
#             model="gemini-text-1.5",   # latest text model
#             input=prompt,
#             temperature=0.7,
#             max_output_tokens=500
#         )
#         # response.output can be a list of objects; extract text
#         text_output = ""
#         for item in response.output:
#             if item.type == "text":
#                 text_output += item.text
#         return text_output if text_output else "Gemini returned no text"
#     except Exception as e:
#         return f"Gemini error: {str(e)}"