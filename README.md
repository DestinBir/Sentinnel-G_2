# Sentinel-G

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![PyTorch Lightning](https://img.shields.io/badge/PyTorch_Lightning-792EE5?logo=lightning&logoColor=white)

Computer-vision pipeline that trains lightweight CNN classifiers on **eye** and **mouth** close-up images (with a **noise** class for background),
e.g. for detecting signs of fatigue. Models use a MobileNetV2 backbone adapted to single-channel (grayscale) input, trained with PyTorch Lightning.

## Pipeline

1. **Data processing** (`src/data_processing/`) — cleaning raw images and copying them into processed folders
2. **Feature engineering** (`src/features/`) — transforms and dataset preparation
3. **Model** (`src/models/model_architecture.py`) — MobileNetV2 backbone, binary classifier, accuracy and F1 metrics
4. **Training** (`src/models/train.py`) — PyTorch Lightning trainer; history saved to `models/model_history.json`
5. **Reporting** (`src/utils/make_report_on_training.py`) — training curves and figures in `reports/`

All paths and hyper-parameters are in [`config.yaml`](config.yaml).

## Run

```bash
pip install -r requirements.txt
# edit config.yaml so data_sources point to your image folders
python src/main.py
```
