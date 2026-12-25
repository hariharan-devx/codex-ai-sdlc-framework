"""Behavioral fixtures. PostgreSQL is optional and always isolated."""
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import tempfile
import unittest

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def fixture(path, name):
    return runpy.run_path(str(EXAMPLES / path))[name]


class Scenarios(unittest.TestCase):
    def test_checkout(self):
        shipping = fixture("feature-development/checkout.py", "shipping")
        self.assertEqual(shipping(105000, 5000), 0)
        self.assertEqual(shipping(105000, 5001), 5000)
        self.assertEqual(shipping(105001, 5000), 0)
        with self.assertRaises(ValueError):
            shipping(1000, 1001)

    def test_booking_legacy_control(self):
        def legacy(start, end):
            return not (start <= 12 and end >= 10)

        available = fixture("bug-fix/availability.py", "available")
        for start, end in [(11, 14), (7, 9), (9, 13)]:
            self.assertEqual(legacy(start, end), available(start, end, [(10, 12)]))
        self.assertFalse(legacy(12, 14))
        self.assertTrue(available(12, 14, [(10, 12)]))

    def test_booking(self):
        available = fixture("bug-fix/availability.py", "available")
        calendar = [(10, 12)]
        self.assertTrue(available(12, 14, calendar))
        self.assertTrue(available(8, 10, calendar))
        self.assertFalse(available(11, 14, calendar))
        self.assertFalse(available(9, 13, calendar))
        with self.assertRaises(ValueError):
            available(12, 12, calendar)

    def test_order_isolation(self):
        read = fixture("security-review/orders.py", "read_order")
        orders = {17: {"owner": "buyer-a", "total": 42}}
        self.assertEqual(read("buyer-a", 17, orders), (200, {"id": 17, "total": 42}))
        self.assertEqual(read("buyer-b", 17, orders), (404, {}))
        self.assertEqual(read("buyer-b", 17, orders), read("buyer-b", 19, orders))
        self.assertEqual(read(None, 17, orders), (404, {}))

    def test_note_contract(self):
        post = fixture("database-change/endpoint.py", "post_note")
        self.assertEqual(post(None, 3, "fragile", None)[0], 401)
        for value in (" ", None, "x" * 501):
            self.assertEqual(post("a", 3, value, None)[0], 400)
        self.assertEqual(post("b", 3, "fragile", lambda *_: None)[0], 404)
        self.assertEqual(post("a", 3, "fragile", lambda *_: 7), (201, {"id": 7}))

    def test_postgres_migration_and_handler(self):
        if not shutil.which("pg_config") or getattr(os, "geteuid", lambda: 0)() == 0:
            self.skipTest("Needs local PostgreSQL server binaries and non-root user")
        binaries = Path(subprocess.check_output(["pg_config", "--bindir"], text=True).strip())
        if not all((binaries / tool).is_file() for tool in ("pg_ctl", "initdb", "psql")):
            self.skipTest("PostgreSQL server not installed")
        with tempfile.TemporaryDirectory() as directory:
            # Discard inherited PG settings. Listen only on the private Unix socket.
            def run(tool, *args, sql=None, expected=0):
                proc = subprocess.run([binaries / tool, *args], text=True, capture_output=True,
                                      input=sql, cwd=directory, env={"PATH": os.environ["PATH"],
                                      "HOME": directory, "LC_ALL": "C"}, timeout=45)
                self.assertEqual(proc.returncode, expected, proc.stderr)
                return proc.stdout.strip()

            def query(sql, *args, expected=0):
                return run("psql", "-XqAt", "-h", directory, "-d", "postgres", "-v", "ON_ERROR_STOP=1",
                           *args, "-f", "-", sql=sql, expected=expected)

            run("initdb", "-D", "data", "--auth-local=peer", "--auth-host=reject", "--no-sync")
            run("pg_ctl", "-D", "data", "-l", "server.log", "-o", "-h '' -k ..", "-w", "start")
            try:
                query("CREATE TABLE orders(id bigint PRIMARY KEY, owner_id text NOT NULL); "
                      "INSERT INTO orders VALUES(3, 'a');")
                query((EXAMPLES / "database-change/migration.sql").read_text())

                def insert(actor, order, body):
                    row = query("""INSERT INTO delivery_notes(order_id, body)
                                      SELECT id, :'body' FROM orders
                                      WHERE id=:'order' AND owner_id=:'actor'
                                      ON CONFLICT(order_id, body) DO UPDATE SET body=EXCLUDED.body
                                      RETURNING id;""", "-v", f"actor={actor}", "-v", f"order={order}",
                                "-v", f"body={body}")
                    return int(row) if row else None

                post = fixture("database-change/endpoint.py", "post_note")
                self.assertEqual(post("b", 3, "fragile", insert), (404, {}))
                self.assertEqual(post("a", 3, "fragile", insert), (201, {"id": 1}))
                self.assertEqual(post("a", 3, "fragile", insert), (201, {"id": 1}))
                self.assertEqual(query("SELECT count(*) FROM delivery_notes;"), "1")
                query("INSERT INTO delivery_notes(order_id, body) VALUES(99,'x');", expected=3)
                query("INSERT INTO delivery_notes(order_id, body) VALUES(3,' ');", expected=3)
                query("BEGIN; DELETE FROM delivery_notes; ROLLBACK;")
                self.assertEqual(query("SELECT body FROM delivery_notes;"), "fragile")
            finally:
                run("pg_ctl", "-D", "data", "-m", "fast", "-w", "stop")
