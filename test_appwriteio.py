# test_appwriteio.py
"""
Tests for appwriteio module.
"""

import unittest
from appwriteio import appwriteio

class Testappwriteio(unittest.TestCase):
    """Test cases for appwriteio class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = appwriteio()
        self.assertIsInstance(instance, appwriteio)
        
    def test_run_method(self):
        """Test the run method."""
        instance = appwriteio()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
