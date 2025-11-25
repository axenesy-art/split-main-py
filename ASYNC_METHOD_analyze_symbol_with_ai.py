    async def analyze_symbol_with_ai(self, symbol: str) -> Dict:
        """Tek bir symbol için AI analizi - FALLBACK"""
        try:
            print(f"   🔍 AI Analyzing: {symbol} (Fallback)")
            
            current_price = self.data_collector.get_current_price(symbol)
            if not current_price:
                return None
            
            order_book = self.data_collector.get_order_book(symbol)
            
            liquidation_data = {}
            try:
                detector = self.detection_engine.liquidation_detector
                liquidation_data = detector.detect_clusters(symbol, current_price)
            except Exception as e:
                liquidation_data = self.get_liquidation_data_fallback(symbol, current_price)

            historical_data = await self.feature_engineer.get_historical_data(symbol)
            if historical_data is None or historical_data.empty:
                return await self.fallback_ai_analysis(symbol, current_price, liquidation_data, order_book)
            
            technical_features = self.feature_engineer.create_technical_features(historical_data)
            if technical_features.empty:
                return await self.fallback_ai_analysis(symbol, current_price, liquidation_data, order_book)
            
            market_features = self.feature_engineer.create_market_features(
                symbol, current_price, liquidation_data, order_book
            )
            
            all_features = self.feature_engineer.prepare_all_features(technical_features, market_features)
            if all_features.empty:
                return await self.fallback_ai_analysis(symbol, current_price, liquidation_data, order_book)
            
            advanced_prediction = {}
            try:
                if hasattr(self.ml_engine, 'advanced_prediction'):
                    advanced_prediction = await self.ml_engine.advanced_prediction(
                        symbol, all_features, historical_data
                    )
                else:
                    advanced_prediction = {'error': 'Advanced prediction not available'}
            except Exception as e:
                advanced_prediction = {'error': str(e)}
            
            simple_prediction = {}
            try:
                if hasattr(self.ml_engine, 'predict'):
                    simple_prediction = await self.ml_engine.predict(all_features)
                else:
                    simple_prediction = {'error': 'Simple prediction not available'}
            except Exception as e:
                simple_prediction = {'error': str(e)}
            
            ai_result = {
                'symbol': symbol,
                'current_price': current_price,
                'advanced_prediction': advanced_prediction,
                'simple_prediction': simple_prediction,
                'liquidation_data': liquidation_data,
                'liquidation_risk': liquidation_data.get('total_risk', 0),
                'technical_features_count': len(technical_features.columns),
                'market_features_count': len(market_features),
                'timestamp': datetime.now().isoformat(),
                'success': True
            }
            
            print(f"   ✅ AI analysis completed for {symbol} (Fallback)")
            return ai_result
            
        except Exception as e:
            print(f"❌ Symbol AI analysis error for {symbol}: {e}")
            return None
