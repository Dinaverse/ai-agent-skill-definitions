# AI Agent Skill Definitions

> Skill definitions and integration tools for local AI agents (Gemini CLI, Ollama-backed) used in the lab.

This repository defines custom skills and integration bridges used by local AI agents (Gemini CLI, Ollama-backed agents) to interact with the lab's infrastructure. Skills encode domain-specific expertise and operational procedures that enable agents to reason, decide, and act autonomously across the lab ecosystem.

---

## 🎯 Overview

| Component | Purpose | Target |
|-----------|---------|--------|
| **Skills** | Domain expertise encoded as decision logic | Security, maintenance, infrastructure |
| **Integration Tools** | Bridges to local services | Ollama LLM, lab nodes, monitoring |
| **Agent Framework** | Orchestrates skill execution | Multi-agent coordination |

---

## 🧠 Custom Skill Definitions

### 🔐 `security-ops.skill`
**Purpose:** Expert guidance for security monitoring, log analysis, and incident response

**Capabilities:**
- Real-time log pattern detection (Suricata IDS, system logs, app logs)
- Threat scoring and anomaly flagging
- Incident classification (severity, type, affected systems)
- Automated response recommendations
- Evidence collection and chain-of-custody
- Alert correlation and deduplication

**Example Usage:**
```
Agent Query: "Analyze these IDS alerts and recommend response"
Skill Output: 
  - Threat Level: CRITICAL
  - Classification: SQL Injection Attempt
  - Affected Systems: [web-server-1, web-server-2]
  - Recommended Actions:
    1. Block source IP at perimeter
    2. Isolate affected systems
    3. Collect forensic logs
    4. Notify infrastructure team
```

**Integration Points:**
- Suricata IDS alerts
- System log aggregation
- Prometheus monitoring
- Automated remediation workflows (n8n)

---

### 🔧 `predict-maint.skill`
**Purpose:** Predictive maintenance logic for infrastructure health monitoring and failure anticipation

**Capabilities:**
- GPU cluster health analysis (temperature, power, utilization, memory)
- Node CPU/memory trend analysis
- Disk usage prediction (space exhaustion forecasting)
- Network latency anomaly detection
- Service dependency health checks
- Failure risk scoring (0-100)
- Maintenance scheduling recommendations

**Example Usage:**
```
Agent Query: "Check lab infrastructure health"
Skill Output:
  - Arch GPU Cluster: 95% Utilization (HIGH RISK)
    * Recommendation: Schedule load balancing
    * Risk Score: 78/100 (High failure probability in 48h)
  - Dell Precision Disk: 89% Full (CRITICAL)
    * Recommendation: Immediate cleanup + archive old logs
    * Risk Score: 92/100 (Imminent failure)
  - Raspberry Pi Network: High Latency Detected
    * Recommendation: Investigate DNS/routing
    * Risk Score: 54/100 (Monitor closely)
```

**Integration Points:**
- GPU monitoring (NVIDIA tools)
- System metrics (Prometheus)
- Node SSH access for deep diagnostics
- Automated maintenance workflows (n8n)

---

### 🚀 `deployment-ops.skill` (Optional)
**Purpose:** Automated deployment and node lifecycle management

**Capabilities:**
- Container image build and push
- Node provisioning via Proxmox
- Service health verification
- Rollback procedures
- Blue-green deployment logic

---

## 🛠️ Integration Tools

### `ollama_suite.py`
A comprehensive bridge for interacting with local LLMs via the Ollama API.

**Features:**
- **Structured Prompts:** Template-based prompt generation with context injection
- **Response Parsing:** Extract structured data from LLM responses
- **Context Management:** Maintain conversation history and domain context
- **Model Selection:** Switch between local models (Mistral, Llama, etc.)
- **Streaming:** Real-time response streaming for long-running tasks

**Example:**
```python
from ollama_suite import OllamaAgent

agent = OllamaAgent(model="mistral", base_url="http://arch-cluster:11434")

# Security analysis task
response = agent.invoke(
    skill="security-ops",
    task="Analyze IDS alert pattern",
    context={"alert_data": [...], "historical_baselines": {...}}
)

# Maintenance prediction
prediction = agent.invoke(
    skill="predict-maint",
    task="Forecast GPU cluster capacity",
    context={"metrics": [...], "historical_trends": [...]}
)
```

---

### `gemini_cli_bridge.py`
Integration with Gemini CLI for external AI model capabilities

**Features:**
- Command-line API wrapper
- Batch prompt execution
- Response caching
- Fallback logic to local models

---

## 🔗 Ecosystem Integration

```
┌──────────────────────────────────────────┐
│   Local AI Agent (Gemini CLI / Ollama)   │
└───────────────────┬──────────────────────┘
                    │
        ┌───────────▼───────────┐
        │ sovereign-ai-skills   │
        │                       │
        ├── security-ops.skill  │
        ├── predict-maint.skill │
        └── ollama_suite.py     │
            └───────┬───────┘
                    │
        ┌───────────┼──────────────┬──────────────┐
        │           │              │              │
    ┌───▼────┐  ┌──▼────┐  ┌─────▼─────┐  ┌────▼────┐
    │ cyber- │  │sover- │  │local-ai-  │  │n8n-auto-│
    │sec-lab │  │eign   │  │sovereign- │  │mation   │
    │auto    │  │ai-    │  │stack      │  │hub      │
    │        │  │infra  │  │           │  │         │
    └────────┘  └───────┘  └───────────┘  └─────────┘
        │           │           │               │
        └─────┬─────┴─────┬─────┘               │
              │           │                    │
         ┌────▼───────┐   │         ┌──────────▼───────┐
         │ Lab Nodes  │   │         │ Orchestration    │
         │ (SSH/APIs) │   │         │ Workflows        │
         └────────────┘   │         └──────────────────┘
                          │
                    ┌─────▼──────┐
                    │ Monitoring │
                    │ (Prometheus)│
                    └────────────┘
```

