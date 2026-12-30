# Web Hosting 

Lab project testing how a hosting control panel stack (Nginx reverse proxy, Flask API, PostgreSQL) runs inside Docker on an AWS EC2 instance provisioned by Terraform.

## What this is
A small 3-tier app (`website/`) built around domains, plans, runtimes, SSL states, and suspend/resume actions, paired with a split Terraform config (`terraform/`) for a custom VPC, ALB, security groups, and a `t3.micro` EC2 host.

## Layout
```text
.
├── .gitignore
├── README.md
├── terraform/   # providers, variables, vpc, subnets, igw, route tables, sgs, alb, ec2, user-data.sh
└── website/     # docker-compose.yml, db/init.sql, backend/, frontend/
```

## Run locally
```bash
cd website
docker compose up --build -d
```
Check `http://localhost` (and `/api/health`). Stop with `docker compose down -v`.

## Deploy with Terraform
Put your DB password in `terraform/terraform.tfvars` (ignored by Git):

```hcl
db_password = "change-me"
```

Then:

```bash
cd terraform
terraform init
terraform validate
terraform plan
terraform apply
```

Use the printed `alb_dns_name` output to reach the app. Destroy everything when done:

```bash
terraform destroy
```

## Notes / compromises
- No NAT Gateway: the EC2 instance sits in a public subnet so `user-data.sh` can clone the repo and pull images without paying for NAT.
- Local DB volume: PostgreSQL stays on the EC2 host via a Docker volume, so replacing the instance drops local data unless moved to RDS.

