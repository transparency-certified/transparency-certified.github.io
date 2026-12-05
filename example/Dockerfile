# Environment matching the site's CI (.github/workflows/deploy.yml):
# CPython 3.13.18, Node 22.23.5, and the Python packages in
# requirements-lock.txt. Used to build the site and to run the notebook,
# which additionally needs tro-utils, GnuPG, jq and curl.
#
# Build from the repository root:
#   docker build -t trace-site:ci -f example/Dockerfile .
FROM python:3.13.18-slim

ARG NODE_VERSION=22.23.5
RUN apt-get update \
 && apt-get install -y --no-install-recommends curl ca-certificates xz-utils gnupg gpgv unzip jq \
 && rm -rf /var/lib/apt/lists/* \
 && curl -fsSL https://nodejs.org/dist/v${NODE_VERSION}/node-v${NODE_VERSION}-linux-x64.tar.xz \
    | tar -xJ -C /usr/local --strip-components=1

COPY requirements-lock.txt example/requirements.txt /tmp/
RUN mv /tmp/requirements.txt /tmp/requirements-example.txt \
 && pip install --no-cache-dir --root-user-action=ignore \
      -r /tmp/requirements-lock.txt -r /tmp/requirements-example.txt

WORKDIR /work
