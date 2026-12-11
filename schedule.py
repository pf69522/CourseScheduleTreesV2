from schedule_item import read_courses
from search_trees import BSTMap, AVLTreeMap


class Schedule:
    def __init__(self, backend="BST"):
        self.backend = backend.upper()

        if self.backend == "BST":
            self.tree = BSTMap()
        elif self.backend == "AVL":
            self.tree = AVLTreeMap()
        else:
            raise ValueError("Backend must be BST or AVL.")

        self.rows_read = 0

    def load_csv(self, filename):
        courses, rows_read = read_courses(filename)

        for item in courses:
            self.tree.insert(item.key, item)

        self.rows_read = rows_read

    def all_courses(self):
        return [item for key, item in self.tree.inorder_items()]

    def find_exact(self, subject, catalog, section):
        key = (
            subject.strip().upper(),
            str(catalog).strip(),
            section.strip().upper(),
        )
        return self.tree.search(key)

    def find_courses(self, subject="", catalog="", instructor=""):
        subject = subject.strip().upper()
        catalog = str(catalog).strip()
        instructor = instructor.strip().casefold()

        return [
            item
            for item in self.all_courses()
            if (not subject or item.subject.upper() == subject)
            and (not catalog or item.catalog == catalog)
            and (not instructor or instructor in item.instructor.casefold())
        ]
    def height(self):
        return self.tree.height()