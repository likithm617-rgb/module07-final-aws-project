# Module 07: Final AWS Cloud Deployment Project

Full-stack serverless web application deployed in **ap-south-1**, integrating five AWS services with automated CI/CD via GitHub Actions.

## Live Links
- **Frontend (Amazon S3):** `http://likith-portfolio-s3-2027.s3-website.ap-south-1.amazonaws.com`
- **Backend API (API Gateway):** `https://ble35w83w7.execute-api.ap-south-1.amazonaws.com`
- **GitHub Repository:** `https://github.com/likithm617-rgb/module07-final-aws-project`

## Architecture
See [docs/architecture.md](docs/architecture.md) for the full diagram and component breakdown.

- **Frontend:** `frontend/index.html` calls the live API Gateway endpoint using `fetch()`.
- **Backend:** `lambda/handler.py` runs on AWS Lambda (`likith-hello-api`) and returns JSON status data with CORS headers.
- **API Layer:** HTTP API Gateway (`ble35w83w7`, `$default` stage, Auto deploy enabled) handles routing and CORS.
- **Security:** Scoped IAM policies (least privilege) for both Lambda execution and GitHub Actions S3 deployment.
- **Monitoring:** CloudWatch Logs (`/aws/lambda/likith-hello-api`) captures live API invocations.
- **CI/CD:** `.github/workflows/deploy.yml` validates `frontend/index.html` on PRs and deploys to S3 on pushes to `main`.

## Project Structure
```text
.
├── .github/workflows/deploy.yml   # GitHub Actions S3 deployment pipeline
├── docs/
│   ├── architecture.md            # AWS architecture diagram & service summary
│   └── screenshots/               # CloudWatch, IAM, and live site screenshots
├── frontend/index.html            # Static frontend wired to API Gateway
├── lambda/handler.py              # AWS Lambda Python handler
└── README.md
