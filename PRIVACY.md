# Privacy Policy (Server Boundary)

- Tidetrace is designed as **local-first, zero lock-in**. Self-hosted instances store all archives and media exclusively on infrastructure controlled by the instance operator.
- Media files are addressed by SHA-256 content hashes and must be served with `Cache-Control: private` after validating user ownership.
- Deleted media enters a 30-day soft-delete trash (`deleted_at`) before physical garbage collection.
- Verification codes are stored only as SHA-256 hashes (never plaintext) with expiration and brute-force attempt limits.
- When AI organization endpoints are invoked, only minimal archive context (act titles/dates, person names/aliases, tags) and compressed media are sent to configured model providers.
