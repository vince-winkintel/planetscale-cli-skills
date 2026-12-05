# DPoP login and request signing

These behaviors require **PlanetScale CLI v0.360.0 or later**. This is a feature minimum, not a new minimum for existing auth, service-token, API or connection commands. This reference describes immutable source, not a new binary/help capture or a live authentication test.

## Login and credential lifecycle

Each login attempt generates a fresh ML-DSA-44 keypair. The device-code token polling requests carry a fresh DPoP proof for each HTTP request/redirect hop, without an access-token hash. Device verification and token revocation do not use that token-request signing wrapper. A successful token response must contain a nonempty access token. Case-insensitive token type `DPoP` selects paired storage; other token types use the existing bearer storage path and discard the new key. This requests bound tokens; it does not prove every server response is bound.

The paired credential is one JSON item containing type `dpop`, the access token and a PKCS #8 `PRIVATE KEY` PEM for ML-DSA-44. It replaces the existing credential in the system keyring, or the legacy access-token file when no system backend exists. File writes use a temporary file, explicit mode `0600`, close and rename; this also replaces an existing permissive file. The containing directory is created with `0771`, subject to umask; do not describe it as an owner-only directory. The token and key migrate together into the keyring; migration retains the legacy file. Bearer replacement removes the paired key from the replaced item; local logout deletion removes both together under the existing cleanup/error rules. Neither replacement nor local deletion alone proves remote revocation.

Raw stored strings remain bearer credentials. JSON-looking stored credentials must have the recognized type, a nonempty token and a parseable ML-DSA-44 key. Decode failure returns an error without setting the token/key pair. Do not read, print, export, edit or repair credential values or keys. A suggested `pscale auth login` in an error is printed advice, not an executed login. Obtain explicit authorization for credential replacement; let the user handle browser and keyring actions. Save failure leaves login unconfirmed; default-organization setup can fail after credentials were saved. Login can actually write the credential and, when needed, the first returned organization to default configuration; printed next steps do not execute themselves.

## Authentication selection and signing

- Ordinary API clients reject partial service-token pairs and prefer a complete pair over an access token. Without service tokens they load the stored credential unless a direct access token already exists, then select DPoP only when its key is present; otherwise they use bearer auth.
- Raw `pscale api` loads credentials, then selects a present DPoP key, else a nonempty access token, else a complete service-token pair. Its final no-credential client is not permission to make unauthorized calls. Avoid mixed credential methods; ordinary clients and raw API have different precedence.
- Live branch-connections callers pass the loaded access token, key and service-token fields to the HTTP client. A nonempty access token plus key selects DPoP; a plain access token uses bearer auth, otherwise the complete service-token pair is used. This is connection *inspection/control over HTTP*, not the SQL connection protocol.

Nonempty direct `--api-token` or either service-token field skips ordinary stored-token lookup, so a key is not loaded in that path. Root initialization can supply omitted flags from nonempty `PLANETSCALE_API_TOKEN`, `PLANETSCALE_SERVICE_TOKEN_ID`, `PLANETSCALE_SERVICE_TOKEN` or user configuration; project configuration admits only org/database/branch. Inspect the chosen method without exposing values. Do not strip the key, override headers, switch auth modes or remove restrictions to work around a signing/authentication failure.

For the DPoP API path the transport sets the DPoP authorization scheme and a fresh `DPoP` proof header. Proofs contain `typ=dpop+jwt`, algorithm ML-DSA-44, public JWK type AKP, random `jti`, request method `htm`, issue time `iat`, target URI `htu`, and (for nonempty access tokens) a base64url SHA-256 token hash `ath`. Canonical `htu` removes userinfo, query and fragment, clears forced empty query, and supplies `/` for an empty path; it does not change the request URL or claim to normalize scheme/host case or ports. Permitted redirects get new proofs. API redirect guards compare hostname, not the full scheme/port origin. Raw API follows rejected-host locations separately without original authentication/headers; this is not a general destination-trust guarantee. Retain trusted HTTPS destinations and existing authorization gates.

## Transport and troubleshooting boundaries

Login and ordinary API construction use `cleanhttp.DefaultClient()` and wrap its existing transport. Raw DPoP API uses a nil underlying transport and the live-connections caller supplies no custom HTTP client, so their signing wrapper falls back to `http.DefaultTransport`. Signing itself neither selects a proxy nor configures TLS. HTTP proxy environment behavior belongs to the underlying transport; do not claim signing bypasses environment proxies or provides SQL TLS. This release introduces no CLI TLS floor or proxy flag.

`pscale connect` separately creates temporary database credentials through the API, passes their username/password and upstream address to `proxyutil`/`psdbproxy`, and attempts cleanup on exit. It is not a read-only auth test. SQL drivers and that proxy data path retain their own TLS behavior; the inspected CLI source delegates proxy transport to the dependency and does not establish a new TLS minimum. Do not weaken certificate checks or run connect/login/logout as automatic diagnostics. Use only an authorized read-only auth check, report sanitized error categories and stop for user-controlled credential recovery when needed; do not collect debug dumps of credentials, headers or key material.

## Immutable sources

- [Key generation, PEM and proof canonicalization](https://github.com/planetscale/cli/blob/0898949b01d37dc48afa0a3aaeb3d195cd381378/internal/dpop/dpop.go)
- [Device token request signing](https://github.com/planetscale/cli/blob/0898949b01d37dc48afa0a3aaeb3d195cd381378/internal/auth/authenticator.go)
- [Login persistence and default-org writes](https://github.com/planetscale/cli/blob/0898949b01d37dc48afa0a3aaeb3d195cd381378/internal/cmd/auth/login.go)
- [Credential selection, storage and permissions](https://github.com/planetscale/cli/blob/0898949b01d37dc48afa0a3aaeb3d195cd381378/internal/config/config.go)
- [API transports and redirect policy](https://github.com/planetscale/cli/blob/0898949b01d37dc48afa0a3aaeb3d195cd381378/internal/planetscale/client.go)
- [Raw API selection](https://github.com/planetscale/cli/blob/0898949b01d37dc48afa0a3aaeb3d195cd381378/internal/cmd/api/api.go)
- [Live-connections caller](https://github.com/planetscale/cli/blob/0898949b01d37dc48afa0a3aaeb3d195cd381378/internal/cmd/branch/connections/client.go)
- [Live-connections HTTP client](https://github.com/planetscale/cli/blob/0898949b01d37dc48afa0a3aaeb3d195cd381378/internal/connections/client.go)
- [Environment and user-config fallback](https://github.com/planetscale/cli/blob/0898949b01d37dc48afa0a3aaeb3d195cd381378/internal/cmd/root.go)
- [Connect credential lifecycle](https://github.com/planetscale/cli/blob/0898949b01d37dc48afa0a3aaeb3d195cd381378/internal/cmd/connect/connect.go)
- [Proxy data-path delegation](https://github.com/planetscale/cli/blob/0898949b01d37dc48afa0a3aaeb3d195cd381378/internal/proxyutil/psdb.go)
