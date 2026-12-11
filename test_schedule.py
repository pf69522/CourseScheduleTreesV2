import unittest
from pathlib import Path

from schedule import Schedule
from search_trees import BSTMap, AVLTreeMap


class TestTrees(unittest.TestCase):
    def test_empty_height(self):
        for tree_type in (BSTMap, AVLTreeMap):
            with self.subTest(tree=tree_type.__name__):
                self.assertEqual(tree_type().height(), -1)

    def test_single_node_height(self):
        for tree_type in (BSTMap, AVLTreeMap):
            with self.subTest(tree=tree_type.__name__):
                tree = tree_type()
                tree.insert(10, "A")
                self.assertEqual(tree.height(), 0)

    def test_ordered_insertions(self):
        for tree_type, expected in ((BSTMap, 2), (AVLTreeMap, 1)):
            with self.subTest(tree=tree_type.__name__):
                tree = tree_type()

                for key in (10, 20, 30):
                    tree.insert(key, str(key))

                self.assertEqual(tree.height(), expected)

                for key in (10, 20, 30):
                    self.assertEqual(tree.search(key), str(key))

    def test_search_update_and_order(self):
        for tree_type in (BSTMap, AVLTreeMap):
            with self.subTest(tree=tree_type.__name__):
                tree = tree_type()

                for key in (20, 10, 30):
                    tree.insert(key, str(key))

                tree.insert(20, "Updated")

                self.assertEqual(tree.search(20), "Updated")
                self.assertEqual(
                    list(tree.inorder_items()),
                    [(10, "10"), (20, "Updated"), (30, "30")],
                )

    def test_missing_key(self):
        for tree_type in (BSTMap, AVLTreeMap):
            with self.subTest(tree=tree_type.__name__):
                tree = tree_type()
                tree.insert(10, "A")
                self.assertIsNone(tree.search(99))

    def test_avl_height_ignores_stored_height(self):
        tree = AVLTreeMap()

        for key in (10, 20, 30):
            tree.insert(key, str(key))

        tree._root.height = 100
        self.assertEqual(tree.height(), 1)


class TestSchedule(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        filename = Path(__file__).with_name("courses_2023.csv")
        cls.schedules = []

        for backend in ("BST", "AVL"):
            schedule = Schedule(backend)
            schedule.load_csv(filename)
            cls.schedules.append(schedule)

    def test_csv_counts(self):
        for schedule in self.schedules:
            with self.subTest(backend=schedule.backend):
                self.assertEqual(schedule.rows_read, 521)
                self.assertEqual(len(schedule.all_courses()), 509)

    def test_backend_parity_and_sorted_keys(self):
        bst, avl = self.schedules
        self.assertEqual(bst.all_courses(), avl.all_courses())

        for schedule in self.schedules:
            keys = [item.key for item in schedule.all_courses()]
            self.assertEqual(keys, sorted(set(keys)))

            for item in schedule.all_courses():
                self.assertEqual(schedule.find_exact(*item.key), item)

    def test_exact_search_and_leading_zeros(self):
        for schedule in self.schedules:
            with self.subTest(backend=schedule.backend):
                item = schedule.find_exact(" air ", " 154 ", " 01hl ")
                self.assertIsNotNone(item)
                self.assertEqual(item.key, ("AIR", "154", "01HL"))
                self.assertIsNone(
                    schedule.find_exact("ZZZ", "999", "00")
                )

    def test_partial_and_instructor_searches(self):
        for schedule in self.schedules:
            with self.subTest(backend=schedule.backend):
                courses = schedule.all_courses()

                matches = schedule.find_courses(
                    subject="csc", catalog="221"
                )
                self.assertEqual(len(matches), 3)
                self.assertEqual(
                    matches,
                    [
                        item for item in courses
                        if item.subject == "CSC" and item.catalog == "221"
                    ],
                )

                matches = schedule.find_courses(instructor="scott")
                self.assertTrue(matches)
                self.assertEqual(
                    matches,
                    [
                        item for item in courses
                        if "scott" in item.instructor.casefold()
                    ],
                )
                self.assertEqual(
                    schedule.find_courses(subject="ZZZ"), []
                )

    def test_full_csv_heights(self):
        bst, avl = self.schedules
        self.assertEqual(bst.height(), 508)
        self.assertEqual(avl.height(), 8)


if __name__ == "__main__":
    unittest.main()
