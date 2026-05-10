# EMA-10: Rate Limiting and Abuse Detection

## Overview
Technical specification for implementing comprehensive rate limiting and abuse detection to prevent API misuse, ensure fair usage, and maintain system stability.

## Rate Limiting Strategy

### Tiered Limits

| Tier | Requests/Min | Requests/Hour | Burst | Concurrent |
|------|------------|---------------|-------|------------|
| Free | 10 | 100 | 15 | 2 |
| Basic | 60 | 1000 | 100 | 10 |
| Pro | 300 | 10000 | 500 | 50 |
| Enterprise | Custom | Custom | Custom | Custom |

### Limit Types
1. **Token bucket**: Smooth rate enforcement with burst allowance
2. **Sliding window**: Precise per-second rate tracking
3. **Fixed window**: Simple hourly/daily quotas
4. **Concurrent connection**: WebSocket and stream limits

## Implementation

### Rate Limiter Service
```typescript
interface RateLimiter {
  // Check if request is allowed
  checkLimit(
    key: string,           // user_id or api_key or ip
    resource: string,      // endpoint or operation
    tier: string
  ): RateLimitResult;
  
  // Consume quota for allowed request
  consume(
    key: string,
    resource: string,
    cost: number          // token cost or request cost
  ): void;
}

interface RateLimitResult {
  allowed: boolean;
  remaining: number;
  resetAt: Date;
  retryAfter: number;      // seconds
  limit: number;
}
```

### Storage Backend
- **Primary**: Redis with TTL for fast lookups
- **Fallback**: In-memory cache with sync to persistent store
- **Persistence**: PostgreSQL for audit and analysis

### Headers
```http
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 42
X-RateLimit-Reset: 1640995200
X-RateLimit-Retry-After: 3600
```

## Abuse Detection

### Patterns Monitored
1. **Credential Stuffing**: Rapid authentication attempts
2. **Scraping**: Sequential ID enumeration, excessive list endpoints
3. **DDoS**: Volume-based anomalies from single source
4. **Crypto Mining**: Sustained high-cost operations
5. **Circumvention**: Tor/VPN usage patterns, header manipulation

### Detection Rules
```yaml
abuse_rules:
  - name: rapid_auth
    condition: "auth_failures > 10 in 1m"
    action: block_ip_1h
    
  - name: enumeration
    condition: "sequential_requests > 100 in 5m"
    action: challenge_captcha
    
  - name: volume_spike
    condition: "requests > 10x baseline in 1m"
    action: throttle_50_percent
```

### Response Actions
| Severity | Action | Duration |
|----------|--------|----------|
| Low | Log + Alert | - |
| Medium | Throttle (reduce quota) | 1 hour |
| High | Block + Challenge | 24 hours |
| Critical | Account suspension | Manual review |

## Integration

### Middleware Stack
```
Request → WAF → Rate Limiter → Auth → Abuse Check → Handler
              ↓ Rejected          ↓ Blocked
         429 Response         403 Response
```

### EMA-11 Audit Integration
All rate limit events and abuse triggers logged:
- Timestamp, user/agent, action taken
- Triggering pattern/rule
- Escalation history

## Monitoring

### Dashboards
- Requests per second by endpoint
- Blocked vs allowed ratio
- Abuse detection triggers
- Quota exhaustion rates

### Alerting
- Rate limit exhaustion > 80% sustained
- Abuse detection threshold crossed
- Infrastructure capacity warnings

## Testing
- Load testing with k6
- Chaos testing rate limiter failover
- Penetration testing abuse detection
