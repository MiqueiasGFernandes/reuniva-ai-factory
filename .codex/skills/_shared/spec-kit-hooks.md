# Spec Kit extension-hook protocol

Load this reference relative to the invoking `SKILL.md` when `.specify/extensions.yml` exists in the active project root. For API feature workflows, read the configuration and run the hook commands in the active API checkout or worktree. Use the event key specified by the invoking skill.

1. Read `.specify/extensions.yml` and select the entries under that event key. If the file is absent or no hooks are registered, skip silently. If the YAML cannot be parsed or is invalid, report the parser error and that no hooks were checked, including any registered mandatory (`optional: false`) hooks. Then continue at the next step designated by the skill.
2. Filter out hooks with `enabled: false`. Hooks without an `enabled` field are enabled by default. Do not interpret or evaluate `condition` expressions. A missing, null or empty condition is executable. For a non-empty condition, skip the hook and leave evaluation to the HookExecutor implementation.
3. When constructing command invocations, replace dots with hyphens in hook command names. Example: `speckit.git.commit` → `$speckit-git-commit`.
4. For each executable hook, use the format below according to `optional`. Use `Optional Pre-Hook` and `Automatic Pre-Hook` in pre-execution checks, and `Optional Hook` and `Automatic Hook` in post-execution checks.

For an optional hook (`optional: true`), present its details and command for the user to choose whether to run:

```text
## Extension Hooks

**Optional Hook**: {extension}
Command: `/{command}`
Description: {description}

Prompt: {prompt}
To execute: `/{command}`
```

For a mandatory hook (`optional: false`), emit `EXECUTE_COMMAND:`:

```text
## Extension Hooks

**Automatic Hook**: {extension}
Executing: `/{command}`
EXECUTE_COMMAND: {command}
```

For pre-execution checks, also state: `Wait for the result of the hook command before proceeding to the {next section}.` Use the next section specified by the skill.

After emitting each mandatory hook block, **actually invoke the hook and wait for its result** before continuing. Use the invocation supported by the current agent/session (for example, `/skill:speckit-...` or `$speckit-...`). Printing the block alone does not execute the hook. Respect the invoking skill's order of execution and completion requirements.
