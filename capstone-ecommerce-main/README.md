# Capstone Project: Resilient Container Platform & CI/CD

## Project Overview

This project demonstrates the design, deployment, and automation of a resilient cloud-native e-commerce platform on Amazon Web Services (AWS). The application was modernized into a containerized architecture using Amazon ECS on AWS Fargate to provide high availability, scalability, and automated deployment.

The platform integrates several AWS services to improve reliability, performance, and operational efficiency:

- **Amazon ECS (Fargate)** for container orchestration.
- **Application Load Balancer (ALB)** for distributing incoming traffic.
- **Amazon RDS (MySQL)** for persistent relational data storage.
- **Amazon ElastiCache (Redis)** to improve application performance through caching.
- **Amazon SQS** for asynchronous order processing.
- **Amazon ECR** for storing Docker container images.
- **AWS CodePipeline** and **AWS CodeBuild** for Continuous Integration and Continuous Deployment (CI/CD).
- **AWS CloudFormation** for Infrastructure as Code (IaC).
- **Amazon CloudWatch** for monitoring and observability.
- **AWS Backup** for automated database backups.
- **Amazon Route 53** for DNS failover and health monitoring.

The project demonstrates how modern cloud-native applications can be deployed using containerization, automated infrastructure provisioning, continuous delivery, monitoring, and disaster recovery principles.



## Project Objectives

The main objectives of this project were to:

- Deploy a highly available containerized application using Amazon ECS on AWS Fargate.
- Distribute application traffic through an Application Load Balancer across multiple Availability Zones.
- Store application data using Amazon RDS.
- Improve performance using Amazon ElastiCache (Redis).
- Decouple backend processing using Amazon SQS.
- Automate infrastructure deployment using AWS CloudFormation.
- Build and deploy Docker images automatically using AWS CodePipeline and AWS CodeBuild.
- Configure monitoring using Amazon CloudWatch.
- Configure automated backups using AWS Backup.
- Implement Route 53 DNS failover for improved resilience.



## Architecture Diagram

> **Note:** The architecture diagram below illustrates the overall solution architecture, showing the interaction between the application, networking, compute, storage, monitoring, disaster recovery, and CI/CD services.




                    GitHub Repository
                           │
                           ▼
                  AWS CodePipeline
                           │
                           ▼
                  AWS CodeBuild
                           │
            Builds Docker Images
                           │
                           ▼
                   Amazon ECR
                  /           \
                 ▼             ▼
      Frontend Image      Backend Image
                 │             │
                 └──────┬──────┘
                        ▼
                 Amazon ECS (Fargate)
                        │
            Application Load Balancer
                        │
        ┌───────────────┼────────────────┐
        ▼               ▼                ▼
   Amazon RDS     Amazon ElastiCache   Amazon SQS
    (MySQL)          (Redis)         (Orders Queue)
                                           │
                                           ▼
                                  Worker Container

Monitoring:
- Amazon CloudWatch

Disaster Recovery:
- AWS Backup
- Amazon Route 53 Health Checks & DNS Failover
  

![Architecture](architecture/architecture-diagram.png)

## AWS Services Used

| AWS Service | Purpose |
|-------------|---------|
| Amazon ECS (Fargate) | Runs the frontend and backend containers without managing servers. |
| Application Load Balancer | Distributes incoming traffic across ECS tasks for high availability. |
| Amazon ECR | Stores Docker images used by the ECS services. |
| Amazon RDS (MySQL) | Provides managed relational database storage. |
| Amazon ElastiCache (Redis) | Improves performance by caching frequently requested data. |
| Amazon SQS | Decouples asynchronous order processing between services. |
| AWS CodePipeline | Automates the CI/CD workflow from source code to deployment. |
| AWS CodeBuild | Builds Docker images and triggers ECS deployments. |
| AWS CloudFormation | Provisions AWS infrastructure using Infrastructure as Code. |
| Amazon CloudWatch | Collects metrics, logs, and monitors application health. |
| AWS Backup | Automates database backup scheduling and retention. |
| Amazon Route 53 | Provides DNS failover and health monitoring for the application. |


# Repository Structure

