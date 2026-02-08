# Docker Scout Demo – CVE-2021-3711

## Overview

This repository is designed for research and demonstration of the CVE-2021-3711 vulnerability (OpenSSL-related) within container images. It provides practical examples of vulnerability detection and analysis using Docker Scout and modern security scanning tools.

## Project Description

The sample application is containerized in a Docker image that intentionally contains:

- An outdated base image (Alpine with legacy dependencies)
- Vulnerable libraries (older versions of OpenSSL)

## Primary Objectives

This project demonstrates how to:

- **Detect and identify** CVE-2021-3711 vulnerabilities using Docker Scout and Trivy
- **Understand the impact** of CVEs on container images and runtime security
- **Remediate vulnerabilities** through base image updates and dependency management

## Use Cases

This repository is ideal for:

- Security professionals learning vulnerability scanning techniques
- DevOps engineers improving container security practices
- Development teams implementing vulnerability management workflows
- Educational institutions teaching container security best practices

## Getting Started

Refer to the individual configuration files for deployment instructions:

- `Dockerfile` – Standard containerization setup
- `dockerfile.openssl_demo` – Specialized OpenSSL vulnerability demonstration
- `app.js` – Sample Node.js application
- `package.json` – Application dependencies
- `demoSM2.py` – Additional demonstration script

## References & Attribution

This project is a modified adaptation of the original Docker Scout demonstration, intended for educational and research purposes.

**Original Repository:** https://github.com/docker/scout-demo-service

**Author:** Docker, Inc.