# Setup Guide - Article Generator LLM

Complete installation and configuration guide for all platforms.

## 📋 System Requirements

### Minimum Requirements
- **OS**: Windows 10/11, macOS 10.14+, Linux (Ubuntu 20.04+)
- **Python**: 3.8 or higher
- **RAM**: 8GB
- **Disk Space**: 10GB free (for models and cache)
- **Internet**: For downloading models

### Recommended Requirements
- **RAM**: 16GB+
- **GPU**: NVIDIA GPU with 6GB+ VRAM (for faster generation)
- **Disk Space**: 20GB+ free

## 🚀 Installation by Platform

### Windows

1. **Install Python**
   - Download from https://www.python.org/downloads/
   - ✅ Check "Add Python to PATH" during installation
   - Verify: `python --version`

2. **Install Git**
   - Download from https://git-scm.com/download/win
   - Install with default settings

3. **Clone Repository**
   ```cmd
   git clone https://github.com/yourusername/article-generator-llm.git
   cd article-generator-llm
   ```

4. **Create Virtual Environment**
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```

5. **Install Dependencies**
   ```cmd
   pip install -r requirements.txt
   ```

6. **Run Application**
   ```cmd
   streamlit run app.py
   ```

### macOS

1. **Install Homebrew** (if not installed)
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

2. **Install Python**
   ```bash
   brew install python
   python3 --version
   ```

3. **Clone Repository**
   ```bash
   git clone https://github.com/yourusername/article-generator-llm.git
   cd article-generator-llm
   ```

4. **Create Virtual Environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

5. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

6. **Run Application**
   ```bash
   streamlit run app.py
   ```

### Linux (Ubuntu/Debian)

1. **Update System**
   ```bash
   sudo apt update
   sudo apt upgrade
   ```

2. **Install Python and Dependencies**
   ```bash
   sudo apt install python3 python3-pip python3-venv git
   ```

3. **Clone Repository**
   ```bash
   git clone https://github.com/yourusername/article-generator-llm.git
   cd article-generator-llm
   ```

4. **Create Virtual Environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

5. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

6. **Run Application**
   ```bash
   streamlit run app.py
   ```

## 🎮 GPU Setup (Optional but Recommended)

### NVIDIA GPU (CUDA)

1. **Check GPU**
   ```bash
   nvidia-smi
   ```

2. **Install CUDA Toolkit**
   - Download from https://developer.nvidia.com/cuda-downloads
   - Install for your OS

3. **Install PyTorch with CUDA**
   ```bash
   # For CUDA 11.8
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

   # For CUDA 12.1
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
   ```

4. **Verify GPU**
   ```python
   import torch
   print(torch.cuda.is_available())  # Should print True
   print(torch.cuda.get_device_name(0))
   ```

### AMD GPU (ROCm) - Linux Only

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/rocm5.6
```

### Apple Silicon (M1/M2/M3)

PyTorch automatically uses Metal Performance Shaders (MPS):

```bash
pip install torch torchvision torchaudio
```

Verify:
```python
import torch
print(torch.backends.mps.is_available())  # Should print True
```

## 🔧 Configuration

### Environment Variables

Create `.env` file:

```bash
# Cache directory for models
TRANSFORMERS_CACHE=./models_cache

# HuggingFace token (optional, for gated models)
HF_TOKEN=your_token_here

# Device preference
DEVICE=cuda  # or cpu, mps
```

### Streamlit Configuration

Create `.streamlit/config.toml`:

```toml
[server]
port = 8501
headless = true
enableCORS = false

[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"

[browser]
gatherUsageStats = false
```

### Model Configuration

Edit `utils/model_manager.py` to add/remove models:

```python
self.model_configs = {
    "Your Model Name": {
        "model_name": "huggingface/model-name",
        "description": "Model description"
    }
}
```

## 🧪 Testing Installation

### Quick Test

```bash
python -c "import streamlit; import torch; import transformers; print('✅ All OK')"
```

### Full Test

```python
# test_setup.py
import streamlit as st
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

print("Testing imports...")
print(f"✅ Streamlit: {st.__version__}")
print(f"✅ PyTorch: {torch.__version__}")
print(f"✅ CUDA Available: {torch.cuda.is_available()}")
print(f"✅ Transformers installed")

print("\nTesting model download...")
tokenizer = AutoTokenizer.from_pretrained("gpt2")
print("✅ Model download works")

print("\n🎉 Setup successful!")
```

Run: `python test_setup.py`

## 🔍 Troubleshooting

