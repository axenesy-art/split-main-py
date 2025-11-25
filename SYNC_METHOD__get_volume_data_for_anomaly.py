    def _get_volume_data_for_anomaly(self, symbol: str) -> Dict:
        """Anomaly detection için volume data al"""
        try:
            # Basit volume data simülasyonu
            return {
                'current_volume': random.uniform(1000, 100000),
                'average_volume': random.uniform(5000, 50000),
                'volume_trend': random.uniform(-0.5, 0.5),
                'volume_24h': random.uniform(10000, 1000000)
            }
        except:
            return {
                'current_volume': 10000,
                'average_volume': 50000, 
                'volume_trend': 0,
                'volume_24h': 100000
            }
