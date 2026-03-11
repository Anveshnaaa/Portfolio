# Add Your Profile Photo Here

Place your profile photo in this directory with the filename `profile.jpg`

Example:
```bash
cp ~/Desktop/MyPhoto.jpg ./profile.jpg
```

**Recommended specs:**
- Format: JPG or PNG
- Dimensions: 800x1000px or similar portrait ratio
- File size: Under 500KB for fast loading
- Quality: High resolution, good lighting

The image will be displayed with:
- Organic blob-shaped border
- Animated morphing background effect
- Russian Violet glow and shadows
- Hover effects for interactivity

If you want to use a different filename, update line 59 in `templates/index.html`:
```html
<img src="{{ url_for('static', filename='images/YOUR_FILENAME.jpg') }}" ...>
```
