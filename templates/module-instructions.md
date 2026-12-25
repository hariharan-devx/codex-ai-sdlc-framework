# Orders module example

For changes under orders, trace the checkout handler through the domain service and outbox. Preserve currency in integer minor units. Add an idempotent replay case to the existing order tests and check the event consumer before changing payloads. Record interface changes in the module API guide.
