# Integrating OpenAI ChatKit

This file describes how to integrate the OpenAI ChatKit front-end widget to replace the simple JS UI.

ChatKit typically requires a backend token provider for secure usage. The minimal flow is:
1. Backend (FastAPI) has an endpoint that issues a short-lived ChatKit token from the OpenAI service.
2. The web UI requests a token from that endpoint and uses it to instantiate the ChatKit widget.

Example pseudocode (node/React):

// server endpoint (Node/Express)
```
app.get('/session', async (req, res) => {
  const response = await openai.chatkit.create_session(...)
  res.send(response.data)
})
```

// client
```
const token = await fetch('/session').then(r => r.json())
const client = new ChatKitClient({ token })
<ChatKitWidget client={client} />
```

The library names, endpoints, and signatures for ChatKit may change; consult OpenAI's ChatKit docs for the most recent integration steps.

Note: Because ChatKit is a client SDK, it is a great fit for embedding the chat UI directly in the HTML of the hosted book. The server (FastAPI) remains responsible for text ingestion, retrieval, and other security-sensitive operations.
