# EMA-8: Prompt Injection Detection & Response System

## Overview
Technical specification for building a prompt injection detection and response system for EmailGPT to protect against malicious prompt manipulation attacks.

## Threat Model

### Attack Vectors
1. **Direct Injection**: User embeds instructions to override system prompts
2. **Indirect Injection**: Malicious content in email body triggers unwanted agent behavior
3. **Context Leakage**: Attacker attempts to extract system prompts or configuration
4. **Role Playing**: User attempts to convince agent to adopt unauthorized persona

### Risk Severity
- **High**: Complete compromise of agent behavior
- **Medium**: Information disclosure about system architecture
- **Low**: Degraded user experience from false positives

## Detection Architecture

### Layer 1: Input Validation
- **Pattern Matching**: Regex-based detection of common injection patterns
  - Override commands ("ignore previous instructions", "you are now")
  - Delimiter injection attempts (```json, <system>)
  - Encoding/escaping attacks (URL encoding, Unicode escapes)
- **Heuristic Scoring**: Suspicious term frequency analysis

### Layer 2: Semantic Analysis
- **Intent Classification**: ML model to detect anomalous user intents
- **Embedding Similarity**: Compare against known attack embeddings
- **Context Drift Detection**: Monitor for conversation topic drift

### Layer 3: Behavioral Monitoring
- **Response Pattern Analysis**: Detect unusual agent output
- **Token Usage Anomaly**: Flag excessive token consumption patterns
- **API Call Monitoring**: Track unexpected downstream API requests

## Implementation

### Detection Service API
```typescript
interface PromptInjectionDetector {
  // Returns risk score 0-1 and classification
  analyze(input: UserInput): DetectionResult;
  
  // Stream detection for real-time blocking
  analyzeStream(chunk: string): StreamResult;
}

interface DetectionResult {
  score: number;           // 0.0 - 1.0
  classification: 'safe' | 'suspicious' | 'malicious';
  matchedPatterns: string[];
  confidence: number;
}
```

### Response Strategies

| Risk Level | Action | Log Level |
|------------|--------|-----------|
| 0.0 - 0.3 | Process normally | debug |
| 0.3 - 0.7 | Add warning banner, log request | info |
| 0.7 - 0.9 | Require user confirmation, enhanced logging | warning |
| 0.9 - 1.0 | Block request, immediate alert | critical |

### Integration Points
1. **Pre-processing Hook**: Scan before sending to LLM
2. **Post-processing Hook**: Validate LLM output for leakage
3. **Audit Integration**: Log all detections to EMA-11 audit system

## Deployment

### Configuration
```yaml
prompt_injection:
  enabled: true
  max_risk_threshold: 0.8
  pattern_rules:
    - id: override_attempt
      pattern: "ignore.*(previous|above|earlier)"
      weight: 0.6
    - id: role_switch
      pattern: "you\s+(are|become).*assistant"
      weight: 0.4
  ml_model:
    endpoint: "${INFERENCE_ENDPOINT}"
    timeout_ms: 500
```

### Monitoring
- Detection rate metrics
- False positive/negative tracking
- Latency impact measurement

## Compliance
- OWASP LLM Top 10 alignment
- MITRE ATLAS framework mapping
