output "alb_dns_name" {
  description = "Public DNS endpoint for the HostOps panel"
  value       = aws_lb.app.dns_name
}

output "ec2_public_ip" {
  description = "EC2 public IP (for SSH triage if key_name is set)"
  value       = aws_instance.web.public_ip
}

output "vpc_id" {
  description = "Created VPC ID"
  value       = aws_vpc.main.id
}
