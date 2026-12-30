FROM kong:3.9.5

LABEL org.opencontainers.image.authors="ILM <ilm@omnitrust.com>" \
      org.opencontainers.image.title="ILM Kong" \
      org.opencontainers.image.description="Kong image for ILM with current operating system packages" \
      org.opencontainers.image.source="https://github.com/OmniTrustILM/api-gateway-kong"

# The workflows pass a new value in every run, so the upgrade below never comes from the build cache.
ARG PACKAGES_REFRESHED

USER root
RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*
USER 100
