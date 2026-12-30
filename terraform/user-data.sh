#!/bin/bash
set -euo pipefail

dnf update -y
dnf install -y docker git
systemctl enable --now docker

# Install Docker Compose v2 plugin
mkdir -p /usr/local/lib/docker/cli-plugins
curl -SL "https://github.com/docker/compose/releases/latest/download/docker-compose-linux-x86_64" \
  -o /usr/local/lib/docker/cli-plugins/docker-compose
chmod +x /usr/local/lib/docker/cli-plugins/docker-compose

usermod -aG docker ec2-user || true

APP_DIR="/opt/hostops"
rm -rf "$APP_DIR"
git clone "${repo_url}" "$APP_DIR"

cat <<EOF > "$APP_DIR/.env"
DB_NAME=${db_name}
DB_USER=${db_user}
DB_PASS=${db_password}
EOF

cd /opt/hostops/website
docker compose up -d --build
