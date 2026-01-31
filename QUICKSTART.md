# Quick Start Guide - Article Generator

Get your Article Generator running in 5 minutes!

## 🚀 Installation (3 Steps)

### Step 1: Clone Repository
```bash
git clone https://github.com/yourusername/article-generator-llm.git
cd article-generator-llm
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run Application
```bash
streamlit run app.py
```

## 📱 First Use

1. **Application Opens** automatically in your browser at `http://localhost:8501`

2. **Select a Model** from the sidebar:
   - GPT-Neo 1.3B (Creative)
   - Bloom-560M (Fast & Efficient)
   - OPT-1.3B (Formal & Structured)

3. **Enter a Topic**:
   ```
   Example: "The Impact of AI on Healthcare"
   ```

4. **Click "Generate Article"**

5. **Wait 5-20 seconds** (first generation downloads model)

6. **View Your Article!**

## ⚡ Quick Commands

```bash
# Start app
streamlit run app.py

# Different port
streamlit run app.py --server.port 8502

# Check Python version
python --version

# Verify packages
pip list
```

## 🎯 What to Expect

### First Time (Model Download)
- **Time**: 2-5 minutes
- **What happens**: Models download (2-5GB)
- **Location**: `models_cache/` directory
- **Next time**: Instant loading from cache

### Regular Generation
- **Bloom-560M**: 5-10 seconds
- **GPT-Neo 1.3B**: 10-20 seconds
- **OPT-1.3B**: 10-20 seconds

## 🔧 Quick Troubleshooting

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

### Out of Memory
- Use **Bloom-560M** (smallest model)
- Close other applications
- Reduce max length to 100

### Module Not Found
```bash
pip install --upgrade -r requirements.txt
```

## 📊 Features to Try

1. **Change Generation Settings** in sidebar
   - Increase temperature for creative content
   - Decrease for more focused content

2. **Try Different Article Types**
   - News Article
   - Blog Post
   - Technical Article

3. **View Analytics Dashboard**
   - Click "View Analytics Dashboard"
   - See usage statistics
   - Track model performance

4. **Export Your Articles**
   - Click "Save as TXT" button
   - Download generated content

## 💡 Pro Tips

- **First time?** Start with Bloom-560M (fastest)
- **Better quality?** Use OPT-1.3B
- **Creative writing?** Use GPT-Neo 1.3B
- **Long articles?** Increase max length to 400-500
- **Quick summaries?** Keep max length at 100-150

## 🎓 Next Steps

1. Read the [README.md](README.md) for full documentation
2. Explore the Analytics Dashboard
3. Try all three models and compare
4. Customize generation parameters
5. Export your best articles

## 🆘 Need Help?

- Check [README.md](README.md) for detailed docs
- See [Troubleshooting](#troubleshooting) section
- Open an issue on GitHub

## ✅ Success Checklist

- [ ] Application opens in browser
- [ ] Can select models
- [ ] Can enter topics
- [ ] Articles generate successfully
- [ ] Can view analytics
- [ ] Can export articles

**If all checked, you're all set!** 🎉

---

**Estimated Time to First Article**: 5-10 minutes (including model download)

**Having issues?** Check the README.md troubleshooting section!

Happy writing! ✍️
