import os
from pathlib import Path
import tempfile
import unittest
import sqlite3
from contextlib import closing
import subprocess
import sys

# Tests always use a disposable database inside this project.
TEMP = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1])
os.environ["MYLIFE_DATABASE"] = str(Path(TEMP.name) / "test.db")
import app as project

def tearDownModule():
    with project.app.app_context():
        project.db.session.remove()
        project.db.engine.dispose()
    TEMP.cleanup()

class ApplicationTests(unittest.TestCase):
    def setUp(self):
        self.client = project.app.test_client()

    def test_wsgi_entry_point(self):
        from wsgi import application
        self.assertIs(application, project.app)
        self.assertEqual(application.test_client().get("/health").status_code, 200)
        self.assertEqual(application.test_client().get("/").status_code, 200)

    def test_pages(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        for key, _, _ in project.NAV:
            path = "/" if key == "dashboard" else "/page/" + key
            self.assertEqual(self.client.get(path).status_code, 200, key)
        for period in ("daily", "weekly", "monthly", "yearly"):
            self.assertEqual(self.client.get("/page/analytics?period=" + period).status_code, 200)

    def test_crud(self):
        for key, (_, _, fields) in project.SPECS.items():
            payload = {}
            for name, spec in fields.items():
                if name in ("title", "name"):
                    payload[name] = spec["choices"][0] if spec["choices"] else "Test record"
                elif spec["kind"] == "money":
                    payload[name] = "12.50"
            response = self.client.post("/record/" + key, data=payload)
            self.assertEqual(response.status_code, 200, (key, response.data))
            with project.app.app_context():
                ident = project.TABLES[key].query.order_by(project.TABLES[key].id.desc()).first().id
            self.assertEqual(self.client.post(f"/record/{key}/{ident}", data=payload).status_code, 200)
            self.assertEqual(self.client.post(f"/delete/{key}/{ident}").status_code, 200)

    def test_checkin_and_persistence(self):
        self.client.post("/record/habits", data={"name":"Read","kind":"Positive"})
        with project.app.app_context():
            ident = project.TABLES["habits"].query.order_by(project.TABLES["habits"].id.desc()).first().id
        self.assertEqual(self.client.post(f"/check/{ident}").status_code, 200)
        self.assertTrue(self.client.get(f"/history/{ident}").json[0]["completed"])
        with project.app.app_context():
            project.db.session.remove()
            project.db.engine.dispose()
            self.assertTrue(project.Checkin.query.filter_by(habit_id=ident).first().completed)

    def test_backup_restore(self):
        backup = self.client.get("/backup").data
        response = self.client.post("/restore", data={"backup":( __import__("io").BytesIO(backup), "backup.db")})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.get("/").status_code, 200)

    def test_validation(self):
        self.assertEqual(self.client.post("/record/tasks", data={"title":""}).status_code, 400)
        self.assertEqual(self.client.post("/record/expenses", data={"title":"Tea","amount":"NaN"}).status_code, 400)

    def test_migration_preserves_tasks(self):
        path = Path(TEMP.name) / "old-schema.db"
        with closing(sqlite3.connect(path)) as connection:
            connection.execute("CREATE TABLE schema_version (id INTEGER PRIMARY KEY, version INTEGER NOT NULL)")
            connection.execute("INSERT INTO schema_version VALUES (1, 2)")
            connection.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT)")
            connection.execute("INSERT INTO tasks VALUES (1, 'Existing task')")
            connection.commit()
        env = dict(os.environ, MYLIFE_DATABASE=str(path))
        subprocess.run([sys.executable, "-c", "import app"], cwd=Path(project.__file__).parent, env=env, check=True)
        with closing(sqlite3.connect(path)) as connection:
            self.assertEqual(connection.execute("SELECT title FROM tasks").fetchone()[0], "Existing task")
            self.assertEqual(connection.execute("SELECT version FROM schema_version").fetchone()[0], 3)

if __name__ == "__main__":
    unittest.main()

