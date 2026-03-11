# Portfolio Website - Quick Start Guide

## 🚀 Your Portfolio is Ready!

The Flask server is running at: **http://localhost:5001**

## 📋 What Was Built

### Core Structure
✅ Flask backend with proper routing  
✅ Jinja2 templating for dynamic content  
✅ Fully responsive dark theme design  
✅ Professional, recruiter-focused layout  
✅ Clean project architecture

### Pages & Sections

1. **Home Section** (`/#home`)
   - Prominent name display
   - Professional one-liner
   - CTA buttons (Resume, GitHub, Contact)

2. **About Section** (`/#about`)
   - Technical bio (not emotional)
   - Focus on ML systems, full-stack, AWS, C++, Python

3. **Projects Section** (`/#projects`)
   - Dynamic project cards from Python dictionary
   - 3 example projects included:
     * Pill Pilot (AI/ML)
     * IoT Smart Prescription Scanner
     * TaskFlow (Full-stack)
   - Each card shows: problem, tech stack, contribution, GitHub link

4. **Skills Section** (`/#skills`)
   - Organized by category:
     * Languages
     * Frameworks & Libraries
     * Cloud & DevOps
     * Data & ML

5. **Contact Section** (`/#contact`)
   - Functional contact form
   - Backend logs messages to `logs/contacts.txt`

6. **Blog Route** (`/blog`)
   - Placeholder blog with 2 sample posts
   - Ready for expansion

### Technical Features

✅ **Flask Routes**
- `/` - Main portfolio page
- `/contact` - POST endpoint for form submissions
- `/blog` - Blog listing page
- `/resume` - Download resume PDF

✅ **Frontend**
- Vanilla CSS (no Bootstrap)
- Smooth scroll animations
- Hover effects on cards
- Mobile-responsive hamburger menu
- Intersection Observer for fade-in effects

✅ **SEO-Friendly**
- Proper meta tags
- Semantic HTML
- Descriptive titles

## 🔧 Next Steps

### 1. Personalize Your Content

Edit `app.py` and replace:
- GitHub URL: Change `yourusername` to your actual GitHub username
- Projects: Update the `PROJECTS` list with your real projects
- Skills: Modify `SKILLS` dictionary with your tech stack

### 2. Update Your Info in Templates

Edit `templates/index.html`:
- Replace "Anveshna" with your name
- Update the About section with your bio
- Change email/social links

### 3. Add Your Resume

```bash
cp /path/to/your/resume.pdf static/resume.pdf
```

### 4. Customize Colors (Optional)

Edit `static/css/style.css` and modify the CSS variables:
```css
:root {
    --primary-color: #3b82f6;  /* Blue */
    --secondary-color: #8b5cf6; /* Purple */
}
```

## 📁 Project Structure

```
anveshnaportfolio/
├── app.py                    # Flask backend
├── requirements.txt          # Dependencies
├── README.md                # Full documentation
├── QUICKSTART.md            # This file
├── .gitignore               # Git ignore rules
├── templates/
│   ├── index.html           # Main page
│   └── blog.html            # Blog page
├── static/
│   ├── css/
│   │   └── style.css        # All styles
│   ├── js/
│   │   └── script.js        # Interactive features
│   └── resume.pdf           # Add your resume here
└── logs/
    └── contacts.txt         # Contact form submissions
```

## 🚀 Deployment Options

### Option 1: Heroku
```bash
# Add to requirements.txt
echo "gunicorn==21.2.0" >> requirements.txt

# Create Procfile
echo "web: gunicorn app:app" > Procfile

# Deploy
heroku create your-portfolio
git push heroku main
```

### Option 2: AWS EC2
1. Launch EC2 instance (Ubuntu)
2. Install Python & dependencies
3. Set up Nginx reverse proxy
4. Use systemd for process management

### Option 3: Vercel/Railway
Both support Flask deployments - follow their documentation

## 🎨 Design Philosophy

- **Minimal**: No unnecessary elements
- **Modern**: Clean typography, subtle animations
- **Professional**: Recruiter-focused content
- **Fast**: No heavy frameworks, optimized CSS

## 📝 Customization Tips

### Add More Projects
In `app.py`, add to the `PROJECTS` list:
```python
{
    'name': 'Project Name',
    'problem': 'Problem statement',
    'tech_stack': 'Tech used',
    'contribution': 'Your contribution',
    'github': 'https://github.com/you/project',
    'tags': ['Tag1', 'Tag2']
}
```

### Test Contact Form
1. Visit http://localhost:5001
2. Scroll to Contact section
3. Fill and submit form
4. Check `logs/contacts.txt` for logged message

## 🐛 Troubleshooting

**Port in use?**
```bash
# Change port in app.py (already set to 5001)
# Or kill process: lsof -ti:5001 | xargs kill -9
```

**Virtual environment issues?**
```bash
deactivate
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**CSS not loading?**
- Clear browser cache (Cmd+Shift+R on Mac)
- Check browser console for errors

## 📧 Contact Form Testing

Submit a test message through the form. It will be logged to:
```
logs/contacts.txt
```

Format:
```
==================================================
Timestamp: 2026-03-02 16:30:00
Name: John Doe
Email: john@example.com
Message: Great portfolio!
```

## 🎯 What Makes This Portfolio Strong

1. **Technical Focus**: Emphasizes ML, full-stack, and cloud skills
2. **Project-Driven**: Shows real problem-solving with concrete tech stacks
3. **Clean Code**: Well-structured, readable, maintainable
4. **Performance**: Fast loading, no bloat
5. **Recruiter-Friendly**: Easy to scan, professional tone

## 📚 Further Reading

- Flask Documentation: https://flask.palletsprojects.com/
- Jinja2 Templating: https://jinja.palletsprojects.com/
- CSS Grid: https://css-tricks.com/snippets/css/complete-guide-grid/

---

**Your portfolio is live at http://localhost:5001**

Open it in your browser and start customizing! 🎉
