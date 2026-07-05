# 🤖 Sovereign AI Skills & Agents

> *Custom skill definitions and agent integration tools enabling local AI systems to autonomously manage security operations, infrastructure monitoring, and predictive maintenance within the sovereign lab.*

---

## 🎯 Overview

This repository defines **custom AI skills** that extend the capabilities of local language models (Gemini CLI, Ollama) running on the sovereign lab infrastructure. Skills encode domain-specific expertise, enabling autonomous agents to perform complex operational tasks without external API calls.

**Status:** ✅ Operational — Skills active and integrated

---

## 🧠 Skill Definitions

### Security Operations Skill

**File:** `security-ops.skill`

**Purpose:** Expert guidance for security monitoring, incident response, and threat analysis

**Capabilities:**
- Log analysis and anomaly detection
- Intrusion detection interpretation
- Incident response orchestration
- Forensic timeline reconstruction

**Integration:**
```
[Local AI Agent] 
    → [security-ops.skill]
    → [cybersecurity-lab-automation]
    → [Suricata IDS / Log collectors]
```

**Example Usage:**
```python
agent.invoke_skill('security-ops', {
    'task': 'analyze_suspicious_login',
    'log_data': event_logs,
    'context': 'kali-master node'
})
```

---

### Predictive Maintenance Skill

**File:** `predict-maint.skill`

**Purpose:** Infrastructure health monitoring and failure anticipation

**Capabilities:**
- Resource utilization trend analysis
- Component failure prediction
- Proactive alerting
- Capacity planning

**Integration:**
```
[Local AI Agent]
    → [predict-maint.skill]
    → [sovereign-ai-infrastructure]
    → [Prometheus metrics / node data]
```

**Example Usage:**
```python
agent.invoke_skill('predict-maint', {
    'target_node': 'arch-gpu',
    'metrics_window': '7d',
    'prediction_horizon': '30d'
})
```

---

## 🛠️ Integration Tools

### Ollama Suite (`ollama_suite.py`)

**Purpose:** Comprehensive bridge for local LLM interactions via Ollama API

**Features:**
- Structured prompt management
- Context injection and memory
- Response parsing and validation
- Stream processing for long outputs
- Error handling and retry logic

**Usage:**

```python
from ollama_suite import OllamaAgent

agent = OllamaAgent(
    model='qwen2.5:7b',
    base_url='http://ollama:11434',
    system_prompt='You are a security expert...'
)

response = agent.query(
    prompt='Analyze this security log',
    context=security_context,
    temperature=0.3,
    max_tokens=2048
)

print(response.text)
print(response.usage)  # Token counts
```

**API Methods:**
- `query(prompt, context, temperature, max_tokens)` — Single inference
- `stream_query(prompt)` — Streaming response
- `batch_process(prompts)` — Process multiple queries
- `inject_memory(memories)` — Persistent context
- `evaluate_confidence(response)` — Response quality scoring

---

### Skill Registry (`skill_registry.py`)

**Purpose:** Centralized skill discovery and invocation

**Features:**
- Dynamic skill loading
- Dependency resolution
- Execution context management
- Audit logging

**Usage:**

```python
from skill_registry import SkillRegistry

registry = SkillRegistry()

# Register skills
registry.register('security-ops', SecurityOpsSkill())
registry.register('predict-maint', PredictiveMaintenanceSkill())

# Invoke skill
result = registry.invoke('security-ops', {
    'task': 'analyze_logs',
    'data': log_data
})
```

---

## 📊 Skill Architecture

