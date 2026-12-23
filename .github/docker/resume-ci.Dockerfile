FROM ubuntu:24.04

LABEL org.opencontainers.image.source="https://github.com/Aeomanate/ChatGPT-Resume-Builder"

ARG DEBIAN_FRONTEND=noninteractive

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        bash \
        ca-certificates \
        coreutils \
        findutils \
        fontconfig \
        git \
        jq \
        libreoffice-writer \
        python3 \
        poppler-utils \
        unzip \
        zip \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /usr/local/share/fonts/truetype/nunito-sans
COPY AeoCurResumeBuilder/definitions/assets/fonts/*.ttf /usr/local/share/fonts/truetype/nunito-sans/
RUN fc-cache -f /usr/local/share/fonts/truetype/nunito-sans \
    && font_file="$(fc-match -f '%{file}' 'Nunito Sans:style=Regular')" \
    && test "$font_file" = "/usr/local/share/fonts/truetype/nunito-sans/NunitoSans-regular.ttf"

RUN groupadd --gid 10001 target \
    && useradd --uid 10001 --gid 10001 --no-create-home --shell /usr/sbin/nologin target

ENV HOME=/tmp/harness-target-home
WORKDIR /workspace
USER 10001:10001
