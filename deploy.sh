#!/bin/bash
# Deployment helper script

echo "🚀 Portfolio Deployment Helper"
echo "================================"
echo ""

# Check if gunicorn is in requirements
if ! grep -q "gunicorn" requirements.txt; then
    echo "📦 Adding gunicorn to requirements.txt..."
    echo "gunicorn==21.2.0" >> requirements.txt
fi

# Check if Procfile exists
if [ ! -f "Procfile" ]; then
    echo "📄 Creating Procfile..."
    echo "web: gunicorn app:app" > Procfile
fi

# Check if resume exists
if [ ! -f "static/resume.pdf" ]; then
    echo "⚠️  Warning: resume.pdf not found in static/ directory"
    echo "   Add your resume: cp /path/to/resume.pdf static/resume.pdf"
fi

echo ""
echo "✅ Ready for deployment!"
echo ""
echo "Deployment options:"
echo ""
echo "1. Heroku:"
echo "   heroku create your-portfolio-name"
echo "   git add ."
echo "   git commit -m 'Initial commit'"
echo "   git push heroku main"
echo ""
echo "2. Railway:"
echo "   railway login"
echo "   railway init"
echo "   railway up"
echo ""
echo "3. AWS EC2:"
echo "   scp -r . user@your-ec2-ip:/var/www/portfolio"
echo "   ssh user@your-ec2-ip"
echo "   cd /var/www/portfolio && pip install -r requirements.txt"
echo "   gunicorn app:app --bind 0.0.0.0:8000"
echo ""