```
┌──────────────────────────────────────────────────────┐
│         Local AI Agent (Gemini CLI / Ollama)        │
└───────────────────┬──────────────────────────────────┘
                    │
         ┌──────────┴──────────┐
         │                     │
    ┌────▼──────┐        ┌────▼──────┐
    │ Skill     │        │ Ollama    │
    │ Registry  │        │ Suite     │
    └────┬──────┘        └────┬──────┘
         │                     │
    ┌────▼──────────────┬─────▼────┐
    │                   │          │
┌───▼────┐    ┌────────▼───┐  ┌──▼──────┐
│Sec-Ops │    │Predict-Maint   │  │Context │
│Skill   │    │Skill       │  │Manager  │
└───┬────┘    └────────┬───┘  └──┬──────┘
    │                 │          │
    │        ┌────────┼──────────┤
    │        │        │          │
    ▼        ▼        ▼          ▼
[Cybersecurity] [Infrastructure] [Storage] [APIs]
```

---

## 📂 Repository Structure

```
sovereign-ai-skills/
├── README.md                          (this file)
├── skills/
│   ├── security-ops.skill            Security operations skill
│   ├── predict-maint.skill           Predictive maintenance skill
│   └── [custom-skill].skill          Future skills
├── src/
│   ├── ollama_suite.py              Ollama integration
│   ├── skill_registry.py            Skill discovery & invocation
│   ├── context_manager.py           Memory & context handling
│   ├── prompt_templates.py          LLM prompt templates
│   └── utils/
│       ├── validation.py            Input/output validation
│       ├── logging.py               Audit logging
│       └── errors.py                Error handling
├── config/
│   ├── skills.yaml                 Skill configuration
│   ├── ollama-config.yaml          Ollama settings
│   └── prompt-templates.yaml       Prompt definitions
├── examples/
│   ├── security-ops-example.py     Security skill usage
│   ├── predict-maint-example.py    Maintenance skill usage
│   └── custom-skill-example.py     Template for new skills
├── tests/
│   ├── test_ollama_suite.py        Unit tests
│   ├── test_skill_registry.py
│   └── test_skills.py
├── docs/
│   ├── SKILL_DEVELOPMENT.md        Creating new skills
│   ├── INTEGRATION.md              Ecosystem integration
│   ├── PROMPT_ENGINEERING.md       LLM prompt best practices
│   └── API_REFERENCE.md            Complete API docs
└── requirements.txt                 Python dependencies
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Ollama running (http://ollama:11434)
- Local AI models loaded (Qwen 2.5:7B or equivalent)

### Installation

```bash
# 1. Clone
git clone https://github.com/Dinaverse/sovereign-ai-skills.git
cd sovereign-ai-skills

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure
cp config/skills.yaml.example config/skills.yaml
nano config/skills.yaml

# 4. Test connection
python -c "from ollama_suite import OllamaAgent; agent = OllamaAgent(); print(agent.health_check())"

# 5. Run examples
python examples/security-ops-example.py
python examples/predict-maint-example.py
```

---

## 🔌 Integration with Ecosystem

### Cybersecurity Lab Automation

```python
# From cybersecurity-lab-automation
from sovereign_ai_skills import SkillRegistry

registry = SkillRegistry()
result = registry.invoke('security-ops', {
    'task': 'analyze_suspicious_traffic',
    'pcap_file': '/path/to/capture.pcap',
    'context': 'arch-gpu network interface'
})

log_analysis(result)
generate_incident_report(result)
```

### Infrastructure Monitoring

```python
# From sovereign-ai-infrastructure
from sovereign_ai_skills import OllamaAgent

agent = OllamaAgent(model='qwen2.5:7b')
metrics = fetch_prometheus_metrics('arch-gpu', '1h')

analysis = agent.query(
    prompt=f'Analyze these infrastructure metrics and predict issues',
    context=metrics
)

if 'gpu_memory_leak' in analysis.text:
    trigger_alert('gpu-memory-pressure')
```

### n8n Workflow Automation

```json
{
  "nodes": [
    {
      "name": "Query Skill",
      "type": "webhook",
      "action": "Invoke Skill",
      "parameters": {
        "skill": "security-ops",
        "url": "http://skill-api:8000/invoke"
      }
    }
  ]
}
```

---

## 🛠️ Creating Custom Skills

### Skill Template

```python
# custom_skill.py
from skill_registry import BaseSkill

