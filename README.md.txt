# Backend Assignment (Flask)

## How to Run
1. Install Python 3
2. Install Flask
   pip install flask
3. Run the app
   python app.py

## APIs

GET /
Response:
Backend is running

GET /status
Response:
{
  "status": "success",
  "message": "Backend API is working"
}

GET /square/<number>
Example:
GET /square/5

Response:
{
  "square": 25
}