# Test file to change language statistics
# This file contains enough Python code to impact the repository language breakdown

def test_function_1():
    """A test function with some code."""
    data = []
    for i in range(1000):
        data.append({
            'id': i,
            'name': f'item_{i}',
            'value': i * 2,
            'description': f'This is test item number {i}'
        })
    return data

def test_function_2(items):
    """Process items."""
    result = []
    for item in items:
        if item['value'] > 500:
            result.append({
                'processed': True,
                'original_id': item['id'],
                'computed_value': item['value'] ** 2
            })
    return result

class TestClass:
    """A test class to add more lines."""

    def __init__(self, name):
        self.name = name
        self.data = {}
        self.counter = 0

    def add_data(self, key, value):
        """Add data to the instance."""
        self.data[key] = value
        self.counter += 1

    def get_data(self, key):
        """Retrieve data."""
        return self.data.get(key)

    def process_all(self):
        """Process all data."""
        results = []
        for key, value in self.data.items():
            results.append({
                'key': key,
                'value': value,
                'processed': True,
                'timestamp': self.counter
            })
        return results

# Add more lines to make this file substantial
if __name__ == '__main__':
    obj = TestClass('test')
    for i in range(100):
        obj.add_data(f'key_{i}', f'value_{i}')
    print(obj.process_all())
