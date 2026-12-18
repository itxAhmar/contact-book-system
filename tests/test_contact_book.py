import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from database import Database
from models import Contact

class TestContactBook(unittest.TestCase):
    def setUp(self):
        self.db = Database(":memory:")

    def tearDown(self):
        self.db.close()

    def test_add_search_update_delete(self):
        self.db.add_contact("Ayesha Khan", "0300-111", "a@example.com", "Layyah")
        self.db.add_contact("Bilal Ahmad", "0321-222", "b@example.com", "Multan")
        self.assertEqual(len(self.db.get_all()), 2)
        self.assertEqual(len(self.db.search("Ayesha")), 1)
        self.assertEqual(len(self.db.search("0321")), 1)
        cid = self.db.search("Ayesha")[0][0]
        self.db.update_contact(cid, "Ayesha Khan", "0300-999", "a@example.com", "Layyah")
        self.assertEqual(self.db.search("0300-999")[0][1], "Ayesha Khan")
        self.db.delete_contact(cid)
        self.assertEqual(len(self.db.get_all()), 1)

    def test_search_is_parameterised(self):
        self.db.add_contact("Test", "123", "", "")
        # Injection attempt must be treated as a literal keyword, not SQL.
        self.assertEqual(self.db.search("' OR '1'='1"), [])
        self.assertEqual(len(self.db.get_all()), 1)

    def test_contact_validation(self):
        self.assertTrue(Contact(name="A", phone="1").is_valid())
        self.assertFalse(Contact(name="", phone="1").is_valid())
        self.assertFalse(Contact(name="A", phone=" ").is_valid())

if __name__ == "__main__":
    unittest.main()
