# MusicDB - Ubuntu Apache Deployment

## Platform

Tested on Ubuntu 24.04 LTS with Python 3.12.

## Architecture

Browser --> Apache (8080) --> Gunicorn (127.0.0.1:8001)
                                     |
                                  SQLite

## Installation locations

- Application: /opt/musicdb
- Virtual environment: /opt/musicdb/venv
- Database: /opt/musicdb/data/musicdb.db
- Environment: /etc/musicdb/musicdb.env
- Service: musicdb.service

## Deployment procedure

1. Install python3.12-venv and Apache proxy modules.
2. Create a dedicated musicdb service account.
3. Install the application in /opt/musicdb.
4. Create a Python virtual environment.
5. Install dependencies from requirements.txt.
6. Restore an existing initialized MusicDB SQLite database.
7. Give the service account write access to the data directory,
   but not the application source code.
8. Create the environment file using the supplied template.
9. Generate a unique secret key using:
   python3 -c 'import secrets; print(secrets.token_hex(32))'
10. Install and enable the supplied systemd service.
11. Customize and enable the supplied Apache virtual host.
12. Restrict firewall access to authorized networks.
13. Verify application functionality and access restrictions.

## Security

MusicDB is intended for trusted private networks.
It does not currently implement user authentication.

Do not expose MusicDB directly to the public Internet.
Keep Gunicorn bound to the loopback interface.

Replace all example IP addresses and subnets in the Apache
configuration with your authorized network settings.

Use internal HTTPS if encryption is required.

Never commit production databases, environment files,
secret keys, logs, or virtual environments.

## Concurrency

Use one Gunicorn worker and one thread because the current
application maintains shared data in process memory.

## Service management

    sudo systemctl status musicdb
    sudo systemctl restart musicdb
    sudo journalctl -u musicdb -f

## Health checks

Gunicorn:

    curl http://127.0.0.1:8001/

Apache:

    sudo apache2ctl configtest
    sudo systemctl status apache2

## Database

The current application startup requires an initialized
MusicDB database. Restore a compatible existing database
before starting the service.

Use SQLite-aware backups and verify database integrity
before restoring a backup.

## Legacy dependencies

requirements-legacy.txt documents the original Python
dependency versions for historical reference only.

Use requirements.txt for current installations.
