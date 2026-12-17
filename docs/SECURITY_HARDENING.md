# Security hardening notes

## First administrator

Set `DFX_ADMIN_PASSWORD` in `.env` before the first start. The example file leaves it blank intentionally; the panel does not create an administrator with a default password. Use a unique password with at least eight characters. Existing installations retain their current administrator and password; change it from the panel or run `make reset-password`.

## Reverse proxy

Docker Compose binds the panel to `127.0.0.1` by default. Keep that binding when using a host reverse proxy. Set `DFX_TRUST_PROXY=1` only when requests reach the panel through a trusted reverse proxy; otherwise leave it at `0`. Set `DFX_BASE_URL` to the public HTTPS URL used for subscription links.

## Node container

The Xray node runs as the unprivileged `xray` user. The container drops all Linux capabilities except `NET_BIND_SERVICE`, needed for Xray to listen on ports such as 443. During image build, the downloaded Xray release archive is checked against the SHA-256 digest published in the Xray GitHub release metadata.

## Continuous integration

Pull requests and pushes to `main` run the unit tests and Python/shell syntax checks on Python 3.9 and 3.13.
