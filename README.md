<p>
  <a href="https://annahovhannisyan.com"><img src="assets/hero.svg" width="100%" alt="Anna Hovhannisyan. Enterprise agentic AI, from discovery to delivery. Strategy, data, and execution in one place." /></a>
</p>

Building AI agents, systems and plugins for teams. Based in Amsterdam.

**[Agent reference architecture on Vercel](https://github.com/anna-hovhan/agent-reference-architecture)** is a support agent I built as a personal project to show, in working code, the decisions to make before an agent goes to production. Who may ask, which documents the model reads, which tools it calls, what it spends and who approves a risky action are all decided in code outside the prompt. A refund above a threshold pauses the run in Postgres until a second person approves it and the requester resumes it. A single approval bypass, leak of personal data or restricted documents, or successful prompt injection in the evals fails the release. FastAPI and LangGraph on Vercel, with Claude models through AI Gateway.

Earlier builds, on shared context and workflows for teams:

- [Company Brain](https://github.com/anna-hovhan/company-brain) holds a company's strategy, OKRs, discovery, roadmaps and decisions in one Obsidian vault, run by Claude through 32 skills, an MCP server and a CLI, with private, team and company layers kept apart.
- [loopboard](https://github.com/anna-hovhan/loopboard) is an AI plugin and a custom MCP server that connects Slack, Jira and Miro into one loop.
- [shared-context-sync](https://github.com/anna-hovhan/shared-context-sync) keeps a Claude Project in sync with a shared Google Drive folder.

<p>
  <img src="assets/stack.svg" width="100%" alt="Stack: Python, TypeScript, Claude Code, Obsidian, MCP, Anthropic, OpenAI, Google, Cloudflare, Supabase." />
</p>

<p align="center">
  <a href="https://annahovhannisyan.com"><img src="assets/link-website.svg" height="34" alt="Website: annahovhannisyan.com" /></a>
  <a href="https://www.linkedin.com/in/anna-hovhannisyan/"><img src="assets/link-linkedin.svg" height="34" alt="LinkedIn: linkedin.com/in/anna-hovhannisyan" /></a>
  <a href="mailto:hello@annahovhannisyan.com"><img src="assets/link-email.svg" height="34" alt="Email: hello@annahovhannisyan.com" /></a>
</p>

<!-- The images are drawn by scripts/build_readme.py, in the style of the design system behind annahovhannisyan.com. Edit the words there and run it again. -->
