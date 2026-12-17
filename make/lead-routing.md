# Lead routing in Make / Маршрутизация заявок

Manual setup recipe (not an exported blueprint).

1. Create a scenario with a Custom webhook and test synthetic input: `{"lead_id":"demo-001","source":"website","category":"sales","consent":true}`.
2. Use filters to reject missing lead_id and invalid categories. Allow only sales/support/other.
3. Use a data store keyed by lead_id to suppress duplicates; configure serialized processing or an atomic uniqueness mechanism.
4. Route sales to an approved CRM pipeline, support to a ticket queue, and unknown categories to human review. Configure credentials privately.
5. Log lead_id, status and timestamp, not message content or secrets. Enable error handling and review failures.
6. Test valid, duplicate, missing ID and failed CRM cases before production. Do not send outbound marketing without a suitable lawful basis and required consent.

RU: вебхук → валидация → дедупликация → маршрутизация → CRM/поддержка → журнал ошибок. Перед запуском проверьте права доступа и тестовые заявки.