The project is organized into separate directories to improve maintainability and follow Infrastructure as Code (IaC) best practices.

```text
capstone-ecommerce/
│
├── README.md
│
├── app/
│   ├── web/
│   │   ├── app.py
│   │   ├── Dockerfile
│   │   └── requirements.txt
│   │
│   └── worker/
│       ├── worker.py
│       ├── Dockerfile
│       └── requirements.txt
│
├── infrastructure/
│   ├── 01-vpc.yaml
│   ├── 02-security-groups.yaml
│   ├── 03-rds.yaml
│   ├── 04-elasticache.yaml
│   ├── 05-sqs.yaml
│   ├── 06-ecr.yaml
│   ├── 07-ecs.yaml
│   ├── 08-alb.yaml
│   ├── 09-ecs-services.yaml
│   ├── 10-backup.yaml
│   ├── 11-route53.yaml
│   ├── 12-cloudwatch.yaml
│   └── main.yaml
│
└── pipeline/
    └── buildspec.yml
```



# Infrastructure as Code (IaC)

The entire cloud environment was provisioned using **AWS CloudFormation**, allowing the infrastructure to be deployed consistently and repeatedly.

The infrastructure templates provision the following AWS resources:

| Template | Purpose |
|----------|---------|
| **01-vpc.yaml** | Creates the Virtual Private Cloud (VPC), subnets, route tables, and networking resources. |
| **02-security-groups.yaml** | Defines security groups for ECS, RDS, Redis, and the Application Load Balancer. |
| **03-rds.yaml** | Deploys the Amazon RDS MySQL database. |
| **04-elasticache.yaml** | Creates the Amazon ElastiCache (Redis) cluster. |
| **05-sqs.yaml** | Creates the Amazon SQS queue used for asynchronous processing. |
| **06-ecr.yaml** | Creates Amazon Elastic Container Registry (ECR) repositories for Docker images. |
| **07-ecs.yaml** | Deploys the Amazon ECS cluster. |
| **08-alb.yaml** | Creates the Application Load Balancer and target groups. |
| **09-ecs-services.yaml** | Deploys the frontend and backend ECS services. |
| **10-backup.yaml** | Configures AWS Backup plans and backup vaults. |
| **11-route53.yaml** | Configures Route 53 DNS failover and health checks. |
| **12-cloudwatch.yaml** | Creates CloudWatch monitoring resources and alarms. |
| **main.yaml** | Main CloudFormation template that orchestrates the deployment of all nested stacks. |

The Infrastructure as Code approach provides:

- Consistent deployments
- Repeatable infrastructure provisioning
- Easier maintenance
- Version-controlled infrastructure
- Reduced manual configuration errors



# Continuous Integration and Continuous Deployment (CI/CD)

A fully automated CI/CD pipeline was implemented using AWS CodePipeline and AWS CodeBuild to streamline application delivery. The pipeline automatically retrieves the latest source code from GitHub, builds the application, creates Docker images, pushes the images to Amazon Elastic Container Registry (ECR), and triggers a new deployment of the Amazon ECS services.

## CI/CD Workflow

The deployment workflow follows these steps:

1. A developer pushes code changes to the GitHub repository.
2. AWS CodePipeline detects the change through the configured GitHub connection.
3. AWS CodeBuild starts a new build.
4. Docker images for both the frontend and backend applications are built.
5. The Docker images are pushed to Amazon ECR.
6. CodeBuild triggers an ECS rolling deployment using the AWS CLI.
7. Amazon ECS replaces the running tasks with the updated containers without downtime.

This approach minimizes manual deployment steps while ensuring new application versions are deployed consistently.



## Build Process

The build process is defined in the `pipeline/buildspec.yml` file.

The build specification performs the following tasks:

- Installs the required dependencies.
- Authenticates with Amazon ECR.
- Builds Docker images for both the frontend and backend applications.
- Tags Docker images using the latest commit hash.
- Pushes Docker images to Amazon ECR.
- Triggers new deployments for both ECS services using `aws ecs update-service`.

Using the commit hash as the Docker image tag makes it possible to identify exactly which version of the application is running.

