    async def fallback_ai_analysis(self, symbol: str, current_price: float, 
                                liquidation_data: dict, order_book: dict):
        """Fallback AI analizi"""
        try:
            print(f"   🔧 Using fallback analysis for {symbol}")
            
            liquidation_risk = liquidation_data.get('total_risk', 0)
            
            imbalance = 0
            if order_book and 'bids' in order_book and 'asks' in order_book:
                bids = order_book['bids'][:5]
                asks = order_book['asks'][:5]
                if bids and asks:
                    total_bid = sum(bid[1] for bid in bids)
                    total_ask = sum(ask[1] for ask in asks)
                    imbalance = (total_bid - total_ask) / (total_bid + total_ask) if (total_bid + total_ask) > 0 else 0
            
            if liquidation_risk > 70 and imbalance < -0.1:
                confidence = 0.65
                prediction = 'DOWN'
            elif liquidation_risk < 30 and imbalance > 0.1:
                confidence = 0.60
                prediction = 'UP'
            else:
                confidence = 0.55
                prediction = 'UP' if imbalance > 0 else 'DOWN'
            
            fallback_prediction = {
                'prediction': prediction,
                'confidence': confidence,
                'method': 'fallback_rules',
                'liquidation_risk': liquidation_risk,
                'orderbook_imbalance': imbalance
            }
            
            return {
                'symbol': symbol,
                'current_price': current_price,
                'simple_prediction': fallback_prediction,
                'advanced_prediction': {'error': 'fallback_used'},
                'liquidation_risk': liquidation_risk,
                'technical_features_count': 0,
                'market_features_count': 2,
                'timestamp': datetime.now().isoformat(),
                'success': True
            }
            
        except Exception as e:
            print(f"❌ Fallback analysis error for {symbol}: {e}")
            return None
