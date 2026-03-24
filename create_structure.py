import os

BASE_DIR = "."  # current directory (IMPORTANT)

folders = [
    "services/modbus_collector",
    "services/processing_service",
    "services/opcua_bridge",
    "services/api_gateway",
    "tests",
    "k8s/deployments",
    "k8s/services",
    "k8s/ingress"
]

files = [
    "tests/test_modbus.py",
    "tests/test_processing.py",
    "tests/test_api.py",
    "requirements.txt",
    "docker-compose.yml",
    "README.md"
]

def create_structure():
    for folder in folders:
        os.makedirs(os.path.join(BASE_DIR, folder), exist_ok=True)

    for file in files:
        file_path = os.path.join(BASE_DIR, file)
        if not os.path.exists(file_path):
            with open(file_path, "w") as f:
                f.write("")

    print("✅ Subfolders and files created inside current directory!")

if __name__ == "__main__":
    create_structure()