![Codebuild](screenshots/codebuild-success.png)
![ECR](screenshots/ecr%20repositories.png)

## Deployment Strategy

The application uses the Amazon ECS **Rolling Update** deployment strategy.

During deployment:

- New tasks are started before old tasks are stopped.
- The Application Load Balancer routes traffic only to healthy containers.
- Running services remain available throughout the deployment process.
- Deployment progress can be monitored through Amazon ECS and Amazon CloudWatch.

This strategy provides zero or minimal downtime during application updates.


![ECS](screenshots/ecs%20rolling%20deployment.png)
![ECS](screenshots/ecs%20rolling%20deployment2.png)


## CI/CD Evidence

The following screenshots demonstrate the successful implementation of the deployment pipeline:

- CodePipeline successful execution
- CodeBuild successful build
- Amazon ECR repositories
- ECS rolling deployment

![AWS CodePipeline](screenshots/codepipeline-success.png)


# High Availability and Scalability

The application was designed using AWS best practices to improve availability, fault tolerance, and scalability. By combining managed AWS services with container orchestration, the solution can continue serving requests while supporting application updates and infrastructure changes.

## Amazon ECS (AWS Fargate)

The application runs as Docker containers on Amazon ECS using AWS Fargate. Two services were deployed:

- **Frontend Service** – Handles incoming client requests.
- **Backend Worker Service** – Processes asynchronous tasks.

Running containers on Fargate eliminates the need to provision or manage EC2 instances, allowing AWS to handle server provisioning, scaling, and infrastructure maintenance.



## Application Load Balancer (ALB)

An Application Load Balancer (ALB) distributes incoming traffic across the running ECS tasks.

The ALB provides:

- High availability across Availability Zones.
- Health checks for application containers.
- Automatic routing of traffic to healthy targets.
- Zero-downtime support during rolling deployments.

The ALB serves as the public entry point for the application.
The screenshot below shows the Application Load Balancer successfully serving the deployed application.

![Application LB](screenshots/load%20balancer%20-application-running.png)



## Auto Scaling

Amazon ECS Service Auto Scaling was configured using a Target Tracking Scaling Policy.

The scaling policy automatically adjusts the number of running ECS tasks based on application demand.

The backend service was configured with:

- Target Tracking Scaling Policy
- CPU Utilization target of **70%**

This configuration enables the application to increase or decrease compute capacity automatically as workload changes.

![ECS AutoScaling](screenshots/ecs%20backend%20autoscaling.png)

## Amazon SQS

Amazon Simple Queue Service (SQS) was used to decouple application components.

Instead of processing long-running tasks synchronously, requests can be placed onto an SQS queue where they are processed independently by the backend worker service.

Benefits include:

- Reduced application latency
- Improved reliability
- Better workload distribution
- Independent scaling of worker services



## Amazon ElastiCache (Redis)

Amazon ElastiCache for Redis was provisioned to improve application performance by reducing repeated database queries.

Redis provides an in-memory caching layer capable of serving frequently requested information much faster than repeatedly querying the relational database.



## Amazon RDS (MySQL)

Amazon RDS provides the primary relational database for the application.

Using Amazon RDS offers:

- Managed database administration
- Automated maintenance
- Reliable persistent storage
- Integration with AWS Backup

The database stores application data used by the e-commerce platform.

![Amazon RDS](screenshots/rds.png)
![Amazon RDS](screenshots/rds2.png)

# Monitoring and Observability

Amazon CloudWatch was configured to provide monitoring for the deployed infrastructure.

CloudWatch was used to:

- Monitor ECS service metrics
- Monitor CPU utilization
- View application logs
- Observe ECS deployments
- Support Auto Scaling decisions

CloudWatch enables administrators to monitor application health and investigate operational issues using centralized logs and performance metrics.

![Cloudwatch metrics](screenshots/cloudwatch%20metrics.png)

# Disaster Recovery

To improve resilience, the solution incorporates multiple disaster recovery mechanisms.

## AWS Backup

AWS Backup was configured to automate protection of the Amazon RDS database.

The backup configuration includes:

