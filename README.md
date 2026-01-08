# Spy Cat Agency

## Setup

**Backend:**
```bash
cd backend

# Create .env file (copy from env_example.txt)
echo "CAT_API_KEY=your_api_key_here" > .env

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

Backend: http://localhost:8000/api/
Frontend: http://localhost:3000
