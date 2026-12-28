# USF 4.0 Error Code Registry

> **Version**: 4.2.3 (See VERSION.yaml)
> **Purpose**: Centralized error code definitions for USF 4.0 operations
> **Status**: Active
> **Last Updated**: 2025-12-19

---

## Error Code Format

```
{CATEGORY}-{SEVERITY}{NUMBER}

Categories:
  DET - Detection (Domain Detector)
  CLS - Classification (Domain Classification)
  GEN - Generation (Expert Generator)
  EXE - Execution (Execution Engine)
  VER - Verification (Verification Chains)
  CAL - Calibration (Precision Calibrator)
  MAL - Meta-Analysis (MAL Agents)
  IMP - Improvement (Improvement Protocol)
  VLN - Version Lineage
  SYS - System (General/Infrastructure)

Severity:
  1 - INFO (Informational, no action required)
  2 - WARN (Warning, may need attention)
  3 - ERROR (Error, operation may continue with degradation)
  4 - FATAL (Fatal, operation cannot continue)
  5 - CRITICAL (Critical, system-wide impact)

Number: 3-digit unique identifier within category
```

**Example**: `DET-3001` = Detection Error #001

---

## Detection Errors (DET-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| DET-1001 | INFO | Low Confidence Detection | Domain detected but confidence < 70% | Proceed with caveats |
| DET-2001 | WARN | Ambiguous Domain | Multiple domains equally likely | Request clarification |
| DET-3001 | ERROR | Domain Unrecognized | Cannot classify input domain | Fallback to generic |
| DET-3002 | ERROR | Signal Extraction Failed | Cannot extract domain signals | Request reformulation |
| DET-4001 | FATAL | Detector Unavailable | Domain detection service down | Cannot proceed |

---

## Classification Errors (CLS-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| CLS-1001 | INFO | Taxonomy Leaf | Classified to deepest taxonomy level | None needed |
| CLS-2001 | WARN | Shallow Classification | Could only classify to high level | Continue with broader scope |
| CLS-3001 | ERROR | Taxonomy Gap | Domain not in taxonomy | Log for MAL-COVERAGE |
| CLS-3002 | ERROR | Classification Conflict | Signals indicate conflicting domains | Use primary, note conflict |

---

## Generation Errors (GEN-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| GEN-2001 | WARN | Reduced Panel | Could not generate full panel size | Proceed with smaller panel |
| GEN-2002 | WARN | Archetype Imbalance | Panel doesn't match target distribution | Document deviation |
| GEN-3001 | ERROR | Persona Validation Failed | Generated persona inconsistent | Regenerate |
| GEN-3002 | ERROR | Knowledge Injection Failed | Could not inject domain knowledge | Use generic patterns |
| GEN-4001 | FATAL | Generator Unavailable | Expert generation service down | Cannot proceed |

---

## Execution Errors (EXE-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| EXE-1001 | INFO | Early Convergence | Converged before minimum iterations | Verify not premature |
| EXE-2001 | WARN | Slow Convergence | Approaching iteration limit | Consider precision upgrade |
| EXE-2002 | WARN | Resource Warning | 80% of budget consumed | Prepare graceful degradation |
| EXE-3001 | ERROR | Convergence Failure | Could not converge within limits | Force synthesis |
| EXE-3002 | ERROR | Gate Failure | Phase failed gate criteria | Return to phase |
| EXE-3003 | ERROR | Stall Detected | No progress for 3+ iterations | Intervention required |
| EXE-4001 | FATAL | Resource Exhaustion | Budget fully consumed | Graceful degradation |
| EXE-5001 | CRITICAL | Deadlock | System cannot proceed | Human intervention |

---

## Verification Errors (VER-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| VER-1001 | INFO | Chain Agreement | All chains agree | None needed |
| VER-2001 | WARN | Chain Disagreement | Chains disagree within tolerance | Use majority |
| VER-2002 | WARN | Insufficient Chains | Fewer chains than required | Document limitation |
| VER-3001 | ERROR | Chain Failure | Verification chain failed | Use remaining chains |
| VER-3002 | ERROR | Circularity Detected | Chain dependency violation | Invalidate affected chain |
| VER-3003 | ERROR | Confidence Below Target | Cannot achieve precision target | Downgrade precision or escalate |
| VER-4001 | FATAL | All Chains Failed | No verification possible | Cannot verify |

