FROM mcr.microsoft.com/playwright:v1.65.1-noble

USER root
RUN mkdir -p /workspace/frontend /workspace/tests/e2e \
    && chown -R pwuser:pwuser /workspace
USER pwuser
WORKDIR /workspace/frontend

COPY --chown=pwuser:pwuser frontend/package.json frontend/package-lock.json ./
RUN npm ci --ignore-scripts

COPY --chown=pwuser:pwuser frontend/ ./
COPY --chown=pwuser:pwuser tests/e2e/ /workspace/tests/e2e/

CMD ["npm", "run", "test:e2e"]
