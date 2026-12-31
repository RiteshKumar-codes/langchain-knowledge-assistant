
# LangChain Knowledge Assistant Architecture

## Current Learning Stage

Day 2 — LLM and model-provider fundamentals.

## Initial Model Integration

- Framework: LangChain
- Provider: Google Gemini API
- Integration: langchain-google-genai
- Credential: GOOGLE_API_KEY environment variable

## Initial Request Flow

User input -> LangChain chat model -> Gemini API -> Model response

## Planned RAG Request Flow

User question -> Retriever -> Relevant document passages
-> Prompt and context -> Chat model -> Answer with sources

## Security

- Never commit .env files.
- Keep API keys out of source code.
- Use environment variables for local configuration.
- Validate uploaded documents before processing.


## Day 4 — Prompt Templates

- Prompt builder: ChatPromptTemplate
- Message roles: system and human
- Dynamic variables: level, topic
- Prompt formatting: prompt.invoke(inputs)
- Model execution: prompt | model
- Response access: response.content

### Updated Request Flow

User input dictionary
-> ChatPromptTemplate
-> Formatted chat messages
-> Gemini chat model
-> Generated answer


## Day 5 — Output Parsers

### Plain-text flow
Input -> ChatPromptTemplate -> Gemini
-> StrOutputParser -> Python string

### Structured JSON flow
Input -> ChatPromptTemplate -> Gemini
-> JsonOutputParser -> Python dictionary or list

### Reliability
- Treat model output as untrusted input.
- Handle parsing failures.
- Check required keys and value types.
- Consider schema validation for stricter requirements.


## Day 6 — Pydantic Structured Output

### Schema
- ProjectIdea defines one project.
- ProjectIdeas contains a list of project ideas.
- Pydantic validates field types and constraints.

### Request flow
User question
-> Gemini chat model with structured output
-> Pydantic schema validation
-> Structured ProjectIdeas instance
-> Application logic

### Reliability
- Handle API and validation errors.
- Validate business rules as well as field types.
- Do not assume valid structure means factual accuracy.
- Keep API keys out of source control.