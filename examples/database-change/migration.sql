CREATE TABLE delivery_notes (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    order_id bigint NOT NULL REFERENCES orders(id),
    body text NOT NULL CHECK (length(trim(body)) BETWEEN 1 AND 500),
    UNIQUE (order_id, body)
);
