# Docker Fundamentals

## What Docker is
Docker packages an application and its runtime dependencies into an image. A container is an instance created from an image.

## Key terms
- Image: packaged template.
- Container: running or stopped instance of an image.
- Dockerfile: image build instructions.
- Registry: image storage and distribution.
- Port mapping: connects a host port to a container port.
- Volume: storage that can persist beyond a container's lifetime.

## Useful commands
```powershell
docker --version
docker info
docker ps
docker ps -a
docker images
docker logs <container-name>
docker logs -f <container-name>
docker exec -it <container-name> sh
docker stop <container-name>
docker start <container-name>
docker rm <container-name>
```
Replace `<container-name>` with the real name; do not type the angle brackets. `docker ps` lists running containers; `docker ps -a` includes stopped ones.

## Dockerfile example
```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
COPY api.py .
EXPOSE 8000
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
```
- `FROM`: base image.
- `WORKDIR`: working directory inside image.
- `COPY`: copy files into image.
- `RUN`: build-time command.
- `EXPOSE`: documents intended container port; does not publish it to host.
- `CMD`: default startup command.

## Build and run
```powershell
docker build -t enterprise-ai-copilot .
docker run --rm -p 8000:8000 enterprise-ai-copilot
```
`-p 8000:8000` maps host port 8000 to container port 8000.

## .dockerignore
Example:
```dockerignore
.venv
.git
__pycache__
.pytest_cache
.env
*.pyc
```
This excludes unnecessary files and secrets from the build context. The filename should be `.dockerignore` at the build-context root.

## Troubleshooting
- **Daemon unavailable:** start Docker Desktop, wait for engine readiness, then run `docker info`.
- **Container exits:** inspect `docker ps -a` and `docker logs <container-name>`.
- **Cannot reach API:** confirm container is running, host port is published, and app listens on `0.0.0.0` inside the container.
- **Changes missing from image:** check build context and `.dockerignore`, then rebuild.

## Good practices
Do not bake secrets into images. Use environment configuration or a secret manager. Avoid deleting volumes unless intentionally deleting their data.