- Backup Plan
- Backup Vault
- Scheduled backups
- Resource assignment

Automated backups reduce the risk of permanent data loss and support recovery in the event of database failures.

![AWS Backup](screenshots/backup%20plan.png)
![AWS Backup](screenshots/backup%20plan2.png)

## Amazon Route 53 Failover

Amazon Route 53 was configured with:

- Health Checks
- DNS Failover Routing

Route 53 continuously monitors application availability using health checks. If the primary endpoint becomes unavailable, Route 53 can direct traffic according to the configured failover routing policy, improving application availability during outages.


![Route 53 Health Checks](screenshots/route53%20healthcheck.png)
![Route 53 failover records](screenshots/route53-failover%20records.png)



# Challenges Encountered

During the implementation of this project, several challenges were encountered while deploying and integrating the AWS services.

Some of the key challenges included:

- Configuring Amazon ECS services and task definitions correctly.
- Setting up AWS CodePipeline and CodeBuild to automate Docker image builds and deployments.
- Managing IAM roles and permissions for ECS, CodeBuild, and other AWS services.
- Configuring networking between Amazon ECS, Amazon RDS, Amazon ElastiCache, and Amazon SQS.
- Validating Route 53 health checks and DNS failover configuration.
- Configuring AWS Backup plans and resource assignments.

Each challenge provided valuable practical experience in troubleshooting cloud infrastructure and understanding how AWS services integrate within a production-style environment.



# Lessons Learned

This capstone project provided hands-on experience in designing and deploying resilient cloud-native applications.

Key lessons learned include:

- The importance of Infrastructure as Code (IaC) for repeatable deployments.
- How container orchestration simplifies application deployment.
- How CI/CD pipelines reduce manual deployment effort.
- The role of monitoring in maintaining application reliability.
- The value of load balancing and automatic scaling in highly available architectures.
- The importance of disaster recovery planning through automated backups and DNS failover.

The project also strengthened practical skills in AWS networking, containerization, automation, and cloud architecture.



# Evidence of Completion

The following evidence is included within this repository.

## Infrastructure

- ECS Cluster
- ECS Services
- Application Load Balancer
- Amazon RDS
- Amazon ElastiCache
- Amazon SQS
- Amazon ECR
- Route 53
- AWS Backup
- Amazon CloudWatch

## CI/CD

- AWS CodePipeline successful execution
- AWS CodeBuild successful build
- Docker images stored in Amazon ECR
- ECS rolling deployment



## Monitoring & Disaster Recovery

- ECS Auto Scaling configuration
- CloudWatch monitoring
- AWS Backup configuration
- Route 53 Health Check
- Route 53 DNS Failover

Screenshots demonstrating these components are included in the project documentation.



# Future Improvements

Although the solution successfully demonstrates the core concepts of resilient cloud architecture, several enhancements could be implemented in future iterations.

Possible improvements include:

- Deploying the application using Amazon EKS (Kubernetes).
- Using Amazon ElastiCache replication groups with Multi-AZ support.
- Configuring AWS Secrets Manager for sensitive application credentials.
- Implementing Blue/Green deployments using AWS CodeDeploy.
- Adding automated integration and unit tests within the CI/CD pipeline.
- Implementing AWS WAF for improved application security.
- Creating CloudWatch dashboards for centralized monitoring.
- Configuring additional alarms and automated notifications using Amazon SNS.



# Conclusion

This project demonstrates the successful implementation of a resilient, containerized e-commerce platform on AWS using modern cloud-native practices.

Infrastructure was provisioned using AWS CloudFormation, application deployment was automated using AWS CodePipeline and AWS CodeBuild, container images were managed in Amazon ECR, and workloads were deployed on Amazon ECS using AWS Fargate.

Additional AWS services including Amazon RDS, Amazon ElastiCache, Amazon SQS, Amazon CloudWatch, AWS Backup, and Amazon Route 53 were integrated to improve scalability, availability, monitoring, and disaster recovery.

Overall, this capstone provided practical experience in Infrastructure as Code, container orchestration, continuous integration and deployment, monitoring, and resilient cloud architecture while reinforcing AWS DevOps engineering best practices.
