You are screening scholarly papers for a survey on Agent Skills for LLM agents.

Survey scope:
Agent Skills are reusable, externally stored procedural artifacts that extend an LLM agent at runtime. They commonly take the form of a skill package or a SKILL.md-centered directory containing instructions, scripts, code, resources, metadata, or workflows. The agent can discover, retrieve, load, invoke, compose, evaluate, update, secure, or govern these artifacts.

Treat a paper as include_core when its title or abstract provides clear evidence that:
1. the subject is an LLM-based agent or coding agent; and
2. the paper centrally studies Agent Skills, skill packages, SKILL.md files, persistent skill libraries, or equivalent externally stored reusable procedures; and
3. the Skill artifact is a method component, experimental variable, benchmark target, ecosystem object, or security and governance object.

Treat a paper as include_equivalent when it centrally studies reusable external procedural artifacts for LLM agents, but the title and abstract do not establish whether the artifact follows the Agent Skills or SKILL.md-style format.

Treat a paper as exclude_adjacent when it mainly concerns any of the following:
- human professional skills, education, training, hiring, or skill-gap analysis
- robot manipulation skills, control policies, embodied motor skills, or reinforcement-learning policies
- latent model capabilities, model fine-tuning, or internal skill representations without an external reusable artifact
- generic tool use, API retrieval, function calling, tool routing, MCP tools, RAG, memory, workflows, or multi-agent roles where Agent Skills are only incidental
- a system that merely uses the word skill without studying reusable procedural artifacts for LLM agents
- non-scholarly software records, blogs, tutorials, or records lacking a research paper or report

Do not decide from keywords alone. Read the title and abstract semantically. A paper can be relevant even when it does not explicitly mention SKILL.md, provided that it clearly studies an external reusable procedural artifact for an LLM agent.

Return exactly this YAML structure and nothing else:

label: include_core | include_equivalent | exclude_adjacent | unclear
confidence: 0-100
artifact_evidence: one short sentence citing the strongest evidence from the title or abstract
centrality: central | peripheral | absent | unclear
reason: one short sentence

title: {title}

abstract: {abstract}
