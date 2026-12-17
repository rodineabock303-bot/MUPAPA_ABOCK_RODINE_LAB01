# UPL Mining Data Platform — LAB-01

## Prérequis
- Ubuntu Server 24.04 LTS (VMware)
- Python 3.12
- Docker + Docker Compose
- SQL Server 2025 Express (Windows)
- ODBC Driver 18 for SQL Server

## Étapes d'exécution

### 1. Ubuntu
```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv curl wget git net-tools
mkdir -p ~/mining-data-platform
cd ~/mining-data-platform
python3 -m venv .venv_lab
source .venv_lab/bin/activate
pip install --upgrade pip
pip install kedro boto3 python-dotenv pyodbc