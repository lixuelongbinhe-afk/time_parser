"""Tests for time_parser module."""

import datetime
import unittest

import time_parser


class TimeParserTest(unittest.TestCase):

  def setUp(self):
    pass

  def testTimeWithoutColon(self):
    rule = 'every fri date: 1/1/2014-10/1/2014 time 4:00 AM-7:00 PM'
    friday = datetime.datetime(2014, 1, 10)
    self.assertFalse(time_parser.IsAvailable(friday.replace(hour=3), rule))
    self.assertTrue(time_parser.IsAvailable(friday.replace(hour=4), rule))
    self.assertTrue(time_parser.IsAvailable(friday.replace(hour=19), rule))
    self.assertFalse(time_parser.IsAvailable(friday.replace(hour=20), rule))

  def testTimeKeywordRequiresWordBoundary(self):
    noon = datetime.datetime(2014, 1, 10, 12)
    self.assertTrue(time_parser.IsAvailable(noon, 'runtime 4:00 AM-7:00 AM'))

  def testIsAvailable(self):
    friday_3pm = datetime.datetime(2014, 1, 10, 15, 0)
    self.assertTrue(
        time_parser.IsAvailable(friday_3pm, 'every fri'))
    self.assertTrue(
        time_parser.IsAvailable(friday_3pm, 'every fri time: 8:00 AM-5:00 PM'))
    self.assertTrue(
        time_parser.IsAvailable(
            friday_3pm, 'every fri date: 10/1/2014 time: 8:00 AM-5:00 PM'))
    self.assertTrue(
        time_parser.IsAvailable(
            friday_3pm, 'date: 1/1/2014-15/1/2014 time: 8:00 AM-5:00 PM'))
    self.assertFalse(
        time_parser.IsAvailable(friday_3pm, 'every weekend'))
    self.assertFalse(
        time_parser.IsAvailable(friday_3pm, 'every day time: 8:00 AM-1:00 PM'))
    self.assertRaises(
        time_parser.ParseError,
        time_parser.IsAvailable, friday_3pm, 'every day time: 8:00 AM-15:00 PM')


if __name__ == '__main__':
  unittest.main()
