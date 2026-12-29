FROM mcr.microsoft.com/devcontainers/python:3.12-bookworm

ARG CODEQL_VERSION=2.27.7
ARG CODEQL_SHA256_AMD64=3305b7323394d5a0e31b1804bdb6869ecb79417d14b8a7d1ae66e5fdc347ff60
ARG CODEQL_SHA256_ARM64=aaee40ab6b257c31016322b850a069936075b45f3819c62efca9863df5e4203f
ENV PATH="/opt/codeql:${PATH}"

RUN case "$(dpkg --print-architecture)" in \
        amd64) platform=linux64; sha256="${CODEQL_SHA256_AMD64}" ;; \
        arm64) platform=linux-arm64; sha256="${CODEQL_SHA256_ARM64}" ;; \
        *) echo "CodeQL has no Linux build for this architecture." >&2; exit 1 ;; \
    esac \
    && curl -fsSL --retry 3 -o /tmp/codeql.tar.gz \
        "https://github.com/github/codeql-action/releases/download/codeql-bundle-v${CODEQL_VERSION}/codeql-bundle-${platform}.tar.gz" \
    && echo "${sha256}  /tmp/codeql.tar.gz" | sha256sum -c - \
    && tar -xzf /tmp/codeql.tar.gz -C /opt \
    && rm /tmp/codeql.tar.gz \
    && python --version \
    && codeql version