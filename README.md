# keda-test

Script usage:

python k8s_deploy.py --kubeconfig ~/.kube/config --create-deployment config.yaml

python k8s_deploy.py --status <deployment_id>

Example of config.yaml for a sample deployment:

image: nginx:latest
cpu:
  requests: "100m"
  limits: "500m"
memory:
  requests: "128Mi"
  limits: "512Mi"
ports:
  - 80
autoscaling:
  cpu: 70
  memory: 75
keda:
  event_source:
    type: kafka
    bootstrap_servers: <broker>
    topic: <topic>
    consumer_group: <group>
