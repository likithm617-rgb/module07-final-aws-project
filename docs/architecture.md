# Architecture Overview — Module 07

```text
[User Browser]
      │
      ├──► (HTTP GET) ──► [Amazon S3: likith-portfolio-s3-2027] (Static Website)
      │                          ▲
      │                    (GitHub Actions CI/CD)
      │
      └──► (Fetch API) ─► [Amazon API Gateway: ble35w83w7] ($default stage, CORS enabled)
                                 │
                                 ▼
                          [AWS Lambda: likith-hello-api] ──► [CloudWatch: /aws/lambda/likith-hello-api]
                                 │
                          (AWS IAM Role)
