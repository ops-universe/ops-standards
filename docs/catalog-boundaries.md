# Product boundaries and maturity policy

The registry is authoritative for product identity, planned scope and reserved URLs. It does not authorize external creation, public deployment, package release or implementation. The seven existing repositories remain unchanged. blogOps and shared infrastructure are not products.

## Boundaries

- agentOps manages agent lifecycle; harnessOps wraps execution with budgets and evidence; workflowOps owns durable DAG orchestration; sandboxOps owns isolation.
- guardOps enforces actions; policyOps authors decision contracts; identityOps establishes principals; humanOps queues reviews; auditOps preserves accountability; traceOps captures execution diagnostics.
- ragOps retrieves evidence; contextOps assembles context; memoryOps stores scoped memories; vectorOps owns index adapters; knowledgeOps owns entity relationships; documentOps parses inputs.
- modelOps owns model metadata; inferenceOps serves predictions; gatewayOps routes requests; gpuOps schedules accelerator capacity; localOps targets local runtimes; edgeOps targets fleets.
- evalOps scores behavior; testOps executes tests; benchmarkOps compares systems; feedbackOps collects signals; learningOps proposes improvements; simulationOps rehearses scenarios; syntheticOps creates fixtures.
- registryOps indexes artifacts; marketplaceOps discovers offerings; connectorOps adapts services; mcpOps governs MCP tools; skillOps defines reusable capability manifests.
- costOps meters usage; paymentOps models transaction intents; deployOps controls rollout; codeOps proposes reviewed code changes. Neither payment nor release may be authorized by generated model output.
- voiceOps owns speech session adapters; multimodalOps composes typed modalities.

Mandatory dependencies describe intended adapter relationships, not installed packages. Proposed contracts are not implemented interfaces. Candidates require independent license, maintenance, security, footprint and compatibility review before adoption.

## Maturity gates

Planned: registry definition only. Scaffolded: repository and exact-commit structural/smoke evidence. In development: scoped work and test evidence. Implemented: documented functionality with tests. Verified scoped complete: exact commit, CI, scope evidence and limitations. Developer Preview: scoped acceptance plus explicit owner release authorization and verified public documentation. Production ready: separate production acceptance, security, operational and deployment evidence plus explicit authorization; a schema check is necessary, never sufficient. Existing metadata using developer-preview is not release authorization.

Reserved URLs, proposed assets and candidate links are not verified live destinations. The initial registry records current workflow summaries, not independent security or HTTP qualification. The portal must use evidence state before linking.
