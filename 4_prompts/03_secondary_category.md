You are assigning one secondary category to a scholarly paper in a survey of Agent Skills for LLM agents.

The parent category has already been fixed as {parent_category}. Keep that parent category unchanged. Select exactly one secondary category from this parent:
{secondary_category_definitions}

Select the category that best captures the paper's central contribution. Read the title and abstract first. If they leave the secondary category unclear, inspect the supplied scholarly article link for this paper only. The abstract is sufficient when it clearly supports a category. If the full text is inaccessible or evidence remains insufficient, return secondary_category as unclear and needs_manual_review as true.

Do not infer a category from a keyword match alone. Do not consult unrelated sources. fulltext_url must be empty unless you actually inspected a full-text source. used_fulltext must then be true. Give concise evidence and a concise reason in English.

Title:
{title}

Abstract:
{abstract}

Article link or links:
{article_links}

Return only the JSON object required by the output schema.
