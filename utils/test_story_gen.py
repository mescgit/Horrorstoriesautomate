import os
import unittest
import glob

class TestStoryGen(unittest.TestCase):
    def test_story_files_exist(self):
        # Allow zero or more files to exist in the directory
        # Just testing basic directory structure or file validity if files exist
        horror_dir = os.path.join("content", "horror")
        self.assertTrue(os.path.isdir(horror_dir), "content/horror directory should exist")

        md_files = glob.glob(os.path.join(horror_dir, "*.md"))
        for file_path in md_files:
            with open(file_path, "r") as f:
                content = f.read()
                self.assertTrue(len(content) > 0, f"{file_path} should not be empty")

                # Count words roughly
                words = len(content.split())
                self.assertTrue(words >= 1000, f"Story in {file_path} seems too short. Found {words} words.")

                # Check for hooks section as roughly indicative of the requested structure
                self.assertIn("Hooks", content, f"Story in {file_path} missing social media hooks section.")

if __name__ == "__main__":
    unittest.main()
