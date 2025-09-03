from .base_agent import BaseAgent
from typing import Dict, Any


class SecurityAgent(BaseAgent):
    def __init__(self, agent_id: str, config: Dict[str, Any]):
        super().__init__(agent_id, config)
        self.ml_model = self._load_ml_model(config.get('model_path', "models/security_model.pkl"))

    def perceive(self, input_data: Dict) -> Dict[str, Any]:
        """Extract security-relevant information from logs/events"""
        return {
            'user_id': input_data.get('user_id'),
            'action': input_data.get('action'),
            'timestamp': input_data.get('timestamp'),
            "ip_address": input_data.get('timestamp',"192.168.1.100"),  # Office network
            'risk_score': self._calculate_risk_score(input_data)
        }
    
    def think(self, perception: Dict[str, Any]) -> Dict[str, Any]:
        """Decide if action is suspicious and what to do"""
        if perception['risk_score'] > 0.8:
            return {
                'action': 'block_user',
                'confidence': perception['risk_score'],
                'reason': 'High risk activity detected'
            }
        elif perception['risk_score'] > 0.5:
            return {
                'action': 'flag_for_review',
                'confidence': perception['risk_score'],
                'reason': 'Moderate risk - needs human review'
            }
        else:
            return {
                'action': 'allow',
                'confidence': 1 - perception['risk_score'],
                'reason': 'Low risk activity'
            }
    
    def act(self, decision: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the security decision"""
        if decision['action'] == 'block_user':
            # Implement user blocking logic
            self._block_user(decision['user_id'])
            return {'status': 'blocked', 'action': decision['action']}
        elif decision['action'] == 'flag_for_review':
            # Send to human review queue
            self._queue_for_review(decision)
            return {'status': 'flagged', 'action': decision['action']}
        else:
            return {'status': 'allowed', 'action': decision['action']}
    
    def _calculate_risk_score(self, data: Dict) -> float:
        # Implement your risk scoring algorithm
        # This could use ML models, rule-based systems, etc.
        features = self._extract_features(data)
        if self.ml_model:
            return self.ml_model.predict(features)
        else:
            # Fallback to rule-based scoring
            return self._rule_based_risk_score(data)
    
    def _load_ml_model(self, model_path: str):
        """Load ML model for risk assessment"""
        if model_path and model_path != "models/security_model.pkl":
            # Placeholder for ML model loading
            return None
        return None
    
    def _extract_features(self, data: Dict) -> list:
        """Extract features for ML model or rule-based scoring"""
        features = []
        if data.get('user_id'):
            features.append(1 if data['user_id'] == 'admin' else 0)
        if data.get('action'):
            features.append(1 if data['action'] in ['login', 'logout'] else 0)
        if data.get('timestamp'):
            features.append(1 if 'night' in data['timestamp'] else 0)
        return features
    
    def _rule_based_risk_score(self, data: Dict) -> float:
        """Fallback rule-based risk scoring"""
        risk_score = 0.0
    
        # Factor 1: User Behavior (30% weight)
        if data.get('user_id') == 'admin':
            risk_score += 0.1  # Admin users have higher baseline risk
        
        # Factor 2: Action Type (40% weight)
        action = data.get('action', '').lower()
        if action in ['delete', 'export', 'download']:
            risk_score += 0.3  # Destructive actions are high risk
        elif action in ['read', 'view']:
            risk_score += 0.05  # Read actions are low risk
        
        # Factor 3: Time Patterns (20% weight)
        timestamp = data.get('timestamp')
        if timestamp and self._is_off_hours(timestamp):
            risk_score += 0.2  # Off-hours activity is suspicious
        
        # Factor 4: Location/IP (10% weight)
        if data.get('ip_address') and self._is_suspicious_ip(data['ip_address']):
            risk_score += 0.1
            
        return min(risk_score, 1.0)  # Cap at 100%
    
    
    # def load_model(self, model_path: str):
    #     """Load ML model for risk assessment"""
    #     pass
    
    def setup_threat_feeds(self, threat_feeds: list):
        """Set up threat intelligence feeds"""
        pass
    
    def configure_alerting(self, alert_config: Dict):
        """Configure alerting system"""
        pass
    
    def _block_user(self, user_id: str):
        """Block user access"""
        pass
    
    def _queue_for_review(self, decision: Dict):
        """Queue decision for human review"""
        pass
    
    def _is_off_hours(self, timestamp: str) -> bool:
        """Check if timestamp is during off-hours"""
        if not timestamp:
            return False
        
        try:
            from datetime import datetime
            dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
            hour = dt.hour
            # Off-hours: 10 PM to 6 AM
            return hour >= 22 or hour <= 6
        except:
            return False
    
    def _is_suspicious_ip(self, ip_address: str) -> bool:
        """Check if IP address is suspicious"""
        if not ip_address:
            return False
        
        # Check for known malicious IP patterns
        suspicious_patterns = [
            '192.168.1.1',  # Example suspicious IP
            '10.0.0.1',     # Example suspicious IP
        ]
        
        return ip_address in suspicious_patterns