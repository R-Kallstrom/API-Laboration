# Time-critical API.
### Flow:
  1) Fetch a token from the API.
  2) Verify it within the deadline to obtain a token-specific secret.
  3) Exchange token + secret for a flag before it expires.