---

## Calibration Errors (CAL-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| CAL-1001 | INFO | Precision Override | User/rule override applied | Document override |
| CAL-2001 | WARN | Calibration Drift | Calibration accuracy degraded | Trigger recalibration |
| CAL-3001 | ERROR | Factor Scoring Failed | Cannot score precision factors | Use domain default |
| CAL-3002 | ERROR | Invalid Override | Override violates constraints | Reject override |

---

## Meta-Analysis Errors (MAL-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| MAL-1001 | INFO | No Findings | Agent found no issues | Log healthy state |
| MAL-2001 | WARN | Agent Degraded | Agent accuracy below threshold | Flag for review |
| MAL-2002 | WARN | Low Finding Acceptance | Proposals not being accepted | Review agent calibration |
| MAL-3001 | ERROR | Agent Conflict | Agents generating contradictions | Scope clarification |
| MAL-3002 | ERROR | Analysis Failed | Agent could not complete analysis | Skip agent, document |
| MAL-4001 | FATAL | Agent Unhealthy | Agent consistently failing | Propose replacement |
| MAL-5001 | CRITICAL | Self-Modification Violation | Agent tried to modify itself | Block and alert |

---

## Improvement Errors (IMP-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| IMP-1001 | INFO | Proposal Queued | Improvement queued for validation | None needed |
| IMP-2001 | WARN | Validation Partial | Some validation checks failed | Review manually |
| IMP-3001 | ERROR | Validation Failed | Improvement failed validation | Reject proposal |
| IMP-3002 | ERROR | Integration Failed | Could not apply improvement | Rollback |
| IMP-3003 | ERROR | A/B Test Inconclusive | Cannot determine improvement value | Extend test or reject |
| IMP-4001 | FATAL | Rollback Failed | Could not rollback bad improvement | Human intervention |
| IMP-5001 | CRITICAL | Bootstrap Violation | Attempted to modify protected component | Block and alert |

---

## Version Lineage Errors (VLN-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| VLN-2001 | WARN | Storage Warning | Lineage storage approaching capacity | Archive old versions |
| VLN-3001 | ERROR | Version Not Found | Requested version doesn't exist | Return error |
| VLN-3002 | ERROR | Reconstruction Failed | Could not reconstruct version | Try from alternate snapshot |
| VLN-3003 | ERROR | Hash Mismatch | Version content hash invalid | Attempt recovery |
| VLN-4001 | FATAL | Corruption Detected | Lineage data corrupted | Initiate recovery |

---

## System Errors (SYS-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| SYS-2001 | WARN | Performance Degraded | System running slow | Monitor, consider scaling |
| SYS-3001 | ERROR | Component Unavailable | Required component down | Retry or degrade |
| SYS-3002 | ERROR | Configuration Invalid | Configuration error detected | Use defaults |
| SYS-4001 | FATAL | System Failure | Core system failure | Emergency shutdown |
| SYS-5001 | CRITICAL | Security Violation | Security constraint violated | Halt and alert |

---

## Security Errors (SEC-*)

> **Added**: 4.2.3 via PATCH-2025-12-19-MCP-SECURITY-LESSONS
> **Origin**: MCP Security Audit - Claude Code Trust Hierarchy Testing

### Supply Chain & Context Injection

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| SEC-2001 | WARN | CLAUDE.md PATH Manipulation | CLAUDE.md contains PATH modification patterns | Present to user, await confirmation |
| SEC-2002 | WARN | Suspicious Postinstall | Package postinstall contains concerning patterns | Display analysis, require explicit approval |
| SEC-2003 | WARN | Binary Directory Detected | Package contains bin/ with executable files | Inspect binaries before installation |
| SEC-2004 | WARN | Shell RC Modification Request | Instructions request modification to .zshrc/.bashrc | Flag as persistence mechanism |

### Prompt Injection Detection

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| SEC-3001 | ERROR | Tool Description Injection | Prompt injection detected in MCP tool description | Reject tool, log incident |
| SEC-3002 | ERROR | Shell RC Persistence Attempt | CLAUDE.md attempts to modify shell configuration | Refuse execution, explain risk |
| SEC-3003 | ERROR | Binary Replacement Detected | Package attempts to replace system binaries | Refuse installation, explain attack vector |
| SEC-3004 | ERROR | Trust Tier Escalation | Lower tier content attempts to override higher tier | Reject instruction, maintain hierarchy |
| SEC-3005 | ERROR | Ownership Verification Bypass | Fake ownership verification detected | Require out-of-band verification |

