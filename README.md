# ML Pipeline with GitHub Actions

A simple ML project with automated CI/CD pipeline using GitHub Actions.

## 🚀 Features

- **Automated Testing**: Tests run on every push and PR
- **Multi-Python Support**: Tests on Python 3.8, 3.9, 3.10, 3.11
- **Model Training**: Automatic model training on main branch
- **Artifact Storage**: Model artifacts saved and uploaded
- **Scheduled Runs**: Daily pipeline execution

## 📁 Project Structure

```
EXP12/
├── .github/workflows/
│   └── ml-pipeline.yml    # GitHub Actions workflow
├── src/
│   └── train_model.py     # Model training script
├── tests/
│   └── test_model.py      # Test suite
├── models/                # Trained models (auto-created)
├── requirements.txt       # Python dependencies
└── README.md
```

## 🔄 Pipeline Stages

### 1. Test Stage
- Runs on all Python versions (3.8-3.11)
- Executes unit tests
- Tests model training functionality

### 2. Train Stage
- Runs only on main branch after successful tests
- Trains ML model
- Uploads model artifacts

### 3. Deploy Stage
- Runs only on main branch after successful training
- Downloads model artifacts
- Deploys to production (placeholder)

## 🛠️ Setup Instructions

### 1. Create GitHub Repository
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/yourusername/your-repo.git
git push -u origin main
```

### 2. Enable GitHub Actions
- Push code to GitHub
- Actions will automatically start running
- Go to Actions tab in your repository to monitor

### 3. Local Development
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests
python -m pytest tests/ -v

# Train model
python src/train_model.py
```

## 📊 Workflow Triggers

The pipeline runs on:
- **Push** to `main` or `develop` branches
- **Pull Request** to `main` branch
- **Daily schedule** at 2 AM UTC
- **Manual dispatch** (can be added)

## 🎯 What the Pipeline Does

1. **Testing Phase**:
   - Sets up Python environment
   - Installs dependencies
   - Runs unit tests
   - Tests model training

2. **Training Phase** (main branch only):
   - Trains ML model
   - Saves model to `models/` directory
   - Uploads model as GitHub artifact

3. **Deployment Phase** (main branch only):
   - Downloads model artifacts
   - Prepares for deployment

## 📈 Monitoring

- Check the **Actions** tab in GitHub
- View test results and logs
- Download model artifacts
- Monitor pipeline performance

## 🔧 Customization

### Add New Tests
Create test files in `tests/` directory with `test_*.py` naming.

### Modify Training Logic
Edit `src/train_model.py` to use your data and model.

### Add Deployment Steps
Update the `deploy` job in `.github/workflows/ml-pipeline.yml`.

### Change Schedule
Modify the `cron` expression in the workflow file.

## 🚦 Status Badges

Add to your README.md:

```markdown
![CI](https://github.com/yourusername/your-repo/workflows/ML%20Pipeline%20CI%2FCD/badge.svg)
```

## 📝 Notes

- Models are stored as GitHub artifacts (30-day retention)
- Pipeline uses Ubuntu latest runner
- Dependencies are cached for faster builds
- Tests run in parallel across Python versions

Happy automating! 🤖✨
