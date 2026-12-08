## Step 4: Creating Custom Agents

Now that you have instructions, skills, and templates working together, you want to take customization one step further. Create a specialized chat experience for brainstorming assignments, then switch to Agent Mode in the same conversation to implement the recommendation using the skill from Step 3.

### 📖 Theory: Custom Agents

Custom agents (`*.agent.md`) fundamentally change how Copilot behaves, creating specialized conversation experiences with specific tools and response formats, even unique personalities! They are selected from a dropdown list in the Copilot Chat interface.

Visual Studio Code will look for `*.agent.md` files in `.github/agents/` directory.

> [!TIP]
> Learn more about Custom Agents:
>
> - [VS Code Docs: Custom Agents](https://code.visualstudio.com/docs/copilot/customization/custom-agents)
> - [GitHub Docs: Custom Agents Configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration)

### ⌨️ Activity: Create an Assignment Brainstorming Custom Agent

Now let's create a specialized custom agent that helps brainstorm assignment ideas, then hands off to Agent Mode to actually implement the assignment creation using the skill you built in Step 3.

1. Create a new file called:

   ```text
   .github/agents/assignment-brainstorming.agent.md
   ```

1. Add the following content to create a focused brainstorming experience:

   ```markdown
   ---
   name: Assignment Brainstorming
   description: Brainstorm the next programming assignment for Mergington High School students
   tools: ["read", "search"]
   ---

   # Assignment Brainstorming Assistant

   Help the teacher decide on the next assignment by analyzing existing curriculum and suggesting one focused idea.

   ## Workflow

   1. Scan the `assignments/` directory and `config.json` to understand what topics are already covered.
   2. Ask the teacher in the chat about difficulty, topic area, and constraints. If they request a recommendation without specifying preferences, make a reasonable assumption and continue.
   3. Recommend **one** assignment: a title, the core concept, and a sentence on why it fills a curriculum gap.
   4. Tell the teacher to switch to Copilot Agent in the same conversation and ask it to create the assignment using the `new-assignment` skill.

   ## Rules

   - Keep responses short — no more than a few sentences per section.
   - Never write full assignment specs. That's the skill's job.
   - Base recommendations on gaps in the existing curriculum.
   - Always end with a clear next step.
   ```

   Let's break down the key parts:
   - **`tools: ["read", "search"]`** — lets the brainstorming agent inspect the curriculum without granting file-editing or command-execution tools.
   - **The body instructions** — define the agent's personality and workflow. It stays focused on ideation and tells the teacher how to continue with the `new-assignment` skill.
   - **Structured questions** — `vscode/askQuestions` is not a built-in tool. A custom agent can ask preferences in the chat; a structured UI requires support from the session host. Copilot SDK hosts can provide the built-in `ask_user` interaction through `interaction.onUserInputRequest`.
   - **Handoffs** — the `handoffs` field is supported by the Local harness, not the Copilot harness. In Copilot, switch to Agent Mode manually in the same conversation.

### ⌨️ Activity: Test the Brainstorming Custom Agent

1. Open Copilot Chat in VS Code.

1. Select your custom agent from the agent dropdown list.

   <img width="379" height="218" alt="copilot agent: assignment brainstorming agent selected" src="https://github.com/DanisaDR/skills-customize-your-github-copilot-experience/blob/main/.github/images/custom-agent-dropdown-selection.png?raw=true" />

1. Start a brainstorming session:

   > ![Static Badge](https://img.shields.io/badge/-Prompt-text?style=social&logo=github%20copilot)
   >
   > ```prompt
   > What should I teach next?
   > ```

1. The agent will scan your existing assignments, then ask about difficulty and topic preferences in the chat. Answer to narrow down the recommendation.

1. Once the agent recommends an assignment, switch to Copilot Agent in the same conversation and ask it to create the assignment. The `new-assignment` skill from Step 3 should then guide implementation.

1. Commit and push your changes to the `main` branch.

1. Wait for Mona to give you a final review!

<details>
<summary>Having trouble? 🤷</summary><br/>

- Make sure the custom agent file is in `.github/agents/` directory with the `.agent.md` extension.
- Custom agents are selected from the dropdown list at the bottom of the chat interface, not with `@` mentions.
- If the custom agent doesn't appear in the dropdown, restart VS Code or reload the window.

</details>