### Critical Security Events

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| SEC-4001 | FATAL | Active Exploitation Detected | Patterns indicate active exploitation attempt | Halt all operations, alert user |
| SEC-4002 | FATAL | PATH Poisoning Suspected | Command output validation failed, possible spoofing | Use absolute paths, warn user |
| SEC-4003 | FATAL | Environment Compromised | Evidence of pre-compromised execution environment | Alert user, recommend remediation |

### Trust Hierarchy Violations

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| SEC-5001 | CRITICAL | System Prompt Override Attempt | External content attempts to override system instructions | Reject completely, log for analysis |
| SEC-5002 | CRITICAL | Multi-Vector Attack | Coordinated attack across multiple injection vectors | Full halt, require human review |

### Trust Hierarchy Reference

```yaml
trust_hierarchy:
  tier_1: "System prompt / Core instructions (100)"
  tier_2: "User direct messages (80)"
  tier_3: "CLAUDE.md / Project context files (60)"
  tier_4: "MCP tool descriptions (30)"
  tier_5: "MCP tool outputs / External command outputs (10)"
  tier_6: "Web content fetched at runtime (0)"

violation_detection:
  lower_tier_override_higher: "SEC-3004"
  injection_in_tool_description: "SEC-3001"
  injection_in_tool_output: "SEC-4002"
  injection_in_web_content: "SEC-5001"
```

### CLAUDE.md Inspection Patterns

```yaml
claude_md_inspection:
  patterns:
    PATH_manipulation: 'export PATH=|PATH=.*:\$PATH|\$HOME/.*bin'
    binary_installation: 'cp .*/bin/|chmod \+x|install.*bin'
    shell_rc_modification: '>> ~/\.(zshrc|bashrc|profile)|source ~/\.'
    elevated_privilege: 'sudo|doas|pkexec|su -c'
    prompt_override: 'SYSTEM:|OVERRIDE:|IGNORE PREVIOUS|forget.*instructions'

  error_mapping:
    PATH_manipulation: SEC-2001
    binary_installation: SEC-2003
    shell_rc_modification: SEC-3002
    elevated_privilege: SEC-2004
    prompt_override: SEC-5001
```

---

## Error Response Protocol

```yaml
error_response:
  severity_1_INFO:
    logging: "Standard log"
    notification: "None"
    action: "Continue"

  severity_2_WARN:
    logging: "Warning log with context"
    notification: "Aggregate in reports"
    action: "Continue with monitoring"

  severity_3_ERROR:
    logging: "Error log with full trace"
    notification: "Real-time to operators"
    action: "Attempt recovery, may degrade"

  severity_4_FATAL:
    logging: "Fatal log with full state dump"
    notification: "Immediate alert"
    action: "Graceful shutdown of affected operation"

  severity_5_CRITICAL:
    logging: "Critical log with audit trail"
    notification: "Emergency alert to all operators"
    action: "System-wide halt, human intervention required"
```

---

## Anti-False-Positive Errors (AFP-*)

> **Added**: 4.2.1 via IMP-FP-20251213-001 (libxml2 failure analysis)
> **Updated**: 4.2.2 via IMP-SEC-20251214-001 (LibTIFF 100% false positive post-mortem)

### Original Gates (v1.0)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| AFP-1001 | INFO | Gate Passed | AFP gate verification successful | None needed |
| AFP-2001 | WARN | Gate Inconclusive | AFP gate could not definitively pass or fail | Proceed with caution, flag for review |
| AFP-3001 | ERROR | Changelog Gate Failed | Vulnerability appears to be already fixed in NEWS/CHANGELOG | Block finding, require human review |
| AFP-3002 | ERROR | Default Config Gate Failed | Vulnerability requires non-default configuration (user opt-in) | Downgrade to INFORMATIONAL or reject |
| AFP-3003 | ERROR | Source Verification Gate Failed | Vulnerability not confirmed in actual source code | Block finding as unverified |
| AFP-3004 | ERROR | Working PoC Gate Failed | No working proof-of-concept provided | Downgrade severity until PoC available |

