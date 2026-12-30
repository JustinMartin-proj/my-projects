CREATE TABLE IF NOT EXISTS sites (
    id SERIAL PRIMARY KEY,
    domain VARCHAR(150) NOT NULL UNIQUE,
    plan VARCHAR(50) NOT NULL DEFAULT 'Managed WordPress',
    runtime VARCHAR(30) NOT NULL DEFAULT 'PHP 8.3',
    ssl_status VARCHAR(20) NOT NULL DEFAULT 'Active',
    status VARCHAR(20) NOT NULL DEFAULT 'running',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO sites (domain, plan, runtime, ssl_status, status) VALUES
('shop-demo.example.com', 'Managed WordPress', 'PHP 8.3', 'Active', 'running'),
('client-portal.example.com', 'cPanel Linux', 'Nginx + Static', 'Pending DNS', 'running'),
('legacy-blog.example.com', 'Managed WordPress', 'PHP 8.1', 'Expired', 'suspended');
;
