"""Local authorization regression fixture. Actor comes from a trusted session."""


def read_order(actor, order_id, orders):
    order = orders.get(order_id)
    if not actor or not order or actor != order["owner"]:
        return 404, {}
    return 200, {"id": order_id, "total": order["total"]}
