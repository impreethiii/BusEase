"""
BusEase — Unit & Integration Test Suite
========================================
Tests route calculations, timing functions, ML inference pipeline,
and domain rules across all 5 Coimbatore transit corridors.
"""

import unittest
import sys
import os

# Add app directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "app")))

from app import (
    ROUTE_OFFSETS,
    TERMINUS_DEPARTURES,
    STARTING_STOPS,
    get_stop_offset,
    get_travel_minutes,
    mins_to_hhmm,
    slot_to_minutes,
    format_slot,
    calculate_fare_and_distance,
    get_upcoming_buses,
    predict_crowd_and_seat,
)


class TestBusEaseTransitEngine(unittest.TestCase):

    def test_routes_coverage(self):
        """Verify all 5 routes exist and have stop offsets."""
        expected_routes = ["90A", "20A", "1C", "140", "74"]
        for r in expected_routes:
            self.assertIn(r, ROUTE_OFFSETS)
            self.assertGreater(len(ROUTE_OFFSETS[r]), 5)
            self.assertIn(r, TERMINUS_DEPARTURES)
            self.assertGreater(len(TERMINUS_DEPARTURES[r]), 5)

    def test_time_conversions(self):
        """Test minute to HH:MM format and slot parsing."""
        self.assertEqual(mins_to_hhmm(480), "8:00 AM")
        self.assertEqual(mins_to_hhmm(510), "8:30 AM")
        self.assertEqual(mins_to_hhmm(720), "12:00 PM")
        self.assertEqual(mins_to_hhmm(1020), "5:00 PM")
        self.assertEqual(mins_to_hhmm(0), "12:00 AM")

        self.assertEqual(slot_to_minutes("8:00-8:15"), 480)
        self.assertEqual(slot_to_minutes("17:30-17:45"), 1050)

        self.assertEqual(format_slot("8:00-8:15"), "8:00 AM – 8:15 AM")
        self.assertEqual(format_slot("17:00-17:15"), "5:00 PM – 5:15 PM")

    def test_travel_minutes_and_offsets(self):
        """Test exact minute offsets between stops."""
        # 90A: Ukkadam (0) to CIT College (16) = 16 mins
        self.assertEqual(get_stop_offset("90A", "Ukkadam"), 0)
        self.assertEqual(get_stop_offset("90A", "CIT College"), 16)
        self.assertEqual(get_travel_minutes("90A", "Ukkadam", "CIT College"), 16)

        # 20A: Gandhipuram (0) to CIT College (30) = 30 mins
        self.assertEqual(get_travel_minutes("20A", "Gandhipuram", "CIT College"), 30)

        # Non-existent stop
        self.assertIsNone(get_travel_minutes("20A", "Gandhipuram", "FakeStopXYZ"))

    def test_fare_and_distance_calculation(self):
        """Test fare and distance estimation."""
        dist, fare, co2 = calculate_fare_and_distance(30)
        self.assertGreater(dist, 5.0)
        self.assertGreaterEqual(fare, 6)
        self.assertGreater(co2, 0.0)

    def test_upcoming_buses_logic(self):
        """Test next buses schedule lookup from time window."""
        buses = get_upcoming_buses("90A", "Ukkadam", "CIT College", from_minute=480, n=3)
        self.assertGreater(len(buses), 0)
        self.assertEqual(buses[0]["route"], "90A")
        self.assertGreaterEqual(buses[0]["depart_src"], 480)
        self.assertGreater(buses[0]["arrive_dst"], buses[0]["depart_src"])

    def test_ml_prediction_pipeline(self):
        """Test crowd and seat prediction for peak and non-peak hours."""
        # Morning peak on college weekday
        crowd_peak, seat_peak = predict_crowd_and_seat(
            route="20A",
            direction="UP",
            time_slot="8:00-8:15",
            day="Monday",
            source_stop="Peelamedu",
            dest_stop="CIT College"
        )
        self.assertIn(crowd_peak, [0, 1, 2])
        self.assertIn(seat_peak, [0, 1, 2])

        # Starting terminus guaranteed seat bonus
        crowd_start, seat_start = predict_crowd_and_seat(
            route="20A",
            direction="UP",
            time_slot="8:00-8:15",
            day="Monday",
            source_stop="Gandhipuram",
            dest_stop="CIT College"
        )
        self.assertEqual(seat_start, 2)  # Starting stop guaranteed seat


if __name__ == '__main__':
    unittest.main()