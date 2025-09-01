## 🚀 Cloud + Automation Upgrade
This project extends IPL Analysis with **AWS + Automation**:

1. Raw IPL dataset is stored locally in `data/raw/ipl_matches.csv`.
2. `ipl_pipeline.py` cleans the dataset using Pandas and saves it to `data/processed/`.
3. Cleaned data is uploaded to AWS S3 automatically with `boto3`.
4. Shell script `run_ipl_pipeline.sh` automates the full pipeline.

### How to Run
```bash
# Install requirements
pip install -r requirements.txt

# Run pipeline
bash scripts/run_ipl_pipeline.sh
