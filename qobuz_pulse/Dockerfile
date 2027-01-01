FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    ca-certificates \
    libportaudio2 \
    libasound2-plugins \
    libsndfile1 \
    pulseaudio-utils \
    alsa-utils \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir \
    "qobuz-proxy[local] @ git+https://github.com/leolobato/qobuz-proxy.git@v1.8.0"

ENV QOBUZPROXY_DATA_DIR=/data
ENV QOBUZPROXY_BACKEND=local
ENV QOBUZPROXY_DEVICE_NAME=Qobuz-HA
ENV QOBUZPROXY_AUDIO_DEVICE=default
ENV QOBUZPROXY_LOCAL_AUDIO_UI=true

WORKDIR /data
COPY run.sh launcher.py /
RUN chmod +x /run.sh
CMD ["/run.sh"]