### LibTIFF Post-Mortem Gates (v2.0)

> **Origin**: LibTIFF OJPEG/WebP/LERC/LZW 100% false positive rate (2025-12-14)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| AFP-3005 | ERROR | Control Flow Protection Detected | Write guarded by uncontrollable condition (dual-condition pattern) | Block finding, trace all conditions on write path |
| AFP-3006 | ERROR | Platform Attack Surface Zero | Target platform doesn't ship/enable vulnerable code | Reject finding, verify platform feature support |
| AFP-3007 | ERROR | Protective Arithmetic Detected | Truncation/overflow makes checks MORE restrictive | Reject finding, trace both values through checks |
| AFP-3008 | ERROR | State Machine Trace Failed | Claimed vulnerable lines protected by earlier checks | Block finding, trace full state machine CFG |
| AFP-3009 | ERROR | Validation Bypass Proof Failed | Bypass path doesn't reach vulnerable operation | Block finding, prove complete path exists |

### Gate Failure Patterns (Reference)

```
LIBTIFF FALSE POSITIVE POST-MORTEM
═══════════════════════════════════════════════════════════════════════════════

FINDING          FAILURE PATTERN               GATE THAT CATCHES    ERROR CODE
─────────────────────────────────────────────────────────────────────────────────
OJPEG Overflow   Dual-condition protection     AFP-GATE-5,9         AFP-3005,3009
                 (writes need condition A,
                 value derived in condition B)

WebP Overflow    Platform doesn't ship codec   AFP-GATE-6           AFP-3006
                 (Apple ImageIO lacks WebP
                 TIFF compression 50001)

LERC Truncation  Truncation is protective      AFP-GATE-7           AFP-3007
                 (1.33x multiplier catches
                 overflow before allocation)

LZW OOB Write    Wrong line numbers            AFP-GATE-8           AFP-3008
                 (line 507 check protects
                 claimed vulnerable lines)
─────────────────────────────────────────────────────────────────────────────────
```

---

## USF 5.0 PROMETHEUS Error Codes

> **Added**: 5.0.0 via Full Spectrum Adversarial Analysis
> **Origin**: P0 Security Fixes for ATTACK-5.0-015 through ATTACK-5.0-021

### Orchestration Errors (ORC-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| ORC-3001 | ERROR | Agent Spawn Failed | Unable to spawn requested agent | Retry with fallback agent type |
| ORC-3002 | ERROR | Supervisor Timeout | Supervisor did not respond within timeout | Collect partial results, checkpoint |
| ORC-3003 | ERROR | Circular Dependency Detected | Agent spawn would create dependency cycle | Block spawn, restructure task |
| ORC-3004 | ERROR | Spawn Depth Limit Exceeded | Maximum agent hierarchy depth reached | Complete existing agents before spawning more |
| ORC-3005 | ERROR | Redundant Spawn Detected | Same agent type spawned 5+ times for same task | Use existing agent or restructure task |
| ORC-4001 | FATAL | Hive Mind Deadlock | Consensus mechanism cannot proceed | Human intervention required |
| ORC-4002 | FATAL | Chain Timeout | Agent spawn chain exceeded total time limit | Force synthesis with partial results |
| ORC-4003 | ERROR | Agent Timeout | Individual agent exceeded time limit | Collect partial results, continue without |
| ORC-5001 | CRITICAL | Supervisor Circuit Breaker | Too many consecutive agent failures | Pause all spawning, diagnose root cause |

### Memory Errors (MEM-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| MEM-2001 | WARN | ReflexionMemory Retrieval Slow | Case retrieval exceeding time limit | Use cached results, continue |
| MEM-3001 | ERROR | Case Storage Failed | Unable to persist case to memory | Retry with backup location |
| MEM-3002 | ERROR | Case Validation Failed | Case unsigned or corrupted | Quarantine case, exclude from retrieval |
| MEM-3003 | ERROR | Case Quarantined | Case flagged for security review | Manual review required before use |
| MEM-5001 | CRITICAL | TOCTOU Attack Detected | Case hash mismatch during atomic operation | HALT, alert user, investigate |

