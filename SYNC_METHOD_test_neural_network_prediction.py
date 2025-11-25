    def test_neural_network_prediction(self):
        """Neural network prediction testi"""
        try:
            if not hasattr(self, 'ml_engine') or self.ml_engine is None:
                print("❌ ML Engine not initialized")
                return None
            
            if not self.ml_engine.neural_networks:
                print("❌ Neural networks not available")
                return None
            
            # Test features oluştur (50 boyutlu)
            print("🧪 Creating test features...")
            import numpy as np
            test_features = np.random.randn(1, 50)
            
            print("🧠 Testing neural network prediction...")
            result = self.ml_engine.predict_with_neural_nets(test_features)
            
            print("="*50)
            print("🧠 NEURAL NETWORK TEST RESULT")
            print("="*50)
            
            if 'error' in result:
                print(f"❌ Error: {result['error']}")
            else:
                print(f"🎯 Prediction: {result.get('ensemble_prediction', 'N/A')}")
                print(f"📊 Confidence: {result.get('ensemble_confidence', 0):.3f}")
                print(f"🔢 Models Used: {result.get('model_count', 0)}")
                print(f"⚡ Method: {result.get('method', 'N/A')}")
                
                # Individual model results
                individual = result.get('individual_predictions', {})
                if individual:
                    print("\n📈 Individual Model Results:")
                    for model_name, model_result in individual.items():
                        if 'error' not in model_result:
                            print(f"   {model_name.upper()}: {model_result.get('direction', 'N/A')} "
                                  f"(Conf: {model_result.get('confidence', 0):.3f})")
            
            print("="*50)
            return result
            
        except Exception as e:
            print(f"❌ Neural network test error: {e}")
            return None    
