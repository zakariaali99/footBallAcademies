# Deployment Checklist

## Pre-Deployment

### Code Review
- [ ] All tests passing
- [ ] Code coverage > 80%
- [ ] No TODO or FIXME comments in production code
- [ ] No debug prints or console.log

### Security Checklist
- [ ] `DEBUG = False` in settings
- [ ] Strong `SECRET_KEY` generated
- [ ] `ALLOWED_HOSTS` properly configured
- [ ] HTTPS enabled (SSL/TLS)
- [ ] CSRF cookie secure
- [ ] Session cookie secure

### Dependencies
- [ ] All packages installed and locked
- [ ] Requirements file updated
- [ ] No known vulnerabilities in dependencies

## Environment Configuration

### Required Environment Variables
```bash
DJANGO_SECRET_KEY=<generated-secret-key>
DJANGO_DEBUG=0
DJANGO_ALLOWED_HOSTS=example.com,www.example.com
DATABASE_URL=postgres://user:pass@host:5432/dbname
REDIS_URL=redis://localhost:6379/1
```

### Optional Variables
```bash
EMAIL_HOST=smtp.example.com
EMAIL_PORT=587
EMAIL_USE_TLS=1
EMAIL_HOST_USER=your-email@example.com
EMAIL_HOST_PASSWORD=your-password
```

## Database

### Pre-Migration
- [ ] Backup production database
- [ ] Test migrations on staging first
- [ ] Verify foreign key relationships

### Running Migrations
```bash
python manage.py migrate --settings=academy_project.settings_production
```

### Post-Migration
- [ ] Verify all tables created
- [ ] Check indexes exist
- [ ] Test data integrity

## Static Files

### Collect Static
```bash
python manage.py collectstatic --noinput --settings=academy_project.settings_production
```

### Verify
- [ ] CSS files served correctly
- [ ] JavaScript files accessible
- [ ] Images and fonts loaded

## Media Files

### Configure
- [ ] Media directory writable
- [ ] S3 or cloud storage configured (if using)
- [ ] File upload permissions set

### Backup
- [ ] Existing media backed up
- [ ] Upload size limits configured

## Server Configuration

### Web Server (Nginx Example)
```nginx
server {
    listen 80;
    server_name example.com;
    return 301 https://example.com$request_uri;
}

server {
    listen 443 ssl http2;
    server_name example.com;
    
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;
    
    location /static/ {
        alias /path/to/static/;
        expires 30d;
    }
    
    location /media/ {
        alias /path/to/media/;
        expires 7d;
    }
    
    location / {
        proxy_pass http://unix:/path/to/gunicorn.sock;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Gunicorn
```bash
gunicorn academy_project.wsgi:application \
    --bind unix:/path/to/gunicorn.sock \
    --workers 3 \
    --timeout 120 \
    --access-logfile /path/to/access.log \
    --error-logfile /path/to/error.log
```

## Application Settings

### Production Settings
```python
DEBUG = False
ALLOWED_HOSTS = ['example.com', 'www.example.com']
SECURE_HSTS_SECONDS = 3600
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
X_FRAME_OPTIONS = 'DENY'
```

## Monitoring

### Health Check
```bash
curl -I https://example.com/health/
```
Expected: 200 OK

### Error Tracking
- [ ] Sentry or similar configured
- [ ] Error notifications set up
- [ ] Log aggregation working

### Performance
- [ ] New Relic or similar installed
- [ ] Database query monitoring
- [ ] Cache hit rates acceptable

## Testing

### Smoke Tests
- [ ] Homepage loads
- [ ] Login works
- [ ] Core features functional

### Load Testing
- [ ] 100 concurrent users
- [ ] Response time < 2 seconds
- [ ] No 500 errors

## Rollback Plan

### Database Rollback
```bash
python manage.py migrate <app> <previous_migration>
```

### Code Rollback
```bash
git revert <commit-hash>
git push
```

### Quick Rollback Commands
```bash
# Restore DEBUG mode temporarily
export DJANGO_DEBUG=1

# Switch to fallback database
export DATABASE_URL=sqlite:///db.sqlite3
```

## Post-Deployment

### Verification
- [ ] All URLs accessible
- [ ] Forms submission working
- [ ] File uploads working
- [ ] Email sending working

### Monitoring
- [ ] Check error logs
- [ ] Monitor response times
- [ ] Watch server resources

### Documentation
- [ ] Update deployment docs
- [ ] Record any issues encountered
- [ ] Document emergency contacts

## Emergency Contacts

| Role | Name | Contact |
|------|------|---------|
| DevOps Lead | - | - |
| Backend Lead | - | - |
| DBA | - | - |
| Infrastructure | - | - |

## Quick Reference

### Common Commands
```bash
# Deploy
git pull origin main
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo systemctl restart gunicorn

# Rollback
git revert HEAD
git push
sudo systemctl restart gunicorn

# Check logs
sudo tail -f /var/log/gunicorn/error.log
sudo tail -f /var/log/nginx/access.log
```

### File Locations
- Project: `/opt/academy/`
- Virtualenv: `/opt/academy/venv/`
- Logs: `/var/log/academy/`
- Static: `/var/www/academy/static/`
- Media: `/var/www/academy/media/`

## Version Control

| Version | Date | Changes | Deployed By |
|---------|------|---------|-------------|
| 1.0.0 | - | Initial deployment | - |