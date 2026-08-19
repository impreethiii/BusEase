"""
Test BusEase Streamlit App rendering and UI interactions via Streamlit AppTest framework
"""
import unittest
from streamlit.testing.v1 import AppTest


class TestStreamlitAppRender(unittest.TestCase):

    def test_app_renders_and_executes(self):
        at = AppTest.from_file("app/app.py", default_timeout=30)
        at.run()
        self.assertFalse(at.exception, f"App threw exception: {at.exception}")

        # Check title / tabs
        self.assertGreater(len(at.tabs), 0)

        # Trigger search button
        if len(at.button) > 0:
            # Click find button
            at.button[0].click().run()
            self.assertFalse(at.exception, f"App threw exception after button click: {at.exception}")


if __name__ == '__main__':
    unittest.main()
