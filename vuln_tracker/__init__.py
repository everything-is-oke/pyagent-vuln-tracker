"""Vulnerability tracking aggregator that correlates CVE data from NVD, GitHub Advisories, and OSV databases"""

from .core import VulnTracker

__all__ = ["VulnTracker"]
__version__ = "1.0.0"
