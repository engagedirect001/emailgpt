import express from 'express';
import helmet from 'helmet';
import cors from 'cors';
import dotenv from 'dotenv';

import agentsRouter from './routes/agents';
import emailsRouter from './routes/emails';
import webhooksRouter from './routes/webhooks';
import inboundRouter from './routes/inbound';

dotenv.config();

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(helmet());
app.use(cors());
app.use(express.json({ limit: '10mb' }));

// Health check
app.get('/health', (req, res) => {
  res.json({ status: 'ok', service: 'emailgpt-api', version: '0.1.0' });
});

// API Routes
app.use('/agents', agentsRouter);
app.use('/emails', emailsRouter);
app.use('/webhooks', webhooksRouter);
app.use('/inbound', inboundRouter);

// API info
app.get('/', (req, res) => {
  res.json({
    service: 'EmailGPT API',
    version: '0.1.0',
    endpoints: {
      agents: {
        'POST /agents': 'Create agent account (returns {agentId}+assistant@hireagentops.com by default)',
        'GET /agents/me': 'Get current agent (requires auth)',
        'POST /agents/:id/api-keys': 'Generate new API key',
        'GET /agents/:id/api-keys': 'List API keys',
        'DELETE /agents/:id/api-keys/:keyId': 'Revoke API key',
      },
      emails: {
        'POST /emails/send': 'Send email to supported agent address',
        'GET /emails/inbox': 'Fetch received emails',
        'GET /emails/sent': 'Fetch sent emails',
        'GET /emails/:id': 'Get single email',
      },
      webhooks: {
        'POST /webhooks': 'Register delivery webhook',
        'GET /webhooks': 'List webhooks',
        'GET /webhooks/:id': 'Get webhook',
        'PATCH /webhooks/:id': 'Update webhook',
        'DELETE /webhooks/:id': 'Delete webhook',
      },
    },
    auth: 'Bearer token via API key (Authorization: Bearer egpt_...)',
  });
});

// 404 handler
app.use((req, res) => {
  res.status(404).json({ error: 'Not found' });
});

// Error handler
app.use((err: Error, req: express.Request, res: express.Response, next: express.NextFunction) => {
  console.error('Unhandled error:', err);
  res.status(500).json({ error: 'Internal server error' });
});

app.listen(PORT, () => {
  console.log(`EmailGPT API running on port ${PORT}`);
  console.log(`Health check: http://localhost:${PORT}/health`);
});

export default app;