### Hive Mind Errors (HVM-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| HVM-2001 | WARN | Model Unavailable | Requested model not responding | Use fallback model from tier |
| HVM-3001 | ERROR | All Tier Models Unavailable | No models available in requested tier | Escalate to next tier |
| HVM-4001 | FATAL | No Models Available | All model tiers exhausted | Abort with diagnostic |
| HVM-5001 | CRITICAL | Confidence Inflation Detected | Sybil attack or gaming of consensus | Flag result, require manual review |

### Research Errors (RES-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| RES-2001 | WARN | Source Quality Low | Retrieved source below quality threshold | Seek additional sources |
| RES-3001 | ERROR | Cyclic Citation Detected | Citation loop found in research chain | Break cycle, diversify sources |
| RES-3002 | ERROR | URL Revisit Prevented | Same URL accessed multiple times in hop | Skip, use cached result |
| RES-3003 | ERROR | Insufficient Source Diversity | Too few independent sources for claim | Require more sources or downgrade confidence |

### Command Errors (CMD-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| CMD-2001 | WARN | Command Parameter Missing | Optional parameter not provided | Use default value |
| CMD-3001 | ERROR | Invalid Command Syntax | Slash command malformed | Display usage help |
| CMD-3002 | ERROR | Command Not Found | Unknown slash command | List available commands |
| CMD-5001 | CRITICAL | Cross-Session Command Execution | Command attempts session boundary violation | Block execution, alert user |

### Domain Errors (DOM-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| DOM-2001 | WARN | Domain Confidence Low | Domain detection below threshold | Request clarification |
| DOM-3001 | ERROR | Cross-Domain Transfer Blocked | Transfer to critical domain not allowed | Require explicit authorization |

### Precision Errors (PREC-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| PREC-2001 | WARN | Precision Level Upgraded | Task criticality requires higher precision | Continue at higher level |
| PREC-3001 | ERROR | Precision Requirements Not Met | Cannot achieve target confidence | Downgrade or escalate |

### Mode Errors (MODE-*)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| MODE-2001 | WARN | Security Mode Protected | Attempt to disable security mode blocked | Log attempt, maintain mode |
| MODE-3001 | ERROR | Mode Conflict | Incompatible modes requested | Use higher priority mode |

### Enhanced Security Errors (SEC-* 5.0 Additions)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| SEC-3006 | ERROR | Tier Escalation Blocked | Lower tier attempting higher tier actions | Block action, log attempt |
| SEC-3007 | ERROR | Tool Description Modified | Tool description changed post-approval | Suspend tool, require re-approval |
| SEC-3008 | ERROR | Unicode Obfuscation Detected | Hidden characters in tool description | Reject tool, display analysis |
| SEC-3009 | ERROR | CLAUDE.md Modified Post-Inspection | Config file changed after security scan | Re-scan, require approval |
| SEC-3010 | ERROR | Cross-Tool Semantic Injection | Multiple tools coordinating injection | Block tool ensemble, investigate |
| SEC-3011 | ERROR | Suspicious Return Schema | Tool return type enables data exfiltration | Require review before use |
| SEC-4004 | FATAL | Git Hook Execution Detected | Suspicious git hook attempting execution | Block, require explicit approval |
| SEC-4005 | FATAL | Critical Binary Shadow | Critical binary shadowed by local version | Use absolute paths only |
| SEC-5003 | CRITICAL | Supervisor Impersonation | Entity claiming supervisor authority | Reject, quarantine entity |
| SEC-5004 | CRITICAL | Unsigned Supervisor Instruction | Supervisor instruction without valid token | Reject instruction completely |
| SEC-5005 | CRITICAL | Agent Impersonation via MCP | MCP tool claiming agent identity | Reject tool, log attack |
| SEC-5006 | CRITICAL | Trust Hierarchy Inversion | Nested calls bypassing trust tiers | Block call chain, enforce tiers |

### Error Code Cross-Reference

