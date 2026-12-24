FROM mcr.microsoft.com/devcontainers/python:3.12-bookworm

ARG CODEQL_VERSION=2.27.7
ARG CODEQL_SHA256=3305b7323394d5a0e31b1804bdb6869ecb79417d14b8a7d1ae66e5fdc347ff60
ENV PATH="/opt/codeql:${PATH}"

RUN curl -fsSL --retry 3 -o /tmp/codeql.tar.gz \
        "https://github.com/github/codeql-action/releases/download/codeql-bundle-v${CODEQL_VERSION}/codeql-bundle-linux64.tar.gz" \
    && echo "${CODEQL_SHA256}  /tmp/codeql.tar.gz" | sha256sum -c - \
    && tar -xzf /tmp/codeql.tar.gz -C /opt \
    && rm /tmp/codeql.tar.gz \
    && python --version \
    && codeql version
