# AI-DLC Readiness Assessment

A portable Codex skill for a conversational, approximately one-hour assessment of AI-DLC foundations, AWS AI-DLC, or SpecsMD AI-DLC.

## Install with the Skills CLI

1. Unzip this package.
2. In a terminal, change into the extracted folder and run:

   ```sh
   npx skills add ./aidlc-readiness-assessment
   ```

3. The Skills CLI will prompt you to choose the harness/agent (for example Claude Code or Codex), installation scope, and link/copy method. Choose the harnesses you use.

For a non-interactive Claude Code global install:

```sh
npx skills add ./aidlc-readiness-assessment --global --agent claude-code
```

For Codex, substitute `--agent codex`. To target multiple agents, pass `--agent` more than once. Run `npx skills --help` for current options.

## Use

Invoke the skill with one of these requests:

- `/aidlc-ready` — foundations
- `/aidlc-ready aws` — foundations + AWS AI-DLC
- `/aidlc-ready specsmd` — foundations + SpecsMD AI-DLC

The command forms are assessment requests to the installed skill; literal slash-command registration depends on each harness. When the participant says `complete`, the skill generates the HTML report from the interview evidence.

