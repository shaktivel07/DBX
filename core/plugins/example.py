# Example plugin: core/plugins/example.py

class AnalyticsPlugin:
    def process_data(self, data):
        return f"Processed {len(data)} items."

def register_plugin(registry):
    registry.register("analytics", AnalyticsPlugin())
    print("Analytics plugin loaded.")
