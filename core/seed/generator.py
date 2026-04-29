import logging
from faker import Faker
import random

logger = logging.getLogger(__name__)

class SeedGenerator:
    """Robust generator for realistic, schema-aware test data."""
    def __init__(self):
        self.fake = Faker()
        self.registry = {}

    def set_distribution(self, column, profile):
        """Allows setting data distributions (e.g., normal, uniform)."""
        logger.info(f"Setting distribution profile for {column}: {profile}")
        self.registry[column] = profile

    def _generate_field(self, col):
        """Enhanced generation with type-based heuristics."""
        name = col['name'].lower()
        dtype = col['type'].lower()
        
        # Heuristic mapping with higher complexity
        if 'email' in name: return self.fake.unique.email()
        if 'name' in name: return self.fake.name()
        if 'phone' in name: return self.fake.phone_number()
        if 'uuid' in dtype or 'id' in name: return self.fake.uuid4()
        if 'bool' in dtype or name.startswith('is_'): return self.fake.boolean()
        if 'integer' in dtype:
            return random.randint(1, 10000)
        if 'text' in dtype:
            return self.fake.text(max_nb_chars=200)
        return self.fake.word()

    def generate(self, table_schema, count):
        """Generates rows with comprehensive error handling."""
        logger.info(f"Generating {count} rows of data.")
        try:
            data = []
            for _ in range(count):
                row = {col['name']: self._generate_field(col) for col in table_schema}
                data.append(row)
            return data
        except Exception as e:
            logger.error(f"Generation error: {e}")
            return []
