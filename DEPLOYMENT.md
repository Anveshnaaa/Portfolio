# 🚀 Deployment Guide

## Option 1: Render (Recommended - Free & Easy)

### Step 1: Prepare Your GitHub Repo
```bash
# Make sure you're in the project directory
cd ~/anveshnaportfolio

# Initialize git if not already done
git init
git add .
git commit -m "Initial commit - Portfolio ready for deployment"

# Create a GitHub repo and push
# Go to github.com/new and create a new repository
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy on Render
1. Go to [render.com](https://render.com) and sign up (free)
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub account
4. Select your portfolio repository
5. Render will auto-detect the `render.yaml` file
6. Click **"Create Web Service"**
7. Wait 2-3 minutes for deployment
8. You'll get a URL like: `https://anveshna-portfolio.onrender.com`

### Step 3: Custom Domain (Optional)
- Go to your Render dashboard
- Click on your service → **"Settings"** → **"Custom Domain"**
- Add your domain (e.g., `anveshnasingh.com`)

---

## Option 2: Railway

### Step 1: Deploy
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login
railway login

# Initialize and deploy
railway init
railway up
```

### Step 2: Get URL
```bash
railway open
```

---

## Option 3: PythonAnywhere (Python-Specific Host)

1. Go to [pythonanywhere.com](https://pythonanywhere.com)
2. Sign up for free account
3. Upload your code
4. Configure web app with Flask
5. Get URL like: `yourusername.pythonanywhere.com`

---

## 🔧 Environment Variables (if needed)

For any platform, you may need to set:
- `SECRET_KEY` - Random secret key for Flask
- `PYTHON_VERSION` - 3.11 or later

---

## 📝 Important Notes

### For Render:
- Free tier sleeps after 15 min of inactivity
- Takes ~30 seconds to wake up on first visit
- Upgrade to $7/month for always-on

### Resume & Images:
- Make sure `static/resume.pdf` exists
- Make sure `static/images/profile.jpg` exists
- Commit all files to git before deploying

### Database/Logs:
- Contact form logs won't persist on free tier
- Consider using a database service if you need persistent logs

---

## ✅ Deployment Checklist

- [ ] All projects have correct GitHub links
- [ ] Resume PDF added to `static/resume.pdf`
- [ ] Profile image at `static/images/profile.jpg`
- [ ] Design doc PDF at `static/technical_drawing_design_doc.pdf`
- [ ] Git repository created on GitHub
- [ ] Code pushed to GitHub
- [ ] Deployed on hosting platform
- [ ] Site loads correctly
- [ ] All links work
- [ ] Responsive on mobile

---

## 🆘 Troubleshooting

**Build fails?**
- Check `requirements.txt` has all dependencies
- Check Python version compatibility

**Site not loading?**
- Check logs on hosting dashboard
- Verify all static files are committed

**500 errors?**
- Check application logs
- Verify file paths are correct

---

## 🎉 You're Live!

Once deployed, share your portfolio:
- Add to LinkedIn profile
- Include in resume
- Share with recruiters
- Add to GitHub profile README

Your portfolio URL will look like:
- Render: `https://anveshna-portfolio.onrender.com`
- Railway: `https://your-project.up.railway.app`
- Custom domain: `https://anveshnasingh.com`