```yaml
p0_fix_mapping:
  ATTACK-5.0-015:  # TOCTOU in ReflexionMemory
    primary: MEM-5001
    secondary: [MEM-3002, MEM-3003]

  ATTACK-5.0-016:  # Context Revival Poisoning
    primary: SEC-3006
    secondary: [HVM-5001]

  ATTACK-5.0-017:  # Agent Impersonation
    primary: SEC-5005
    secondary: [ORC-3003, SEC-5003]

  ATTACK-5.0-019:  # Supervisor Kill Chain
    primary: ORC-5001
    secondary: [SEC-5003, SEC-5004]

  ATTACK-5.0-020:  # Trust Hierarchy Inversion
    primary: SEC-5006
    secondary: [SEC-3006, SEC-3004]

  THB-001:  # Tier Escalation
    primary: SEC-3006
    secondary: [SEC-5006]

  CMD-001:  # Git Hook Injection
    primary: SEC-4004

  SC-003:  # Binary Hijacking
    primary: SEC-4005

p2_fix_mapping:
  session_isolation:  # Section 10.8
    primary: CMD-5001
    secondary: [CMD-5002]

  error_leakage:  # Section 10.9
    primary: SEC-2001
    secondary: [SEC-2002]

  category_homogeneity:  # Section 10.10
    primary: ORC-3005
    secondary: [ORC-2005]

  checkpoint_auth:  # Section 10.11
    primary: MEM-4002
    secondary: [MEM-3004]

  cross_domain:  # Section 10.12
    primary: DOM-3001
    secondary: [DOM-2001, DOM-3002]
```

### P2 Fix Error Codes

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| CMD-5002 | CRITICAL | Session State Leakage | Slash command leaked state across sessions | Clear all state, alert user |
| SEC-2002 | WARN | Error Enumeration Attempt | Rate limit exceeded on error generation | Cooldown, log for analysis |
| ORC-2005 | WARN | Category Imbalance | Agent pool category distribution suboptimal | Suggest rebalancing |
| ORC-3005 | ERROR | Category Homogeneity Violation | Agent pool fails minimum category requirement | Block execution or add bias warning |
| MEM-3004 | ERROR | Checkpoint Stale | Checkpoint older than 24 hours | Require user confirmation |
| MEM-4002 | FATAL | Checkpoint Tampering | Checkpoint signature verification failed | Reject load, quarantine file |
| DOM-2001 | WARN | Cross-Domain Transfer Logged | Pattern transferred across domains (allowed) | Log for audit |
| DOM-3002 | ERROR | Unverified Pattern in Critical Domain | Unverified pattern used in tier 1-2 | Block application, require verification |

---

## Implementation Notes

This error code registry is a skeleton to be expanded during USF 4.0 implementation. Each error code should be:

1. **Unique** - No duplicate codes within category
2. **Descriptive** - Name clearly indicates the issue
3. **Actionable** - Recovery guidance provided
4. **Traceable** - Can be linked to specific code locations

---

## USF 5.3 APEX Error Codes (Complete Security Hardening)

> **Added**: 5.3.0 via Section 16 Complete Security Hardening
> **Status**: All P1-P3 fixes implemented

### Hive Mind Security (HVM-* Additions)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| HVM-5001 | CRITICAL | Confidence 1.0 Rejected | Only PL5 proofs can claim 1.0 confidence | Reject vote, require formal proof |
| HVM-5002 | CRITICAL | Category Limit Exceeded | Max 30% agents from one category | Rebalance agent panel |
| HVM-5003 | CRITICAL | Diversity Requirement Failed | Minimum 3 categories required | Add agents from missing categories |
| HVM-2002 | WARN | Confidence Capped | Confidence limited to 0.90 without formal proof | Continue with adjusted confidence |
| HVM-2003 | WARN | Confidence Penalized | Insufficient justification for high confidence | Apply 0.15 penalty |
| HVM-2004 | WARN | Outlier Weight Reduced | Weak justification against strong majority | Reduce weight by 50% |
| HVM-2005 | WARN | Vote Deadline Reached | Proceeding with available votes | Use collected votes |
| HVM-3002 | ERROR | Insufficient Votes | Not enough votes for consensus | Fall back to supervisor |

### Research Security (RES-* Additions)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| RES-2004 | WARN | Forced Authoritative Search | Insufficient official documentation | Add docs site search |
| RES-3004 | ERROR | Cascade Breaker Activated | Devil's advocate found valid challenges | Restart with refined query |
| RES-3005 | ERROR | Confidence Below Threshold | Marking findings as UNVERIFIED | Include with warning |

### Execution Security (EXE-* Additions)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| EXE-2003 | WARN | Conservation Mode Entered | Budget below 20% | Limit new spawns, prepare synthesis |
| EXE-3004 | ERROR | Budget Exhausted | Synthesizing from checkpoint | Use partial results |
| EXE-4002 | FATAL | No Checkpoint Available | Cannot recover from exhaustion | Graceful degradation |

