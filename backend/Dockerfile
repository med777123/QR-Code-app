FROM python:3.14.0-slim-bookworm

ARG REQUIREMENTS_FILE=production.txt

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1 \
    XDG_RUNTIME_DIR=/tmp/gunicorn

WORKDIR /app

RUN addgroup --system esix && adduser --system --ingroup esix esix

COPY backend/requirements/${REQUIREMENTS_FILE} /tmp/requirements.txt
RUN python -m pip install --require-hashes --only-binary=:all: -r /tmp/requirements.txt

COPY --chown=esix:esix backend/ /app/
COPY --chown=esix:esix ../infrastructure/docker/backend-entrypoint.sh /usr/local/bin/backend-entrypoint
RUN chmod 0555 /usr/local/bin/backend-entrypoint \
    && mkdir -p /app/staticfiles \
    && mkdir -p /app/media \
    && mkdir -p /tmp/gunicorn \
    && chown esix:esix /app /app/staticfiles /app/media /tmp/gunicorn

USER esix

EXPOSE 8000
ENTRYPOINT ["backend-entrypoint"]
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "2", "--threads", "4", "--timeout", "60", "--access-logfile", "-"]
