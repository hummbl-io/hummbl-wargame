# Anvil Gitea Auth Verification

Date: 2026-06-02

## Summary

Use Gitea REST with `GITEA_TOKEN` for authenticated Anvil Gitea checks. Do not use `gh auth status` as the authority for `anvil.tail0ff7b3.ts.net`.

## Reason

GitHub CLI probes GitHub GraphQL during login/status flows. Anvil Gitea does not serve GitHub GraphQL at `/api/graphql`, so `gh auth login --hostname anvil.tail0ff7b3.ts.net --with-token` can fail with `HTTP 405 Method Not Allowed` even when the token works for Gitea REST.

## Verification Pattern

PowerShell:

```powershell
$token = [Environment]::GetEnvironmentVariable('GITEA_TOKEN', 'User')
$headers = @{ 'Authorization' = 'token ' + $token }
Invoke-RestMethod -Uri 'https://anvil.tail0ff7b3.ts.net/api/v1/user' -Headers $headers -Method Get
Invoke-RestMethod -Uri 'https://anvil.tail0ff7b3.ts.net/api/v1/repos/HUMMBL/hummbl-wargame' -Headers $headers -Method Get
```

Expected checks:

- `/api/v1/user` returns the authenticated Gitea user.
- `/api/v1/repos/HUMMBL/hummbl-wargame` returns repo metadata including `full_name`, `private`, and `default_branch`.

## Fallback

When REST auth is unavailable but local Anvil Gitea data is accessible, use the SQLite fallback:

```powershell
sqlite3 C:\gitea\data\gitea.db "select owner_name, lower_name, name, is_private, is_fork from repository where lower_name='hummbl-wargame';"
```

This is read-only verification. Do not treat local DB reads as permission to mutate repository state.
