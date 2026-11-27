# free signals: https://194-242-56-10.sslip.io/m/gh
import os
from smrti_quant_alerts.settings import Config

Config.PROJECT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "test_settings")
