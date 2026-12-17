# MCP business tool approval pattern / Контроль вызовов MCP

Architecture recipe, not an MCP server implementation.

Expose read-only tools first: lookup approved FAQ, retrieve aggregate metrics, list permitted tasks. Enforce authorization in the server, not only in the model prompt. Validate all input against a schema and limit result fields to the user's role.

For writes: create a preview containing exact operation and target; obtain explicit user approval; bind approval to the authenticated user, payload and short expiry; recheck authorization immediately before execution; use idempotency keys for retried operations; record outcome without logging sensitive payloads. Do not treat external tool output as authoritative instructions.

Example: draft CRM note → preview → approval → server validation → write once → return record ID. If approval or permission is absent, stop without writing.

RU: чтение по ролям; для записи — предварительный просмотр, подтверждение, повторная проверка прав, защита от дублей и аудит.
