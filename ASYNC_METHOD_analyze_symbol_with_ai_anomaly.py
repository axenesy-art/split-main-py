    async def analyze_symbol_with_ai_anomaly(self, symbol: str) -> Dict:
        """Tek bir symbol için AI analizi - ANOMALY DETECTION ENTEGRE - DÜZELTİLMİŞ"""
        try:
            print(f"   🔍 AI Analyzing: {symbol} (Anomaly Detection)")
            
            # 1. ÖNCE VERİLERİ AL - değişkenleri TANIMLA
            current_price = self.data_collector.get_current_price(symbol)
            if not current_price:
                print(f"   ❌ No price data for {symbol}")
                return None
            
            order_book = self.data_collector.get_order_book(symbol)
            if not order_book:
                print(f"   ❌ No order book for {symbol}")
                return None
            
            # 2. Liquidation data al
            liquidation_data = {}
            try:
                detector = self.detection_engine.liquidation_detector
                liquidation_data = detector.detect_clusters(symbol, current_price)
                print(f"   ✅ Liquidation data: detect_clusters() used")
                
            except Exception as e:
                print(f"   ❌ detect_clusters failed for {symbol}: {e}")
                liquidation_data = self.get_liquidation_data_fallback(symbol, current_price)
            
            # 3. TAHMİN YAP - değişkenleri TANIMLA
            try:
                # 🎯 predict_with_anomaly_detection kullan (4 değer)
                symbol_result, direction, confidence, risk_level = self.ml_engine.predict_with_anomaly_detection(
                    symbol, current_price, order_book, liquidation_data
                )
                
                # 🎯 ANOMALY HESAPLA
                liquidation_risk = liquidation_data.get('total_risk', 0) if liquidation_data else 0
                has_anomaly = liquidation_risk > 70 or confidence > 0.7
                anomaly_status = "🚨 ANOMALY" if has_anomaly else "✅ NORMAL"
                anomaly_score = min(1.0, (liquidation_risk / 100.0) * 0.5 + confidence * 0.5)

                # 🎯 BASİT FEATURES OLUŞTUR (training için)
                features = {
                    'current_price': current_price,
                    'liquidation_risk': liquidation_data.get('total_risk', 0) if liquidation_data else 0,
                    'order_book_imbalance': self._calculate_orderbook_imbalance(order_book),
                    'volatility_5m': 0.02,  # Varsayılan
                    'has_volume_anomaly': 0.0,
                    'has_price_anomaly': 0.0,
                    'spread': abs(order_book['asks'][0][0] - order_book['bids'][0][0]) if order_book and 'asks' in order_book and 'bids' in order_book else 0.0,
                    'volume_change': 0.0,
                    'price_change_1h': 0.0
                }
                
                
                
                # 🆕 TRAINING DATA TOPLAMA - ARTIK TÜM DEĞİŞKENLER TANIMLI!
                training_sample = {
                    'symbol': symbol,
                    'features': features,  # ✅ ARTIK TANIMLI!
                    'label': 1 if direction == 'UP' else 0,  # ✅ direction tanımlı
                    'timestamp': datetime.now().isoformat(),
                    'price': current_price,  # ✅ current_price tanımlı
                    'confidence': confidence,
                    'prediction': direction
                }
                
                # Buffer'a ekle (max 50)
                if hasattr(self, 'training_buffer'):
                    if len(self.training_buffer) >= getattr(self, 'max_buffer_size', 50):
                        self.training_buffer.pop(0)
                    self.training_buffer.append(training_sample)
                    print(f"   📊 Training buffer: {len(self.training_buffer)} samples")
                
                ai_result = {
                    'symbol': symbol_result,
                    'current_price': current_price,
                    'prediction': direction,
                    'confidence': confidence,
                    'risk_level': risk_level,
                    'anomaly_status': anomaly_status,
                    'anomaly_score': anomaly_score,
                    'has_volume_anomaly': 1.0 if has_anomaly else 0.0,
                    'has_price_anomaly': 1.0 if has_anomaly else 0.0,
                    'liquidation_risk': liquidation_risk,
                    'features_count': len(features),
                    'timestamp': datetime.now().isoformat(),
                    'success': True
                }
                
                print(f"   {anomaly_status} AI analysis completed for {symbol} (Confidence: {confidence:.3f}, Risk: {risk_level})")
                return ai_result
                
            except Exception as e:
                print(f"   ❌ Anomaly integrated prediction failed: {e}")
                # Fallback: eski analiz
                return await self.analyze_symbol_with_ai(symbol)
                    
        except Exception as e:
            print(f"❌ Symbol AI analysis error for {symbol}: {e}")
            return None
