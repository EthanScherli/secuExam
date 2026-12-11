FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y openssh-server iproute2 netcat-openbsd curl && rm -rf /var/lib/apt/lists/*
RUN mkdir /var/run/sshd && \
    useradd -m -s /bin/bash relay && \
    echo "relay:hoth2026" | chpasswd && \
    echo "PermitRootLogin yes" >> /etc/ssh/sshd_config
RUN echo "Bienvenue sur le Relais Holonet (172.23.0.10) - Compte de maintenance: relay / hoth2026" > /etc/issue.net && \
    echo "Banner /etc/issue.net" >> /etc/ssh/sshd_config
EXPOSE 22
CMD ["/usr/sbin/sshd", "-D"]
