import unittest
from credit_card_validator import credit_card_validator


class TestCreditCardValidator(unittest.TestCase):
    
    # ------------------------ VISA TESTS ------------------------ #
    
    def test_visa_valid_16_digit(self):
        """Verifies a valid 16-digit Visa card number
        Selected using partition testing - valid length, valid prefix, valid check digit"""
        # Valid Visa: starts with 4, length 16, valid Luhn
        self.assertTrue(credit_card_validator("4532015112830366"))
    
    def test_visa_invalid_length_15(self):
        """Verifies Visa with 15 digits returns False
        Selected using boundary testing - one less than valid length"""
        # Visa should be 16 digits, 15 is invalid
        self.assertFalse(credit_card_validator("453201511283036"))
    
    def test_visa_invalid_length_17(self):
        """Verifies Visa with 17 digits returns False
        Selected using boundary testing - one more than valid length"""
        # Visa should be 16 digits, 17 is invalid
        self.assertFalse(credit_card_validator("45320151128303662"))
    
    def test_visa_wrong_prefix(self):
        """Verifies card starting with 3 but length 16 returns False
        Selected using error guessing - common mistake might accept 34/37 with 16 digits"""
        # Looks like Amex prefix but Visa length
        self.assertFalse(credit_card_validator("3432015112830366"))
    
    def test_visa_invalid_check_digit(self):
        """Verifies Visa with valid prefix/length but invalid check digit returns False
        Selected using partition testing - valid prefix/length, invalid checksum"""
        # Valid Visa except last digit changed from 6 to 7 to break Luhn
        self.assertFalse(credit_card_validator("4532015112830367"))
    
    # ------------------------ AMERICAN EXPRESS TESTS ------------------------ #
    
    def test_amex_34_valid(self):
        """Verifies a valid 15-digit Amex starting with 34
        Selected using partition testing - valid prefix 34, length 15, valid Luhn"""
        # Valid Amex starting with 34
        self.assertTrue(credit_card_validator("342123456789012"))
    
    def test_amex_37_valid(self):
        """Verifies a valid 15-digit Amex starting with 37
        Selected using partition testing - valid prefix 37, length 15, valid Luhn"""
        # Valid Amex starting with 37
        self.assertTrue(credit_card_validator("372123456789012"))
    
    def test_amex_34_invalid_length_16(self):
        """Verifies Amex 34 with 16 digits returns False
        Selected using boundary testing - one more than valid length"""
        # Amex should be 15 digits
        self.assertFalse(credit_card_validator("3421234567890123"))
    
    def test_amex_37_invalid_length_14(self):
        """Verifies Amex 37 with 14 digits returns False
        Selected using boundary testing - one less than valid length"""
        # Amex should be 15 digits
        self.assertFalse(credit_card_validator("37212345678901"))
    
    def test_amex_invalid_prefix_35(self):
        """Verifies Amex with prefix 35 returns False
        Selected using boundary testing - between valid prefixes 34 and 37"""
        # 35 is not a valid Amex prefix
        self.assertFalse(credit_card_validator("352123456789012"))
    
    def test_amex_invalid_check_digit(self):
        """Verifies Amex with valid prefix/length but invalid check digit returns False
        Selected using partition testing - valid prefix/length, invalid checksum"""
        # Valid Amex except last digit changed to break Luhn
        self.assertFalse(credit_card_validator("342123456789013"))
    
    # ------------------------ MASTERCARD TESTS (51-55 range) ------------------------ #
    
    def test_mc_51_valid(self):
        """Verifies valid MasterCard starting with 51
        Selected using boundary testing - lower bound of first range"""
        # Valid MC starting with 51
        self.assertTrue(credit_card_validator("5112345678901234"))
    
    def test_mc_55_valid(self):
        """Verifies valid MasterCard starting with 55
        Selected using boundary testing - upper bound of first range"""
        # Valid MC starting with 55
        self.assertTrue(credit_card_validator("5512345678901234"))
    
    def test_mc_50_invalid(self):
        """Verifies MasterCard starting with 50 returns False
        Selected using boundary testing - just below valid range"""
        # 50 is below valid range 51-55
        self.assertFalse(credit_card_validator("5012345678901234"))
    
    def test_mc_56_invalid(self):
        """Verifies MasterCard starting with 56 returns False
        Selected using boundary testing - just above valid range"""
        # 56 is above valid range 51-55
        self.assertFalse(credit_card_validator("5612345678901234"))
    
    def test_mc_54_valid_midrange(self):
        """Verifies valid MasterCard starting with 54
        Selected using partition testing - middle of first range"""
        # Valid MC starting with 54
        self.assertTrue(credit_card_validator("5412345678901234"))
    
    def test_mc_51_invalid_length_15(self):
        """Verifies MC starting with 51 but 15 digits returns False
        Selected using boundary testing - valid prefix, invalid length"""
        # MC should be 16 digits
        self.assertFalse(credit_card_validator("511234567890123"))
    
    def test_mc_51_invalid_check_digit(self):
        """Verifies MC with valid prefix/length but invalid check digit returns False
        Selected using partition testing - valid prefix/length, invalid checksum"""
        # Valid MC except last digit changed to break Luhn
        self.assertFalse(credit_card_validator("5112345678901235"))
    
    # ------------------------ MASTERCARD TESTS (2221-2720 range) ------------------------ #
    
    def test_mc_2221_valid(self):
        """Verifies valid MasterCard starting with 2221
        Selected using boundary testing - lower bound of second range"""
        # Valid MC starting with 2221
        self.assertTrue(credit_card_validator("2221123456789012"))
    
    def test_mc_2720_valid(self):
        """Verifies valid MasterCard starting with 2720
        Selected using boundary testing - upper bound of second range"""
        # Valid MC starting with 2720
        self.assertTrue(credit_card_validator("2720123456789012"))
    
    def test_mc_2220_invalid(self):
        """Verifies MasterCard starting with 2220 returns False
        Selected using boundary testing - just below valid range"""
        # 2220 is below valid range 2221-2720
        self.assertFalse(credit_card_validator("2220123456789012"))
    
    def test_mc_2721_invalid(self):
        """Verifies MasterCard starting with 2721 returns False
        Selected using boundary testing - just above valid range"""
        # 2721 is above valid range 2221-2720
        self.assertFalse(credit_card_validator("2721123456789012"))
    
    def test_mc_2500_valid_midrange(self):
        """Verifies valid MasterCard starting with 2500
        Selected using partition testing - middle of second range"""
        # Valid MC starting with 2500
        self.assertTrue(credit_card_validator("2500123456789012"))
    
    def test_mc_2221_invalid_length_15(self):
        """Verifies MC starting with 2221 but 15 digits returns False
        Selected using boundary testing - valid prefix, invalid length"""
        # MC should be 16 digits
        self.assertFalse(credit_card_validator("222112345678901"))
    
    def test_mc_2221_invalid_check_digit(self):
        """Verifies MC with valid prefix/length but invalid check digit returns False
        Selected using partition testing - valid prefix/length, invalid checksum"""
        # Valid MC except last digit changed to break Luhn
        self.assertFalse(credit_card_validator("2221123456789013"))
    
    # ------------------------ EDGE CASES AND ERROR GUESSING ------------------------ #
    
    def test_empty_string(self):
        """Verifies empty string returns False
        Selected using error guessing - common edge case"""
        self.assertFalse(credit_card_validator(""))
    
    def test_too_short_9_digits(self):
        """Verifies 9-digit card returns False
        Selected using boundary testing - below minimum length for any card type"""
        # Minimum length is 10 digits per spec
        self.assertFalse(credit_card_validator("123456789"))
    
    def test_too_long_20_digits(self):
        """Verifies 20-digit card returns False
        Selected using boundary testing - above maximum length for any card type"""
        # Maximum length is 19 digits per spec
        self.assertFalse(credit_card_validator("12345678901234567890"))
    
    def test_visa_prefix_with_mc_length_but_wrong_prefix(self):
        """Verifies card starting with 4 but using MC prefix length returns False
        Selected using error guessing - might incorrectly accept 4 with wrong second digit"""
        # Starts with 4 (Visa) but second digit makes it look like invalid MC range
        self.assertFalse(credit_card_validator("4012345678901234"))
    
    def test_mc_prefix_51_with_invalid_third_digit(self):
        """Verifies card starting with 51 but invalid third digit returns False
        Selected using error guessing - might incorrectly check only first 2 digits"""
        # Starts with 51 but 519 is not a valid prefix
        self.assertFalse(credit_card_validator("5191234567890123"))
    
    def test_valid_prefix_wrong_length_for_type(self):
        """Verifies Amex prefix with Visa length returns False
        Selected using error guessing - common implementation mistake"""
        # Amex prefix but 16 digits (Visa length)
        self.assertFalse(credit_card_validator("3412345678901234"))
    
    def test_visa_with_leading_zeros(self):
        """Verifies Visa with leading zeros returns False
        Selected using error guessing - might not handle leading zeros correctly"""
        # Valid length, valid check digit, but starts with 0
        self.assertFalse(credit_card_validator("0532015112830366"))
    
    def test_all_zeros(self):
        """Verifies card with all zeros returns False
        Selected using error guessing - extreme edge case"""
        self.assertFalse(credit_card_validator("0000000000000000"))
    
    def test_mc_between_ranges_invalid(self):
        """Verifies MC prefix between valid ranges returns False
        Selected using partition testing - between 55 and 2221"""
        # 60 is between MC ranges 51-55 and 2221-2720
        self.assertFalse(credit_card_validator("6012345678901234"))
    
    def test_amex_prefix_with_extra_digits(self):
        """Verifies Amex prefix 34 with extra digits making invalid prefix returns False
        Selected using error guessing - might only check first 2 digits"""
        # Starts with 34 but third digit makes it invalid
        self.assertFalse(credit_card_validator("348123456789012"))


if __name__ == '__main__':
    unittest.main()