    def get_liquidation_data_fallback(self, symbol: str, current_price: float) -> Dict:
        """Liquidation data fallback"""
        return {
            'risk_score': random.randint(0, 100),
            'cluster_count': random.randint(0, 5),
            'estimated_volume': random.uniform(0, 100000),
            'total_risk': random.randint(0, 100),
            'liquidation_levels': {'long': [], 'short': []}
        }
