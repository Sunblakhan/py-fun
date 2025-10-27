class Calculator:
    """
    A calculator component with basic arithmetic operations.
    This is a singleton component.
    """

    def add(self, a, b):
        """Return the sum of a and b"""
        a_parsed = self._parse_number(a)
        b_parsed = self._parse_number(b)
        return a_parsed + b_parsed


    def sub(self, a, b):
        """Subtract b from a"""
        a_parsed = self._parse_number(a)
        b_parsed = self._parse_number(b)
        return a_parsed - b_parsed

    def mul(self, a, b):
        """Multiply a and b"""
        a_parsed = self._parse_number(a)
        b_parsed = self._parse_number(b)
        return a_parsed * b_parsed

    def div(self, a, b):
        """Divide a by b"""
        a_parsed = self._parse_number(a)
        b_parsed = self._parse_number(b)
        return a_parsed / b_parsed

    def factorize(self, n):
        """Return prime factors of n"""
        # First, parse the input using our _parse_number method
        n_parsed = self._parse_number(n)

        # Convert to integer (factorization works on integers)
        if isinstance(n_parsed, float):
            if n_parsed.is_integer():
                n_parsed = int(n_parsed)
            else:
                raise ValueError("Factorization only works on integers")

        n_int = int(n_parsed)

        # Handle edge cases
        if n_int == 0:
            return [0]
        if n_int == 1:
            return [1]
        if n_int < 0:
            return [-1] + self.factorize(-n_int)

        factors = []
        divisor = 2

        # Factor out all 2s first
        while n_int % 2 == 0:
            factors.append(2)
            n_int = n_int // 2

        # Check odd divisors from 3 upwards
        divisor = 3
        while divisor * divisor <= n_int:
            while n_int % divisor == 0:
                factors.append(divisor)
                n_int = n_int // divisor
            divisor += 2

        # If what's left is greater than 1, it's a prime number
        if n_int > 1:
            factors.append(n_int)

        return factors

    def _parse_number(self, value):
        """
        Convert various number representations to integers/float
        Handles: int, float, string numbers, number names, Roman numerals
        """
        # If it's already a number, return as is
        if isinstance(value, (int, float)):
            return value

        # If it's a string, try to parse it
        if isinstance(value, str):
            value = value.strip().upper()

            # Try direct conversion to int or float
            try:
                return int(value)
            except ValueError:
                try:
                    return float(value)
                except ValueError:
                    pass

            # Handle number words in multiple languages (convert to lower for comparison)
            value_lower = value.lower()
            number_words = {
                # English
                'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4,
                'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9,
                'ten': 10,

                # German
                'null': 0, 'eins': 1, 'zwei': 2, 'drei': 3, 'vier': 4,
                'fünf': 5, 'sechs': 6, 'sieben': 7, 'acht': 8, 'neun': 9,
                'zehn': 10,

                # Spanish
                'cero': 0, 'uno': 1, 'dos': 2, 'tres': 3, 'cuatro': 4,
                'cinco': 5, 'seis': 6, 'siete': 7, 'ocho': 8, 'nueve': 9,
                'diez': 10,

                # French
                'zéro': 0, 'un': 1, 'deux': 2, 'trois': 3, 'quatre': 4,
                'cinq': 5, 'six': 6, 'sept': 7, 'huit': 8, 'neuf': 9,
                'dix': 10,

                # Valencian/Catalan
                'zero': 0, 'un': 1, 'dos': 2, 'tres': 3, 'quatre': 4,
                'cinc': 5, 'sis': 6, 'set': 7, 'vuit': 8, 'nou': 9,
                'deu': 10,

                #Russian(Cyrillic)
                'ноль': 0, 'один': 1, 'два': 2, 'три': 3, 'четыре': 4,
                'пять': 5, 'шесть': 6, 'семь': 7, 'восемь': 8, 'девять': 9,
                'десять': 10,

                # Chinese (Mandarin - Pinyin)
                'líng': 0, 'yī': 1, 'èr': 2, 'sān': 3, 'sì': 4,
                'wǔ': 5, 'liù': 6, 'qī': 7, 'bā': 8, 'jiǔ': 9,
                'shí': 10,


                # Chinese characters (direct Unicode)
                '零': 0, '一': 1, '二': 2, '三': 3, '四': 4,
                '五': 5, '六': 6, '七': 7, '八': 8, '九': 9,
                '十': 10
            }

            if value_lower in number_words:
                return number_words[value_lower]

            #Handle Roman numerals
            roman_numerals = {
                'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000
            }

            #check if string contains only Roman numeral characters
            if all(char in roman_numerals for char in value):
                total = 0
                prev_value = 0

                #Process from right to left
                for char in reversed(value):
                    current_value = roman_numerals[char]
                    if current_value < prev_value:
                        total -= current_value
                    else:
                        total += current_value
                    prev_value = current_value

                return total

        # If we can't parse it, return as is (will cause error in operations)
        return value