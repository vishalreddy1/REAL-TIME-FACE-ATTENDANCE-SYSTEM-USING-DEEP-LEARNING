# Article Generator using Open-Source LLMs

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.31-red.svg)](https://streamlit.io/)
[![Transformers](https://img.shields.io/badge/Transformers-4.36-yellow.svg)](https://huggingface.co/transformers/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A comprehensive article generation chatbot powered by three open-source Language Models: **GPT-Neo 1.3B**, **Bloom-560M**, and **OPT-1.3B**. The system features a user-friendly Streamlit interface and a real-time analytics dashboard to track user interactions and model performance.

![Article Generator Demo](assets/demo.png)

## 📋 Table of Contents

- [Features](#features)
- [System Architecture](#system-architecture)
- [Models Comparison](#models-comparison)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Analytics Dashboard](#analytics-dashboard)
- [Configuration](#configuration)
- [Performance](#performance)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

### Core Functionality
- **Multi-Model Support**: Switch between 3 different LLMs seamlessly
- **Real-time Generation**: Generate articles instantly with customizable parameters
- **Interactive UI**: Clean, intuitive Streamlit interface
- **Article Management**: Save, copy, and download generated articles
- **Prompt Customization**: Advanced settings for article type, tone, and instructions

### Analytics & Tracking
- **User Interaction Logging**: Track all queries and responses
- **Performance Metrics**: Monitor generation time and model efficiency
- **Usage Statistics**: View total queries, most used models, and trends
- **Satisfaction Ratings**: Collect and analyze user feedback
- **Data Visualization**: Interactive charts and graphs
- **Data Export**: Export analytics as JSON or CSV

### Generation Parameters
- **Max Length Control**: Adjust output length (50-500 tokens)
- **Temperature Tuning**: Control randomness (0.1-2.0)
- **Top-P Sampling**: Fine-tune nucleus sampling (0.1-1.0)
- **No Repeat N-grams**: Prevent repetitive text
- **Early Stopping**: Optimize generation efficiency

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Article Generator System                  │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────┐      ┌──────────────┐                     │
│  │  Streamlit   │─────→│Model Manager │                     │
│  │  Interface   │      │(3 LLMs)      │                     │
│  └──────────────┘      └──────────────┘                     │
│         │                      │                             │
│         │                      ↓                             │
│         │              ┌──────────────┐                     │
│         │              │  Transformers│                     │
│         │              │   Pipeline   │                     │
│         │              └──────────────┘                     │
│         │                                                    │
│         ↓                                                    │
│  ┌──────────────────────────────┐                          │
│  │   Analytics Tracker          │                          │
│  │  - Interaction Logs          │                          │
│  │  - Performance Metrics       │                          │
│  │  - User Satisfaction         │                          │
│  └──────────────────────────────┘                          │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

## 🤖 Models Comparison

### GPT-Neo 1.3B (EleutherAI)

**Parameters:** 1.3 Billion  
**Developer:** EleutherAI  
**Best For:** Creative and diverse content generation

**Strengths:**
- ✅ Excellent for creative writing
- ✅ Adapts to various writing styles
- ✅ Fast inference speed
- ✅ High flexibility

**Weaknesses:**
- ❌ May produce occasional inconsistencies
- ❌ Struggles with very long-form coherence

**Use Cases:**
- Creative articles
- Blog posts
- Opinion pieces
- Short to medium-length content

---

### Bloom-560M (BigScience)

**Parameters:** 560 Million  
**Developer:** BigScience  
**Best For:** Short-form and multilingual content

**Strengths:**
- ✅ Highly resource-efficient
- ✅ Multilingual capabilities
- ✅ Fastest inference time
- ✅ Open-source community-driven

**Weaknesses:**
- ❌ Limited long-form coherence
- ❌ Less fluent than larger models

**Use Cases:**
- Quick summaries
- Short articles
- Multilingual content
- Resource-constrained environments

---

### OPT-1.3B (Facebook/Meta)

**Parameters:** 1.3 Billion  
**Developer:** Meta AI  
**Best For:** Structured and formal articles

**Strengths:**
- ✅ High-quality, coherent output
- ✅ Excellent for formal writing
- ✅ Maintains consistency
- ✅ Balanced performance/quality

**Weaknesses:**
- ❌ Slower than Bloom-560M
- ❌ Requires more computational resources

**Use Cases:**
- News articles
- Technical documentation
- Professional reports
- Formal blog posts

---

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager
- 8GB+ RAM (16GB recommended)
- GPU (optional, but recommended for faster generation)

### Step-by-Step Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/yourusername/article-generator-llm.git
   cd article-generator-llm
   ```

2. **Create Virtual Environment (Recommended)**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify Installation**
   ```bash
   python -c "import streamlit; import torch; import transformers; print('✅ All packages installed successfully!')"
   ```

### GPU Support (Optional)

For faster generation with GPU:

```bash
# For CUDA 11.8
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# For CUDA 12.1
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

## 📖 Usage

### Starting the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

### Generating Your First Article

1. **Select a Model** from the sidebar (GPT-Neo, Bloom, or OPT)
2. **Enter a Topic** in the main input field
3. **Customize Settings** (optional):
   - Adjust max length, temperature, and top-p
   - Choose article type and tone
   - Add custom instructions
4. **Click "Generate Article"**
5. **Review and Save** the generated content

### Viewing Analytics

1. Click **"View Analytics Dashboard"** in the sidebar
2. Explore:
   - Overview metrics
   - Model performance comparison
   - User satisfaction trends
   - Popular topics
   - Recent interactions
3. **Export data** as JSON or CSV

### Advanced Usage

#### Custom Prompts

```python
# Example custom prompt
"Write a professional technical article about Quantum Computing. 
Focus on recent breakthroughs and practical applications. 
Include examples and maintain an informative tone."
```

#### Batch Generation

Run multiple generations programmatically:

```python
from utils.model_manager import ModelManager

manager = ModelManager()
topics = ["AI Ethics", "Climate Change", "Space Exploration"]

for topic in topics:
    article = manager.generate_text(
        model_name="OPT-1.3B",
        prompt=f"Write an article about {topic}",
        max_length=300
    )
    print(f"\n{topic}:\n{article}\n")
```

## 📁 Project Structure

```
article-generator-llm/
│
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── LICENSE                     # MIT License
├── .gitignore                  # Git ignore rules
│
├── utils/                      # Utility modules
│   ├── __init__.py
│   ├── model_manager.py        # LLM management and inference
│   └── analytics_tracker.py    # Analytics and logging
│
├── pages/                      # Streamlit pages
│   └── analytics.py            # Analytics dashboard
│
├── models_cache/               # Cached model files (auto-generated)
│
├── logs/                       # Analytics logs (auto-generated)
│   └── interactions.json
│
└── assets/                     # Assets and resources
    └── screenshots/            # Application screenshots
```

## 📊 Analytics Dashboard

The analytics dashboard provides comprehensive insights:

### Overview Metrics
- **Total Queries**: Number of articles generated
- **Most Used Model**: Which LLM is preferred
- **Average Generation Time**: Performance metrics
- **Average Satisfaction**: User feedback

### Visualizations
- **Model Usage Distribution**: Pie chart showing model preferences
- **Generation Time Comparison**: Bar chart of model speeds
- **Satisfaction Distribution**: User satisfaction levels
- **Hourly Query Distribution**: Usage patterns by hour
- **Popular Topics**: Most frequently requested topics

### Data Export
- Export complete analytics as JSON
- Export interaction logs as CSV
- Clear all analytics data (with confirmation)

## ⚙️ Configuration

### Model Parameters

Edit `utils/model_manager.py` to customize:

```python
self.model_configs = {
    "GPT-Neo 1.3B": {
        "model_name": "EleutherAI/gpt-neo-1.3B",
        "description": "Creative and diverse content generation"
    },
    # Add more models here
}
```

### Generation Settings

Adjust default parameters in `app.py`:

```python
max_length = 200      # Maximum tokens
temperature = 0.7     # Randomness (0.1-2.0)
top_p = 0.9          # Nucleus sampling (0.1-1.0)
```

### Analytics Settings

Configure logging in `utils/analytics_tracker.py`:

```python
log_file = "logs/interactions.json"  # Log file location
```

## 📈 Performance

### Generation Times (Average)

| Model | CPU (i7) | GPU (RTX 3060) |
|-------|----------|----------------|
| GPT-Neo 1.3B | ~15s | ~3s |
| Bloom-560M | ~8s | ~2s |
| OPT-1.3B | ~18s | ~3.5s |

### Resource Requirements

| Model | RAM Usage | VRAM (GPU) |
|-------|-----------|------------|
| GPT-Neo 1.3B | ~3GB | ~5GB |
| Bloom-560M | ~2GB | ~2.5GB |
| OPT-1.3B | ~3GB | ~5GB |

### Optimization Tips

1. **Use GPU** for 5-10x faster generation
2. **Reduce max_length** for quicker responses
3. **Cache models** to avoid reloading
4. **Use Bloom-560M** for fastest results
5. **Enable FP16** on GPU for memory efficiency

## 🔧 Troubleshooting

### Common Issues

#### 1. Out of Memory Error

**Problem:** Model doesn't fit in RAM/VRAM

**Solutions:**
- Use Bloom-560M (smallest model)
- Close other applications
- Enable CPU offloading
- Reduce batch size

```python
# In model_manager.py, add:
device_map="auto",
low_cpu_mem_usage=True
```

#### 2. Slow Generation

**Problem:** Takes too long to generate

**Solutions:**
- Use GPU if available
- Reduce max_length
- Use Bloom-560M
- Enable FP16 precision

#### 3. Module Not Found

**Problem:** Import errors

**Solutions:**
```bash
pip install --upgrade -r requirements.txt
pip install transformers torch streamlit
```

#### 4. Model Download Fails

**Problem:** Network issues or disk space

**Solutions:**
- Check internet connection
- Free up disk space (models are 2-5GB each)
- Use HuggingFace mirror:
```python
export HF_ENDPOINT=https://hf-mirror.com
```

#### 5. Port Already in Use

**Problem:** Streamlit can't start

**Solutions:**
```bash
streamlit run app.py --server.port 8502
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Contribution Guidelines

- Follow PEP 8 style guide
- Add docstrings to functions
- Update documentation
- Test thoroughly
- Add comments for complex logic

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **EleutherAI** for GPT-Neo
- **BigScience** for Bloom
- **Meta AI** for OPT
- **Hugging Face** for Transformers library
- **Streamlit** for the amazing framework

## 📞 Contact

**Anushree** - Internship Project 2025

- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

## 🔮 Future Enhancements

- [ ] Add more LLMs (Llama 2, Mistral, Falcon)
- [ ] Implement RAG for fact-checking
- [ ] Add fine-tuning capability
- [ ] Multi-language support
- [ ] PDF export functionality
- [ ] API endpoint for integrations
- [ ] Real-time collaborative editing
- [ ] Advanced prompt templates
- [ ] Model comparison side-by-side
- [ ] Automated quality scoring

## 📚 References

1. EleutherAI GPT-Neo: https://www.eleuther.ai/
2. BigScience Bloom: https://bigscience.huggingface.co/
3. Meta OPT: https://ai.facebook.com/blog/democratizing-access-to-large-scale-language-models-with-opt-175b/
4. Hugging Face Transformers: https://huggingface.co/docs/transformers/

---

⭐ If you find this project helpful, please give it a star!

📖 For detailed documentation, check the [Wiki](https://github.com/yourusername/article-generator-llm/wiki)
