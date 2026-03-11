# Personal Portfolio Website

A clean, professional portfolio website built with Flask backend and vanilla HTML/CSS/JavaScript frontend. Designed for technical recruiters reviewing software engineering candidates.

## Features

- **Responsive Design**: Fully responsive across all devices
- **Dark Theme**: Modern dark UI optimized for readability
- **Dynamic Content**: Projects and skills loaded from Python backend
- **Contact Form**: Functional contact form with server-side logging
- **Blog Route**: Placeholder blog section for technical articles
- **Resume Download**: Direct resume download functionality
- **Smooth Animations**: Subtle hover effects and scroll animations

## Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Templating**: Jinja2
- **No external CSS frameworks** (Bootstrap-free, custom CSS)

## Project Structure

```
anveshnaportfolio/
├── app.py                 # Flask application with routes
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── templates/
│   ├── index.html        # Main portfolio page
│   └── blog.html         # Blog page
├── static/
│   ├── css/
│   │   └── style.css     # All styling
│   ├── js/
│   │   └── script.js     # Interactive features
│   └── resume.pdf        # Your resume (add this)
└── logs/
    └── contacts.txt      # Contact form submissions (auto-created)
```

## Setup Instructions

### 1. Install Dependencies

```bash
# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

### 2. Add Your Resume

Place your resume PDF in the `static/` folder:
```bash
cp /path/to/your/resume.pdf static/resume.pdf
```

### 3. Customize Content

Edit `app.py` to add your information:

- **PROJECTS dictionary**: Update with your actual projects
- **SKILLS dictionary**: Modify skills and technologies
- **GitHub links**: Replace `https://github.com/yourusername` with your GitHub
- **Name**: Replace "Anveshna" with your name throughout the templates

### 4. Run the Application

```bash
python app.py
```

Visit `http://localhost:5000` in your browser.

## Customization Guide

### Update Projects

In `app.py`, modify the `PROJECTS` list:

```python
PROJECTS = [
    {
        'name': 'Your Project Name',
        'problem': 'What problem does it solve?',
        'tech_stack': 'Technologies used',
        'contribution': 'Your specific contributions',
        'github': 'https://github.com/yourusername/project',
        'tags': ['Tag1', 'Tag2', 'Tag3']
    },
    # Add more projects...
]
```

### Update Skills

Modify the `SKILLS` dictionary in `app.py`:

```python
SKILLS = {
    'Languages': ['Python', 'C++', 'JavaScript', ...],
    'Frameworks & Libraries': ['Flask', 'React', ...],
    'Cloud & DevOps': ['AWS', 'Docker', ...],
    'Data & ML': ['TensorFlow', 'PyTorch', ...]
}
```

### Update About Section

Edit `templates/index.html` in the `#about` section with your professional bio.

### Change Color Scheme

Modify CSS variables in `static/css/style.css`:

```css
:root {
    --primary-color: #3b82f6;
    --secondary-color: #8b5cf6;
    /* Modify other colors as needed */
}
```

## Deployment

### Deploy to Heroku

1. Create `Procfile`:
```
web: gunicorn app:app
```

2. Add gunicorn to `requirements.txt`:
```bash
echo "gunicorn==21.2.0" >> requirements.txt
```

3. Deploy:
```bash
heroku create your-portfolio-name
git push heroku main
```

### Deploy to Vercel/Railway

Both platforms support Flask. Follow their Flask deployment guides.

### Deploy to AWS EC2

1. SSH into your EC2 instance
2. Install dependencies
3. Run with production WSGI server (gunicorn/uWSGI)
4. Set up Nginx reverse proxy

## Features to Add (Optional)

- [ ] Google Analytics integration
- [ ] Dark/Light theme toggle
- [ ] Blog post detail pages with Markdown support
- [ ] Project detail pages
- [ ] Email notifications for contact form
- [ ] Admin panel for blog posts
- [ ] SQLite database for dynamic content
- [ ] Image optimization and lazy loading

## SEO Optimization

The site includes:
- Proper meta tags for search engines
- Semantic HTML structure
- Descriptive page titles
- Alt text for images (when added)

## Browser Compatibility

Tested and working on:
- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Performance

- No external CSS frameworks = faster load times
- Minimal JavaScript = better performance
- Optimized animations with CSS transforms
- Lazy loading for animations on scroll

## License

This project is open source and available for personal use.

## Contact

For questions or suggestions, use the contact form on the website.
