from typing import Dict, Any, List
from .base_agent import BaseAgent
import re
from datetime import datetime


class NetworkAgent(BaseAgent):
    def __init__(self, agent_id: str, config: Dict[str, Any]):
        super().__init__(agent_id, config)
        self.network_interfaces = []
        self.capture_config = {}
        self.baseline_traffic = {}
        self.threat_indicators = {
            'suspicious_ports': [22, 23, 135, 139, 445, 1433, 3389],
            'malicious_ips': [],
            'ddos_threshold': 1000,  # packets per second
            'data_exfiltration_threshold': 100 * 1024 * 1024  # 100MB
        }
    
    def perceive(self, input_data: Dict) -> Dict[str, Any]:
        """Extract network-relevant information from input"""
        return {
            'packet_data': input_data.get('packet_data', {}),
            'traffic_volume': input_data.get('traffic_volume', 0),
            'source_ip': input_data.get('source_ip', ''),
            'destination_ip': input_data.get('destination_ip', ''),
            'protocol': input_data.get('protocol', ''),
            'port': input_data.get('port', 0),
            'timestamp': input_data.get('timestamp', ''),
            'packet_size': input_data.get('packet_size', 0),
            'connection_count': input_data.get('connection_count', 0),
            'bandwidth_usage': input_data.get('bandwidth_usage', 0)
        }
    
    def think(self, perception: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze network data and generate insights"""
        analysis_results = {
            'threat_level': self._assess_threat_level(perception),
            'anomaly_score': self._calculate_anomaly_score(perception),
            'performance_issues': self._detect_performance_issues(perception),
            'security_concerns': self._identify_security_concerns(perception)
        }
        
        # Make decision based on analysis
        if analysis_results['threat_level'] > 0.8:
            return {
                'action': 'block_traffic',
                'confidence': analysis_results['threat_level'],
                'reason': 'High threat level detected - blocking traffic',
                'analysis': analysis_results
            }
        elif analysis_results['threat_level'] > 0.5:
            return {
                'action': 'throttle_traffic',
                'confidence': analysis_results['threat_level'],
                'reason': 'Medium threat level - throttling traffic',
                'analysis': analysis_results
            }
        elif analysis_results['anomaly_score'] > 0.7:
            return {
                'action': 'investigate',
                'confidence': analysis_results['anomaly_score'],
                'reason': 'Anomalous traffic pattern detected',
                'analysis': analysis_results
            }
        else:
            return {
                'action': 'monitor',
                'confidence': 1 - analysis_results['threat_level'],
                'reason': 'Normal network activity',
                'analysis': analysis_results
            }
    
    def act(self, decision: Dict[str, Any]) -> Any:
        """Execute the decided action"""
        action = decision['action']
        
        if action == 'block_traffic':
            return self._block_traffic(decision)
        elif action == 'throttle_traffic':
            return self._throttle_traffic(decision)
        elif action == 'investigate':
            return self._investigate_traffic(decision)
        else:
            return self._monitor_traffic(decision)
    
    def _assess_threat_level(self, perception: Dict[str, Any]) -> float:
        """Assess overall threat level from network data"""
        threat_score = 0.0
        
        # Check for suspicious ports
        port = perception.get('port', 0)
        if port in self.threat_indicators['suspicious_ports']:
            threat_score += 0.3
        
        # Check for known malicious IPs
        source_ip = perception.get('source_ip', '')
        if source_ip in self.threat_indicators['malicious_ips']:
            threat_score += 0.4
        
        # Check for DDoS patterns
        if perception.get('traffic_volume', 0) > self.threat_indicators['ddos_threshold']:
            threat_score += 0.3
        
        # Check for data exfiltration
        if perception.get('bandwidth_usage', 0) > self.threat_indicators['data_exfiltration_threshold']:
            threat_score += 0.2
        
        return min(threat_score, 1.0)
    
    def _calculate_anomaly_score(self, perception: Dict[str, Any]) -> float:
        """Calculate anomaly score based on traffic patterns"""
        anomaly_score = 0.0
        
        # Check for unusual traffic volume
        current_volume = perception.get('traffic_volume', 0)
        baseline_volume = self.baseline_traffic.get('avg_volume', 0)
        
        if baseline_volume > 0:
            volume_ratio = current_volume / baseline_volume
            if volume_ratio > 3.0:  # 3x normal volume
                anomaly_score += 0.4
            elif volume_ratio > 2.0:  # 2x normal volume
                anomaly_score += 0.2
        
        # Check for unusual connection patterns
        connection_count = perception.get('connection_count', 0)
        baseline_connections = self.baseline_traffic.get('avg_connections', 0)
        
        if baseline_connections > 0:
            connection_ratio = connection_count / baseline_connections
            if connection_ratio > 5.0:  # 5x normal connections
                anomaly_score += 0.3
        
        # Check for off-hours activity
        timestamp = perception.get('timestamp', '')
        if self._is_off_hours(timestamp):
            anomaly_score += 0.1
        
        return min(anomaly_score, 1.0)
    
    def _detect_performance_issues(self, perception: Dict[str, Any]) -> List[str]:
        """Detect network performance issues"""
        issues = []
        
        # Check bandwidth usage
        bandwidth_usage = perception.get('bandwidth_usage', 0)
        if bandwidth_usage > 0.8:  # 80% bandwidth usage
            issues.append("High bandwidth utilization detected")
        
        # Check packet size anomalies
        packet_size = perception.get('packet_size', 0)
        if packet_size > 1500:  # Jumbo frames or oversized packets
            issues.append("Oversized packets detected")
        
        # Check for protocol issues
        protocol = perception.get('protocol', '').upper()
        if protocol in ['ICMP'] and perception.get('traffic_volume', 0) > 100:
            issues.append("Excessive ICMP traffic detected")
        
        return issues
    
    def _identify_security_concerns(self, perception: Dict[str, Any]) -> List[str]:
        """Identify security concerns from network data"""
        concerns = []
        
        # Check for port scanning
        if self._is_port_scanning(perception):
            concerns.append("Port scanning activity detected")
        
        # Check for suspicious protocols
        protocol = perception.get('protocol', '').upper()
        if protocol in ['TELNET', 'FTP']:
            concerns.append(f"Insecure protocol {protocol} detected")
        
        # Check for geographic anomalies
        source_ip = perception.get('source_ip', '')
        if self._is_foreign_traffic(source_ip):
            concerns.append("Traffic from foreign IP detected")
        
        return concerns
    
    def _is_off_hours(self, timestamp: str) -> bool:
        """Check if timestamp is during off-hours"""
        if not timestamp:
            return False
        
        try:
            dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
            hour = dt.hour
            # Off-hours: 10 PM to 6 AM
            return hour >= 22 or hour <= 6
        except:
            return False
    
    def _is_port_scanning(self, perception: Dict[str, Any]) -> bool:
        """Detect potential port scanning activity"""
        # Simple heuristic: multiple connections to different ports
        connection_count = perception.get('connection_count', 0)
        return connection_count > 10  # More than 10 connections might indicate scanning
    
    def _is_foreign_traffic(self, ip_address: str) -> bool:
        """Check if IP address is from foreign country"""
        # Simple heuristic: check for non-private IP ranges
        if not ip_address:
            return False
        
        # Private IP ranges
        private_ranges = [
            (10, 0, 0, 0, 10, 255, 255, 255),
            (172, 16, 0, 0, 172, 31, 255, 255),
            (192, 168, 0, 0, 192, 168, 255, 255)
        ]
        
        try:
            ip_parts = [int(x) for x in ip_address.split('.')]
            for start1, start2, start3, start4, end1, end2, end3, end4 in private_ranges:
                if (start1, start2, start3, start4) <= tuple(ip_parts) <= (end1, end2, end3, end4):
                    return False
            return True
        except:
            return False
    
    def _block_traffic(self, decision: Dict[str, Any]) -> Dict[str, Any]:
        """Block suspicious traffic"""
        return {
            'action': 'blocked',
            'status': 'success',
            'message': 'Traffic blocked due to high threat level',
            'confidence': decision['confidence']
        }
    
    def _throttle_traffic(self, decision: Dict[str, Any]) -> Dict[str, Any]:
        """Throttle suspicious traffic"""
        return {
            'action': 'throttled',
            'status': 'success',
            'message': 'Traffic throttled due to medium threat level',
            'confidence': decision['confidence']
        }
    
    def _investigate_traffic(self, decision: Dict[str, Any]) -> Dict[str, Any]:
        """Investigate anomalous traffic"""
        return {
            'action': 'investigating',
            'status': 'success',
            'message': 'Traffic flagged for investigation',
            'confidence': decision['confidence']
        }
    
    def _monitor_traffic(self, decision: Dict[str, Any]) -> Dict[str, Any]:
        """Continue monitoring normal traffic"""
        return {
            'action': 'monitoring',
            'status': 'success',
            'message': 'Traffic appears normal, continuing monitoring',
            'confidence': decision['confidence']
        }
    
    def setup_network_monitoring(self, network_interfaces: list):
        """Set up network monitoring"""
        self.network_interfaces = network_interfaces
        # Initialize baseline traffic patterns
        self.baseline_traffic = {
            'avg_volume': 1000,  # packets per minute
            'avg_connections': 50,  # concurrent connections
            'peak_hours': [9, 10, 11, 14, 15, 16]  # business hours
        }
    
    def configure_packet_capture(self, capture_config: Dict):
        """Configure packet capture"""
        self.capture_config = capture_config
        # Set up packet capture filters and rules
        pass
    
    def add_threat_indicator(self, indicator_type: str, value: Any):
        """Add new threat indicators"""
        if indicator_type == 'malicious_ip':
            self.threat_indicators['malicious_ips'].append(value)
        elif indicator_type == 'suspicious_port':
            self.threat_indicators['suspicious_ports'].append(value)
    
    def update_baseline(self, traffic_data: Dict[str, Any]):
        """Update baseline traffic patterns"""
        self.baseline_traffic.update(traffic_data)
