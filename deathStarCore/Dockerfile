FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y openssh-server && rm -rf /var/lib/apt/lists/*
RUN mkdir /var/run/sshd && \
    useradd -m -s /bin/bash moff && \
    echo "moff:t4rk1n!" | chpasswd
RUN chmod u+s /usr/bin/find
RUN echo "FLAG5{D34TH_ST4R_R00T_D3STR0Y3D}" > /root/flag_final.txt && \
    chmod 600 /root/flag_final.txt
EXPOSE 22
CMD ["/usr/sbin/sshd", "-D"]
