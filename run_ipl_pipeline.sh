#!/bin/bash

echo "🏏 Starting IPL Data Pipeline..."
python3 scripts/ipl_pipeline.py
echo "✅ Pipeline finished! Data uploaded to AWS S3."
