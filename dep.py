import subprocess
import sys
from kubernetes import client, config

def connect_to_cluster(kubeconfig_path):
    try:
        config.load_kube_config(config_file=kubeconfig_path)
    except Exception as e:
        print(f"Failed to connect to cluster: {e}")
        sys.exit(1)

def install_helm():
    try:
        subprocess.run(["helm", "version"], check=True)
    except subprocess.CalledProcessError:
        subprocess.run(["curl", "-fsSL", "https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3"], check=True)
        subprocess.run(["bash"], check=True)

def install_keda():
    subprocess.run(["helm", "repo", "add", "kedacore", "https://kedacore.github.io/charts"], check=True)
    subprocess.run(["helm", "repo", "update"], check=True)
    subprocess.run(["helm", "install", "keda", "kedacore/keda"], check=True)

def get_cluster_summary():
    subprocess.run(["kubectl", "get", "nodes"])
    subprocess.run(["kubectl", "get", "pods", "-A"])
