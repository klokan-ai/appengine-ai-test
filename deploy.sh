#!/bin/bash

# Compile SCSS
echo "Compiling SCSS..."
python3 scripts/compile_scss.py

# Deploy to App Engine
echo "Deploying to App Engine..."
gcloud app deploy app.yaml --project your-project-id --quiet

echo "Deployment complete!"