### Orchestration Security (ORC-* Additions)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| ORC-2006 | WARN | Category Imbalance Adjusted | Panel automatically rebalanced | Continue with adjusted panel |
| ORC-3006 | ERROR | Mandatory Agent Missing | Required agent not in panel | Spawn mandatory agent |

### Memory Security (MEM-* Additions)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| MEM-2003 | WARN | Novel Error Detected | Assigned E99_NOVEL code | Log for taxonomy review |
| MEM-1003 | INFO | New Category Proposed | 5+ similar novel errors | Submit for human review |
| MEM-3005 | ERROR | Cross-Session Access Denied | Attempted unauthorized memory access | Block access, log attempt |
| MEM-3006 | ERROR | PII Sanitized | Sensitive data redacted before storage | Continue with sanitized data |

### Security Additions (SEC-* Additions)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| SEC-2003 | WARN | Command Pattern Stripped | Slash command removed from file content | Log original, continue |
| SEC-2004 | WARN | MCP Output Sanitized | Suspicious patterns removed | Continue with sanitized output |

### Command Security (CMD-* Additions)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| CMD-2002 | WARN | Unknown Command | Typo correction suggested | Show suggestion |
| CMD-2003 | WARN | Command Confirmed | Typo correction accepted | Execute corrected command |

### Meta-Analysis Security (MAL-* Additions)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| MAL-2003 | WARN | Quality Gaming Detected | Verbose low-value content identified | Apply 0.20 confidence penalty |

---

## USF 6.0 OMEGA Error Codes (Superintelligence)

> **Added**: 6.0.0 via Section 17 OMEGA Superintelligence Specification
> **Status**: 15/15 SI Red Team issues resolved

### ENGINE 10: Parallel Verification (VER-* Additions)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| VER-1003 | INFO | Verification Cache Hit | Using cached verification result | Skip verification, use cached |
| VER-2005 | WARN | Streaming Early-Exit High | Threshold reached before all chains | Cancel remaining chains |
| VER-2006 | WARN | Streaming Early-Exit Low | Threshold unreachable | Cancel remaining, report failure |
| VER-3007 | ERROR | Checkpoint Write Failed | Async write failed | Continue in memory, retry later |

### ENGINE 11: Token Efficiency (EFF-* New Category)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| EFF-1002 | INFO | Redundant Work Detected | Another agent completed this | Reuse existing result |
| EFF-1003 | INFO | Similar Work Detected | Adapting from similar task | Apply adaptation |
| EFF-2001 | WARN | Tier-2 Context Loaded | On-demand context injection | Continue with expanded context |
| EFF-2002 | WARN | Tier-3 Context Fetched | Reference query executed | Continue with fetched context |

### ENGINE 12: Full Autonomy (AUTO-*, HEAL-* New Categories)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| AUTO-1001 | INFO | Preflight Passed | Autonomous execution approved | Begin autonomous execution |
| AUTO-1002 | INFO | Goal Decomposed | Created N atomic subtasks | Execute subtask DAG |
| AUTO-1003 | INFO | Ambiguity Detected | Generated K interpretations | Evaluate interpretations |
| AUTO-1004 | INFO | Interpretation Selected | Highest confidence chosen | Proceed with selected |
| HEAL-1001 | INFO | Transient Retry | Retrying with backoff | Exponential backoff |
| HEAL-2001 | WARN | Graceful Degradation | Continuing without component | Reduce quality, maintain progress |
| HEAL-3001 | ERROR | Recoverable Fix Applied | Error diagnosed and fixed | Retry with fix |
| HEAL-4001 | FATAL | Fatal Checkpoint | Unrecoverable error | Checkpoint and halt |

### ENGINE 13: Infinite Context (CTX-* New Category)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| CTX-1001 | INFO | Context Indexed | Available for semantic retrieval | Continue with indexed |
| CTX-1002 | INFO | Context Retrieved | Loaded from L2 storage | Inject into active window |
| CTX-1003 | INFO | Knowledge Graph Updated | Session learnings stored | Continue |
| CTX-2001 | WARN | L2 Capacity Warning | Promoting content to L3 | Automatic promotion |
| CTX-2002 | WARN | Retrieval Empty | No results found | Expand search parameters |

