# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Compatibility imports for the former HTTP client path."""

import sys

from smrti_quant_alerts.gateway import http_client

sys.modules[__name__] = http_client
