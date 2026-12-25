# Grok GitHub Bot

A beginner-friendly GitHub Actions bot that replies to Issue and Pull Request conversation comments containing `@grok`, using the xAI Grok API.

## What it does
1. Someone comments on an Issue or Pull Request conversation.
2. They mention `@grok`.
3. GitHub Actions runs the bot.
4. Grok generates an answer.
5. The bot posts the answer in the same discussion.

**Safety:** This starter only reads the event context and posts a reply. It does not execute code, modify files, merge PRs, or run shell commands.

## Setup

### 1. Create the repository
Create a GitHub repository named `grok-github-bot`, then upload all files from this ZIP while preserving their folder structure.

### 2. Get an xAI API key
Create a key at https://console.x.ai/. Keep it private. API usage may incur charges; check https://docs.x.ai/ for current pricing and model availability.

### 3. Add the API key as a GitHub Secret
Repository → **Settings** → **Secrets and variables** → **Actions** → **New repository secret**.
- Name: `XAI_API_KEY`
- Value: your xAI API key

Do not put the key in source code. GitHub Actions provides `GITHUB_TOKEN` automatically.

### 4. Set workflow permissions
Repository → **Settings** → **Actions** → **General** → **Workflow permissions**. Enable **Read and write permissions** if required by your repository settings, then save. The workflow requests only `issues: write` and `pull-requests: write`.

### 5. Test it
Create an Issue and comment:
`@grok Explain what this repository does in simple terms.`

Check the **Actions** tab for the workflow run and the Issue for the reply.

## Android/mobile setup
1. Download and extract this ZIP.
2. Open GitHub in Chrome and sign in.
3. Create your repository.
4. Use **Add file → Upload files** to upload the extracted files and folders.
5. Add the `XAI_API_KEY` secret.
6. Create an Issue and mention `@grok`.

If an option is hidden, use Chrome **⋮ → Desktop site**.

## Change the model
The workflow defaults to `grok-4.7`. If your xAI account cannot access it, edit `XAI_MODEL` in `.github/workflows/grok-bot.yml` to a model enabled for your account. See https://docs.x.ai/.

## Troubleshooting
- No workflow run: use a newly created comment containing `@grok`.
- Missing key: secret name must be exactly `XAI_API_KEY`.
- xAI 401/403: verify the key and API account access/billing.
- Model unavailable: choose an enabled model.
- GitHub permission error: review Actions workflow permissions.
- Inline PR review comments are not supported by this starter; it handles Issue/PR conversation comments.

## Structure
```text
.github/workflows/grok-bot.yml
src/bot.py
tests/test_bot.py
requirements.txt
.gitignore
LICENSE
README.md
```

MIT License. See LICENSE.
