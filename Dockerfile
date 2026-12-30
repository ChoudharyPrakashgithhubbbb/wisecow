
FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive
ENV PATH="/usr/games:/usr/bin:${PATH}"

RUN apt-get update && apt-get install -y \
    bash \
    cowsay \
    fortune-mod \
    netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY wisecow.sh .
RUN sed -i 's/\r$//' wisecow.sh && chmod +x wisecow.sh

EXPOSE 4499
CMD ["./wisecow.sh"]
