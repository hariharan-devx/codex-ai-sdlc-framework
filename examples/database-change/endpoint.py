"""Isolated REST handler contract. A production router would supply the identity."""


def post_note(actor, order_id, body, insert):
    if not actor:
        return 401, {}
    if not isinstance(body, str) or not 1 <= len(body.strip()) <= 500:
        return 400, {}
    note_id = insert(actor, order_id, body.strip())
    if note_id is None:
        return 404, {}
    return 201, {"id": note_id}