class CustomSkill(BaseSkill):
    """Custom skill implementing domain-specific logic"""
    
    def __init__(self, ollama_agent):
        self.agent = ollama_agent
        self.name = 'custom-skill'
    
    def execute(self, task, data, **kwargs):
        """
        Main execution method
        
        Args:
            task (str): Task to perform
            data (dict): Input data
            **kwargs: Additional parameters
            
        Returns:
            dict: Execution result
        """
        # 1. Prepare context
        context = self.prepare_context(data)
        
        # 2. Generate prompt
        prompt = self.generate_prompt(task, context)
        
        # 3. Query LLM
        result = self.agent.query(prompt, context)
        
        # 4. Parse and validate
        parsed = self.parse_response(result)
        
        # 5. Return result
        return {
            'status': 'success',
            'result': parsed,
            'execution_time': result.metadata['execution_time']
        }
    
    def prepare_context(self, data):
        """Prepare data for LLM processing"""
        pass
    
    def generate_prompt(self, task, context):
        """Generate LLM prompt"""
        pass
    
    def parse_response(self, response):
        """Parse and validate LLM response"""
        pass
```

---

## 📊 Performance Metrics

| Metric | Target | Current |
|--------|--------|---------|
| Skill invocation latency | <500ms | ~350ms |
| LLM response time | <2s | ~1.5s |
| Context memory | <1GB | ~600MB |
| Skill registry load | <100ms | ~50ms |

---

## 🔐 Security Considerations

- ✅ Local LLM only (no external APIs)
- ✅ Skill execution sandboxed
- ✅ Audit logging for all invocations
- ✅ Input validation and sanitization
- ✅ Output filtering for sensitive data

---

## 🐛 Troubleshooting

### Ollama Connection Failed

```bash
# Check Ollama is running
curl http://ollama:11434/api/tags

# Verify network connectivity
docker exec -it skill-agent ping ollama
```

### Skill Not Found

```python
# Debug skill registry
from skill_registry import SkillRegistry
registry = SkillRegistry()
print(registry.list_skills())
print(registry.get_skill_info('security-ops'))
```

### Poor Response Quality

```python
# Adjust LLM parameters
agent = OllamaAgent(
    model='qwen2.5:7b',
    temperature=0.2,  # Lower = more deterministic
    top_k=40,
    top_p=0.9
)
```

---

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| **[SKILL_DEVELOPMENT.md](docs/SKILL_DEVELOPMENT.md)** | Create custom skills |
| **[INTEGRATION.md](docs/INTEGRATION.md)** | Ecosystem integration |
| **[PROMPT_ENGINEERING.md](docs/PROMPT_ENGINEERING.md)** | LLM prompt best practices |
| **[API_REFERENCE.md](docs/API_REFERENCE.md)** | Complete API documentation |

---

## 🔗 Related Repositories

| Repository | Purpose |
|------------|---------|
| **[local-ai-sovereign-stack](https://github.com/Dinaverse/local-ai-sovereign-stack)** | Ollama deployment |
| **[cybersecurity-lab-automation](https://github.com/Dinaverse/cybersecurity-lab-automation)** | Security automation |
| **[sovereign-ai-infrastructure](https://github.com/Dinaverse/sovereign-ai-infrastructure)** | Infrastructure context |
| **[n8n-automation-hub](https://github.com/Dinaverse/n8n-automation-hub)** | Workflow orchestration |

---

## ✅ Operational Status

| Component | Status | Last Updated |
|-----------|--------|---|
| Skill Registry | ✅ Active | 2026-07-05 |
| Ollama Suite | ✅ Connected | 2026-07-05 |
| Security-Ops Skill | ✅ Operational | 2026-07-05 |
| Predict-Maint Skill | ✅ Operational | 2026-07-05 |
| Context Manager | ✅ Active | 2026-07-05 |
| Testing Suite | ✅ Passing | 2026-07-05 |

---

*Local AI expertise — encoded skills running locally, autonomous intelligence without external dependencies.*
