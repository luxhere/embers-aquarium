FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir .
ENV AQUARIUM_HOST=0.0.0.0 AQUARIUM_PORT=8765 AQUARIUM_DATA=/data/aquarium.json
VOLUME ["/data"]
EXPOSE 8765
CMD ["aquarium"]
