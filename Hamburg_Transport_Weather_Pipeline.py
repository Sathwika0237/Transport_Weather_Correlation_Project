# Install Declarative Automation Bundles package locally
# pip install databricks-bundles==0.275.0
#
# copy contents into resources/Hamburg_Transport_Weather_Pipeline.py
from databricks.bundles.jobs import Job


Hamburg_Transport_Weather_Pipeline = Job.from_dict(
    {
        "name": "Hamburg Transport Weather Pipeline",
        "tasks": [
            {
                "task_key": "Bronze_Ingestion",
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/sathwikareddy.mandha@stud.srh-university.de/transport_weather_project/01_Bronze_Ingestion",
                    "source": "WORKSPACE",
                },
            },
            {
                "task_key": "Silver_Cleaning",
                "depends_on": [
                    {
                        "task_key": "Bronze_Ingestion",
                    },
                ],
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/sathwikareddy.mandha@stud.srh-university.de/transport_weather_project/02_Silver_Cleaning",
                    "source": "WORKSPACE",
                },
            },
            {
                "task_key": "Gold_Aggregation",
                "depends_on": [
                    {
                        "task_key": "Silver_Cleaning",
                    },
                ],
                "notebook_task": {
                    "notebook_path": "/Workspace/Users/sathwikareddy.mandha@stud.srh-university.de/transport_weather_project/03_Gold_Aggregation",
                    "source": "WORKSPACE",
                },
            },
        ],
        "queue": {
            "enabled": True,
        },
        "performance_target": "PERFORMANCE_OPTIMIZED",
    }
)