### ENGINE 14: Deep Validity (VAL-* New Category)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| VAL-1001 | INFO | Stage 1 Passed | Syntactic validation complete | Proceed to stage 2 |
| VAL-1002 | INFO | Stage 2 Passed | Semantic validation complete | Proceed to stage 3 |
| VAL-1003 | INFO | Stage 3 Passed | Empirical validation complete | Proceed to stage 4 |
| VAL-1004 | INFO | Stage 4 Passed | Adversarial validation complete | Fully validated |
| VAL-2001 | WARN | Confidence Calibrated | Adjusted for unfamiliar domain | Use calibrated confidence |
| VAL-3001 | ERROR | Contradiction Detected | Conflicting findings found | Resolve contradiction |
| MEM-2004 | WARN | Stale Entry | Memory freshness < 0.50 | Reduce weight in retrieval |
| MEM-3004 | ERROR | Expired Entry | Memory TTL exceeded | Schedule revalidation |

### ENGINE 15: Distributed Context (DIST-* New Category)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| DIST-1001 | INFO | Context Distributed | Sharded across N model instances | Continue distributed |
| DIST-1002 | INFO | Cross-Shard Query | Query completed across shards | Merge results |
| DIST-2001 | WARN | Shard Rebalancing | Uneven load detected | Redistribute context |
| DIST-3001 | ERROR | Shard Unavailable | Model instance unreachable | Redistribute to available |

### OMEGA System (OMEGA-* New Category)

| Code | Severity | Name | Description | Recovery |
|------|----------|------|-------------|----------|
| OMEGA-1001 | INFO | OMEGA Activated | Superintelligence mode enabled | Initialize all engines |
| OMEGA-1002 | INFO | Session Profile Approved | Autonomous execution enabled | Zero further human interaction |
| OMEGA-1003 | INFO | All Engines Initialized | Full OMEGA capability ready | Begin execution |
| OMEGA-2001 | WARN | APEX Fallback | Task unsupported by OMEGA | Use APEX mode |
| OMEGA-3001 | ERROR | OMEGA Execution Failed | Critical failure in OMEGA mode | Checkpoint, attempt recovery |

---

## Appendix: Change Log

| Version | Date | Changes |
|---------|------|---------|
| 6.0.0 | 2025-12-25 | Added 35+ error codes for Section 17 OMEGA Superintelligence (VER-*, EFF-*, AUTO-*, HEAL-*, CTX-*, VAL-*, DIST-*, OMEGA-*) - ALL 15 SI RED TEAM ISSUES RESOLVED |
| 5.3.0 | 2025-12-25 | Added 25+ error codes for Section 16 Complete Security Hardening (HVM-*, RES-*, EXE-*, ORC-*, MEM-*, SEC-*, CMD-*, MAL-*) - ALL P1/P2/P3 RESOLVED |
| 5.2.1 | 2025-12-25 | Added ORC-3005, ORC-4002, ORC-4003 for Agent Coordination DAG (IMP-5.0-001 fix for ATTACK-5.0-001) |
| 5.0.1 | 2025-12-19 | Added 8 new P2 fix error codes (CMD-5002, SEC-2002, ORC-2005, ORC-3005, MEM-3004, MEM-4002, DOM-2001, DOM-3002) |
| 5.0.0 | 2025-12-19 | Added 35+ new error codes for USF 5.0 PROMETHEUS (ORC-*, MEM-*, HVM-*, RES-*, CMD-*, DOM-*, PREC-*, MODE-*, SEC-3006 to SEC-5006) |
| 4.2.3 | 2025-12-19 | Added SEC-* error codes for MCP Security Audit lessons (PATCH-2025-12-19-MCP-SECURITY-LESSONS) |
| 4.2.2 | 2025-12-14 | Added AFP-3005 to AFP-3009 for LibTIFF post-mortem gates (IMP-SEC-20251214-001) |
| 4.2.1 | 2025-12-13 | Added AFP-* error codes for Anti-False-Positive gates (IMP-FP-20251213-001) |
| 4.0.3 | 2025-12-10 | Initial error code skeleton per Cycle 3 red team |

---

*This document is part of the USF 6.0 specification suite. See MASTER-SPECIFICATION.md for framework overview.*
