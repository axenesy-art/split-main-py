    def get_timeseries_sequence(self, symbol: str, length: int = 50):
        """LSTM için sequence al"""
        if symbol not in self.timeseries_buffer:
            return None
        
        buffer = self.timeseries_buffer[symbol]
        if len(buffer) < length:
            return None
        
        return buffer[-length:]