---

## 🚀 Usage Patterns

### Pattern 1: Security Incident Response
```
Alert Triggered → Agent Invokes security-ops.skill
  → Analyze alert patterns
  → Generate response recommendations
  → Trigger n8n incident-response workflow
  → Execute remediation on lab nodes
  → Log forensic evidence
```

### Pattern 2: Predictive Maintenance Check
```
Scheduled Job → Agent Invokes predict-maint.skill
  → Collect metrics from all nodes
  → Analyze trends and anomalies
  → Score failure risks
  → Generate maintenance recommendations
  → Auto-trigger maintenance workflows if critical
```

### Pattern 3: Infrastructure Decision Support
```
Agent Query → Invoke appropriate skill
  → Use Ollama for reasoning
  → Parse response for actionable insights
  → Pass to n8n for workflow execution
  → Return results to human operator
```

---

## 🔐 Security & Access Control

- **Skill Isolation:** Each skill runs in its own execution context
- **Node Access:** SSH keys managed per-skill for least-privilege access
- **Audit Logging:** All skill invocations logged with inputs/outputs
- **Rate Limiting:** Prevent abuse via execution throttling

---

## 📦 Installation & Setup

```bash
# 1. Clone repository
git clone https://github.com/Dinaverse/sovereign-ai-skills.git
cd sovereign-ai-skills

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Configure Ollama connection
export OLLAMA_API=http://<arch-cluster-ip>:11434

# 4. Test skills
python -m pytest tests/

# 5. Deploy to lab nodes
./deploy.sh
```

---

## 🧪 Testing Skills

```bash
# Test security-ops skill
python -m skills.security_ops --test-mode --alert-sample ./samples/alert.json

# Test predict-maint skill
python -m skills.predict_maint --test-mode --metrics ./samples/metrics.json

# Test ollama integration
python -c "from ollama_suite import OllamaAgent; a = OllamaAgent(); print(a.health_check())"
```

---

## 📊 Monitoring Skill Execution

Skills expose Prometheus metrics:

```
ai_skill_invocations_total          # Total skill executions
ai_skill_duration_seconds           # Execution time per skill
ai_skill_errors_total               # Failed executions
ai_skill_decision_confidence        # Confidence score of decisions
ollama_inference_latency_seconds    # LLM response time
```

---

## 🛠️ Development

### Adding a New Skill

1. Create `skills/my_skill.py`
2. Implement `Skill` base class
3. Define `invoke()` method with task logic
4. Add prometheus metrics
5. Write tests in `tests/test_my_skill.py`
6. Document in README
7. Deploy via `deploy.sh`

### Skill Template

```python
from skills.base import Skill
from prometheus_client import Counter, Histogram

class MySkill(Skill):
    def __init__(self):
        self.invocations = Counter('my_skill_invocations', 'Total invocations')
        self.duration = Histogram('my_skill_duration_seconds', 'Execution time')
    
    def invoke(self, task: str, context: dict) -> dict:
        """Execute skill task with provided context"""
        with self.duration.time():
            self.invocations.inc()
            # Task logic here
            return {"status": "success", "result": {...}}
```

---

## 🔗 Related Repositories

| Repository | Role | Integration |
|------------|------|-------------|
| [`local-ai-sovereign-stack`](https://github.com/Dinaverse/local-ai-sovereign-stack) | Ollama runtime | LLM inference backend |
| [`cybersecurity-lab-automation`](https://github.com/Dinaverse/cybersecurity-lab-automation) | Security automation | Security operations execution |
| [`sovereign-ai-infrastructure`](https://github.com/Dinaverse/sovereign-ai-infrastructure) | Infrastructure context | Node management & monitoring |
| [`n8n-automation-hub`](https://github.com/Dinaverse/n8n-automation-hub) | Workflow orchestration | Skill-triggered automation |
| [`my-sovereign-lab`](https://github.com/Dinaverse/my-sovereign-lab) | Lab documentation | Operational reference |

---

## 📞 Support

- **Bug Reports:** GitHub Issues
- **Skill Development:** See `DEVELOPMENT.md`
- **Integration Help:** Check `docs/INTEGRATION.md`

---

*Skills that run locally. AI sovereignty in practice.*

## License

See [LICENSING.md](LICENSING.md) for file-level licensing scope.


---

## Repository governance and audit requirements

This repository adopts the [GitHub Project Standard](https://github.com/Dinaverse/GitHub-Project-Standard) with repository-specific constraints in `AGENTS.md`. Every audit must include six specialist roles; the Bug Hunter is mandatory. Procedures, evidence requirements, safe test boundaries and the initial audit baseline are documented under `agents/`, `workflows/`, `policies/` and `docs/AUDIT-BASELINE.md`.

**Security boundary:** the executable allowlist in `native_security_tools_function.py` is not a target-authorization mechanism. The calling agent/UI and deployment must enforce user authorization and explicitly permitted target scope. The repository does not currently prove those deployment controls. Do not run security tools against public or third-party targets.

**Documentation status:** some integration, deployment, package, sample and metrics references in this README are not present in the tracked repository tree. Treat them as architecture/examples until their implementation or external deployment location is verified. See `README-AUDIT-NOTES.md`.