### Issue: Import Error

**Error:** `ModuleNotFoundError: No module named 'streamlit'`

**Solution:**
```bash
# Ensure virtual environment is activated
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

pip install --upgrade -r requirements.txt
```

### Issue: CUDA Out of Memory

**Error:** `RuntimeError: CUDA out of memory`

**Solutions:**
1. Use smaller model (Bloom-560M)
2. Reduce max_length
3. Close other GPU applications
4. Enable CPU mode:
   ```python
   # In utils/model_manager.py
   self.device = "cpu"
   ```

### Issue: Slow Generation

**Problem:** Takes too long to generate

**Solutions:**
1. Use GPU if available
2. Reduce max_length parameter
3. Use Bloom-560M (fastest model)
4. Enable FP16:
   ```python
   torch_dtype=torch.float16
   ```

### Issue: Port Already in Use

**Error:** `Address already in use`

**Solution:**
```bash
# Use different port
streamlit run app.py --server.port 8502

# Or kill existing process
# Windows: taskkill /F /IM streamlit.exe
# macOS/Linux: pkill streamlit
```

### Issue: Model Download Fails

**Problem:** Network timeout or connection error

**Solutions:**
1. Check internet connection
2. Use HuggingFace mirror:
   ```bash
   export HF_ENDPOINT=https://hf-mirror.com
   ```
3. Manual download:
   ```python
   from transformers import AutoModel
   AutoModel.from_pretrained("model-name", cache_dir="./models_cache")
   ```

### Issue: Permission Denied

**Error:** `PermissionError: [Errno 13]`

**Solution:**
```bash
# Windows: Run as Administrator
# macOS/Linux:
chmod +x app.py
```

## 📦 Dependency Management

### Update All Packages

```bash
pip install --upgrade -r requirements.txt
```

### Check Package Versions

```bash
pip list
```

### Freeze Current Environment

```bash
pip freeze > requirements-frozen.txt
```

### Install Specific Versions

```bash
pip install streamlit==1.31.0 torch==2.1.0
```

## 🔐 Security Best Practices

1. **Use Virtual Environment**
   - Isolates project dependencies
   - Prevents version conflicts

2. **Keep Packages Updated**
   ```bash
   pip install --upgrade pip
   pip list --outdated
   ```

3. **Don't Commit Sensitive Data**
   - Add `.env` to `.gitignore`
   - Never commit API keys

4. **Validate User Input**
   - Already implemented in code
   - Check max_length limits

## 🎯 Performance Optimization

### CPU Optimization

```bash
# Install optimized NumPy
pip install numpy --upgrade

# Use more CPU cores
export OMP_NUM_THREADS=4
```

### GPU Optimization

```python
# In model_manager.py
torch.backends.cudnn.benchmark = True
torch.backends.cuda.matmul.allow_tf32 = True
```

### Memory Optimization

```python
# Enable gradient checkpointing
model.gradient_checkpointing_enable()

# Use 8-bit quantization
pip install bitsandbytes
# Then in code:
load_in_8bit=True
```

## 🚀 Deployment

### Local Network Access

```bash
streamlit run app.py --server.address 0.0.0.0
# Access from other devices: http://YOUR_IP:8501
```

### Docker Deployment

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

Build and run:
```bash
docker build -t article-generator .
docker run -p 8501:8501 article-generator
```

### Cloud Deployment

**Streamlit Cloud:**
1. Push to GitHub
2. Go to https://share.streamlit.io/
3. Connect repository
4. Deploy!

**Heroku:**
```bash
# Add Procfile
web: streamlit run app.py --server.port $PORT

# Deploy
git push heroku main
```

## 📊 Monitoring

### Check Application Status

```bash
# View Streamlit logs
streamlit run app.py --server.enableCORS false --logger.level debug
```

### Monitor Resource Usage

```bash
# CPU and RAM
top

# GPU
nvidia-smi -l 1

# Disk space
df -h
```

## 🆘 Getting Help

1. Check [README.md](README.md) for documentation
2. Review [QUICKSTART.md](QUICKSTART.md)
3. Search existing GitHub issues
4. Create new issue with:
   - Error message
   - Steps to reproduce
   - System information
   - Python/package versions

## ✅ Setup Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Application starts successfully
- [ ] Can access http://localhost:8501
- [ ] Can generate articles
- [ ] Analytics dashboard works
- [ ] Can export data

**All checked?** You're ready to go! 🎉

---

**Need more help?** Check the README or open an issue on GitHub!
