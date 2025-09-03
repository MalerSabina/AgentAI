# 🐳 Docker Setup for AI Agent Project

This document explains how to run your AI Agent project using Docker and Docker Compose.

## 📋 Prerequisites

- Docker Desktop installed and running
- Docker Compose (included with Docker Desktop)
- At least 4GB of available RAM

## 🚀 Quick Start

### 1. Development Environment

```bash
# Clone and navigate to project
cd /Users/smaler/PycharmProjects/AgentAI

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### 2. Production Environment

```bash
# Copy environment file
cp env.example .env

# Edit .env with secure passwords
nano .env

# Start production stack
docker-compose -f docker-compose.prod.yml up -d

# View logs
docker-compose -f docker-compose.prod.yml logs -f
```

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   FastAPI App   │    │  Celery Worker  │    │   Redis Broker  │
│   (Port 8000)   │◄──►│   (Background)  │◄──►│   (Port 6379)   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   API Routes    │    │  Task Queue     │    │  Data Storage   │
│   & Endpoints   │    │  & Processing   │    │  & Results      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 📁 Docker Files Explained

### `Dockerfile`
- **Development** Docker image
- Single-stage build
- Includes build tools for development

### `Dockerfile.prod`
- **Production** Docker image
- Multi-stage build for smaller size
- Security-focused with non-root user
- Optimized for production workloads

### `docker-compose.yml`
- **Development** environment
- All services exposed for easy debugging
- Volume mounts for live code changes

### `docker-compose.prod.yml`
- **Production** environment
- Security hardening (localhost binding)
- Resource limits and reservations
- Password-protected Redis

## 🔧 Services

### 1. **Redis** (Message Broker)
```yaml
redis:
  image: redis:7-alpine
  ports: ["6379:6379"]
  volumes: [redis_data:/data]
  command: redis-server --appendonly yes
```

**Purpose:**
- Celery message broker
- Task result storage
- Session data (if needed)

### 2. **FastAPI App**
```yaml
app:
  build: .
  ports: ["8000:8000"]
  depends_on: [redis]
  volumes: [./config:/app/config, ./agents:/app/agents]
```

**Purpose:**
- Main API server
- Agent management
- Request handling

### 3. **Celery Worker**
```yaml
celery_worker:
  build: .
  command: celery -A tasks.celery_app worker --loglevel=info
  depends_on: [redis, app]
```

**Purpose:**
- Background task processing
- AI agent execution
- Asynchronous operations

### 4. **Celery Flower** (Optional)
```yaml
celery_flower:
  build: .
  ports: ["5555:5555"]
  command: celery -A tasks.celery_app flower --port=5555
```

**Purpose:**
- Task monitoring dashboard
- Worker status
- Performance metrics

## 🛠️ Usage Commands

### Development Commands

```bash
# Start all services
docker-compose up -d

# Start specific service
docker-compose up -d app

# View logs
docker-compose logs -f app
docker-compose logs -f celery_worker

# Execute commands in container
docker-compose exec app python -c "print('Hello from container')"
docker-compose exec redis redis-cli ping

# Rebuild and restart
docker-compose up -d --build

# Stop all services
docker-compose down

# Stop and remove volumes
docker-compose down -v
```

### Production Commands

```bash
# Start production stack
docker-compose -f docker-compose.prod.yml up -d

# Scale workers
docker-compose -f docker-compose.prod.yml up -d --scale celery_worker=3

# View production logs
docker-compose -f docker-compose.prod.yml logs -f

# Update production
docker-compose -f docker-compose.prod.yml pull
docker-compose -f docker-compose.prod.yml up -d
```

## 🔍 Monitoring & Debugging

### 1. **Service Status**
```bash
# Check all services
docker-compose ps

# Check specific service
docker-compose ps app

# View service details
docker-compose exec app curl -f http://localhost:8000/
```

### 2. **Logs Analysis**
```bash
# Follow all logs
docker-compose logs -f

# Follow specific service
docker-compose logs -f celery_worker

# Search logs
docker-compose logs app | grep "ERROR"
```

### 3. **Resource Usage**
```bash
# Container stats
docker stats

# Specific container
docker stats agentai_app agentai_celery_worker
```

## 🚨 Troubleshooting

### Common Issues

#### 1. **Port Already in Use**
```bash
# Check what's using the port
lsof -i :8000
lsof -i :6379

# Kill process or change ports in docker-compose.yml
```

#### 2. **Redis Connection Issues**
```bash
# Check Redis container
docker-compose exec redis redis-cli ping

# Check Redis logs
docker-compose logs redis

# Restart Redis
docker-compose restart redis
```

#### 3. **Celery Worker Not Processing**
```bash
# Check worker status
docker-compose exec celery_worker celery -A tasks.celery_app inspect active

# Check broker connection
docker-compose exec celery_worker celery -A tasks.celery_app inspect ping

# Restart worker
docker-compose restart celery_worker
```

#### 4. **Build Failures**
```bash
# Clean build cache
docker system prune -a

# Rebuild without cache
docker-compose build --no-cache

# Check Dockerfile syntax
docker build -t test .
```

## 🔒 Security Considerations

### Development
- All ports exposed for easy debugging
- No authentication on Redis
- Full volume access for development

### Production
- Redis password protected
- Services bound to localhost only
- Resource limits enforced
- Non-root user execution
- Read-only config volumes

## 📊 Performance Tuning

### Resource Limits
```yaml
deploy:
  resources:
    limits:
      memory: 1G
      cpus: '0.5'
    reservations:
      memory: 512M
      cpus: '0.25'
```

### Celery Optimization
```yaml
celery_worker:
  command: celery -A tasks.celery_app worker --loglevel=info --concurrency=4 --max-tasks-per-child=1000
```

### Redis Optimization
```yaml
redis:
  command: redis-server --appendonly yes --maxmemory 512mb --maxmemory-policy allkeys-lru
```

## 🌐 Access Points

| Service | URL | Purpose |
|---------|-----|---------|
| **FastAPI** | http://localhost:8000 | Main API |
| **FastAPI Docs** | http://localhost:8000/docs | API Documentation |
| **Celery Flower** | http://localhost:5555 | Task Monitoring |
| **Redis** | localhost:6379 | Message Broker |

## 📝 Environment Variables

Create a `.env` file based on `env.example`:

```bash
# Copy example
cp env.example .env

# Edit with your values
nano .env
```

Key variables:
- `REDIS_PASSWORD`: Secure Redis password
- `FLOWER_USER`: Flower dashboard username
- `FLOWER_PASSWORD`: Flower dashboard password
- `ENVIRONMENT`: development/production
- `LOG_LEVEL`: DEBUG/INFO/WARNING/ERROR

## 🚀 Deployment Checklist

### Development
- [ ] Docker Desktop running
- [ ] Ports 8000, 6379, 5555 available
- [ ] `.env` file configured (optional)
- [ ] Run `docker-compose up -d`

### Production
- [ ] Secure `.env` file configured
- [ ] Firewall rules configured
- [ ] SSL certificates ready
- [ ] Monitoring setup
- [ ] Backup strategy
- [ ] Run `docker-compose -f docker-compose.prod.yml up -d`

## 🎯 Next Steps

1. **Start with development**: `docker-compose up -d`
2. **Test the API**: Visit http://localhost:8000/docs
3. **Monitor tasks**: Visit http://localhost:5555
4. **Customize configuration**: Edit `config/` files
5. **Scale for production**: Use production compose file

Your AI Agent system is now containerized and ready to run! 🎉

