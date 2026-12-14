# test_nfthashkit.py
"""
Tests for NFTHashKit module.
"""

import unittest
from nfthashkit import NFTHashKit

class TestNFTHashKit(unittest.TestCase):
    """Test cases for NFTHashKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NFTHashKit()
        self.assertIsInstance(instance, NFTHashKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NFTHashKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
