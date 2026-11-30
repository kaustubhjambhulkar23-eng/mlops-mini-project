import mlflow
import dagshub 

mlflow.set_tracking_uri("https://dagshub.com/kaustubhjambhulkar23-eng/mlops-mini-project.mlflow")
dagshub.init(repo_owner='kaustubhjambhulkar23-eng', repo_name='mlops-mini-project', mlflow=True)

import mlflow
with mlflow.start_run():
  mlflow.log_param('parameter name', 'value')
  mlflow.log_metric('metric name', 1)