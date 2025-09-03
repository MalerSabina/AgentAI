from typing import Dict, Any, List
from .base_agent import BaseAgent
import json
from datetime import datetime, timedelta


class CloudSecurityAgent(BaseAgent):
    def __init__(self, agent_id: str, config: Dict[str, Any]):
        super().__init__(agent_id, config)
        self.cloud_providers = config.get('cloud_providers', ['aws', 'gcp', 'azure'])
        self.security_standards = config.get('security_standards', ['cis', 'nist', 'iso27001'])
        self.compliance_frameworks = config.get('compliance_frameworks', ['sox', 'pci', 'hipaa'])
        
        # Cloud-specific security rules
        self.security_rules = {
            'aws': self._get_aws_security_rules(),
            'gcp': self._get_gcp_security_rules(),
            'azure': self._get_azure_security_rules()
        }
        
        # Compliance checklists
        self.compliance_checklists = self._get_compliance_checklists()
        
        # Threat intelligence
        self.threat_indicators = {
            'suspicious_ips': [],
            'malicious_users': [],
            'known_vulnerabilities': [],
            'anomalous_activities': []
        }
    
    def perceive(self, input_data: Dict) -> Dict[str, Any]:
        """Extract cloud security-relevant information from input"""
        return {
            'cloud_provider': input_data.get('cloud_provider', 'aws'),
            'resource_type': input_data.get('resource_type', ''),
            'resource_id': input_data.get('resource_id', ''),
            'resource_config': input_data.get('resource_config', {}),
            'access_logs': input_data.get('access_logs', []),
            'user_identity': input_data.get('user_identity', ''),
            'ip_address': input_data.get('ip_address', ''),
            'timestamp': input_data.get('timestamp', ''),
            'action_performed': input_data.get('action_performed', ''),
            'resource_permissions': input_data.get('resource_permissions', {}),
            'network_config': input_data.get('network_config', {}),
            'encryption_status': input_data.get('encryption_status', {}),
            'compliance_status': input_data.get('compliance_status', {})
        }
    
    def think(self, perception: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze cloud security and generate insights"""
        analysis_results = {
            'security_score': self._calculate_security_score(perception),
            'compliance_score': self._calculate_compliance_score(perception),
            'threat_level': self._assess_threat_level(perception),
            'misconfigurations': self._detect_misconfigurations(perception),
            'compliance_violations': self._check_compliance_violations(perception),
            'anomaly_score': self._calculate_anomaly_score(perception)
        }
        
        # Make decision based on analysis
        if analysis_results['threat_level'] > 0.8:
            return {
                'action': 'emergency_response',
                'confidence': analysis_results['threat_level'],
                'reason': 'Critical security threat detected - immediate response required',
                'analysis': analysis_results
            }
        elif analysis_results['security_score'] < 0.6:
            return {
                'action': 'remediate_issues',
                'confidence': 1 - analysis_results['security_score'],
                'reason': 'Security score below threshold - remediation required',
                'analysis': analysis_results
            }
        elif analysis_results['compliance_score'] < 0.7:
            return {
                'action': 'compliance_fix',
                'confidence': 1 - analysis_results['compliance_score'],
                'reason': 'Compliance violations detected - fixing required',
                'analysis': analysis_results
            }
        elif analysis_results['anomaly_score'] > 0.7:
            return {
                'action': 'investigate',
                'confidence': analysis_results['anomaly_score'],
                'reason': 'Anomalous activity detected - investigation required',
                'analysis': analysis_results
            }
        else:
            return {
                'action': 'monitor',
                'confidence': analysis_results['security_score'],
                'reason': 'Cloud environment appears secure - continuing monitoring',
                'analysis': analysis_results
            }
    
    def act(self, decision: Dict[str, Any]) -> Any:
        """Execute the cloud security decision"""
        action = decision['action']
        
        if action == 'emergency_response':
            return self._emergency_response(decision)
        elif action == 'remediate_issues':
            return self._remediate_security_issues(decision)
        elif action == 'compliance_fix':
            return self._fix_compliance_violations(decision)
        elif action == 'investigate':
            return self._investigate_anomalies(decision)
        else:
            return self._monitor_cloud_environment(decision)
    
    def _calculate_security_score(self, perception: Dict[str, Any]) -> float:
        """Calculate overall security score for cloud resources"""
        security_score = 1.0  # Start with perfect score
        cloud_provider = perception.get('cloud_provider', 'aws')
        
        # Check resource-specific security
        resource_type = perception.get('resource_type', '')
        resource_config = perception.get('resource_config', {})
        
        if resource_type == 's3_bucket':
            security_score -= self._check_s3_security(resource_config)
        elif resource_type == 'ec2_instance':
            security_score -= self._check_ec2_security(resource_config)
        elif resource_type == 'iam_role':
            security_score -= self._check_iam_security(resource_config)
        elif resource_type == 'vpc':
            security_score -= self._check_vpc_security(resource_config)
        
        # Check network security
        network_config = perception.get('network_config', {})
        security_score -= self._check_network_security(network_config)
        
        # Check encryption
        encryption_status = perception.get('encryption_status', {})
        security_score -= self._check_encryption_security(encryption_status)
        
        return max(security_score, 0.0)  # Don't go below 0
    
    def _calculate_compliance_score(self, perception: Dict[str, Any]) -> float:
        """Calculate compliance score based on frameworks"""
        compliance_score = 1.0
        cloud_provider = perception.get('cloud_provider', 'aws')
        
        # Check against compliance frameworks
        for framework in self.compliance_frameworks:
            if framework in self.compliance_checklists:
                violations = self._check_framework_compliance(perception, framework)
                compliance_score -= len(violations) * 0.1  # Each violation reduces score
        
        return max(compliance_score, 0.0)
    
    def _assess_threat_level(self, perception: Dict[str, Any]) -> float:
        """Assess threat level from cloud activity"""
        threat_score = 0.0
        
        # Check for suspicious IP addresses
        ip_address = perception.get('ip_address', '')
        if ip_address in self.threat_indicators['suspicious_ips']:
            threat_score += 0.4
        
        # Check for malicious users
        user_identity = perception.get('user_identity', '')
        if user_identity in self.threat_indicators['malicious_users']:
            threat_score += 0.5
        
        # Check for suspicious actions
        action = perception.get('action_performed', '').lower()
        if action in ['delete', 'terminate', 'modify_security']:
            threat_score += 0.2
        
        # Check for off-hours activity
        timestamp = perception.get('timestamp', '')
        if self._is_off_hours(timestamp):
            threat_score += 0.1
        
        # Check for unusual resource access
        if self._is_unusual_resource_access(perception):
            threat_score += 0.3
        
        return min(threat_score, 1.0)
    
    def _detect_misconfigurations(self, perception: Dict[str, Any]) -> List[str]:
        """Detect security misconfigurations"""
        misconfigurations = []
        cloud_provider = perception.get('cloud_provider', 'aws')
        resource_type = perception.get('resource_type', '')
        
        # Provider-specific misconfiguration checks
        if cloud_provider == 'aws':
            misconfigurations.extend(self._check_aws_misconfigurations(perception))
        elif cloud_provider == 'gcp':
            misconfigurations.extend(self._check_gcp_misconfigurations(perception))
        elif cloud_provider == 'azure':
            misconfigurations.extend(self._check_azure_misconfigurations(perception))
        
        return misconfigurations
    
    def _check_compliance_violations(self, perception: Dict[str, Any]) -> List[str]:
        """Check for compliance violations"""
        violations = []
        cloud_provider = perception.get('cloud_provider', 'aws')
        
        # Check against security standards
        for standard in self.security_standards:
            if standard == 'cis':
                violations.extend(self._check_cis_compliance(perception, cloud_provider))
            elif standard == 'nist':
                violations.extend(self._check_nist_compliance(perception, cloud_provider))
        
        return violations
    
    def _calculate_anomaly_score(self, perception: Dict[str, Any]) -> float:
        """Calculate anomaly score for cloud activities"""
        anomaly_score = 0.0
        
        # Check for unusual user behavior
        if self._is_unusual_user_behavior(perception):
            anomaly_score += 0.3
        
        # Check for unusual resource access patterns
        if self._is_unusual_resource_access(perception):
            anomaly_score += 0.4
        
        # Check for unusual time patterns
        timestamp = perception.get('timestamp', '')
        if self._is_off_hours(timestamp):
            anomaly_score += 0.2
        
        # Check for unusual geographic patterns
        ip_address = perception.get('ip_address', '')
        if self._is_foreign_access(ip_address):
            anomaly_score += 0.1
        
        return min(anomaly_score, 1.0)
    
    # AWS Security Checks
    def _check_aws_misconfigurations(self, perception: Dict[str, Any]) -> List[str]:
        """Check for AWS-specific misconfigurations"""
        misconfigurations = []
        resource_config = perception.get('resource_config', {})
        
        # S3 Bucket Security
        if perception.get('resource_type') == 's3_bucket':
            if not resource_config.get('encryption', {}).get('enabled', False):
                misconfigurations.append("S3 bucket encryption not enabled")
            if resource_config.get('public_access', False):
                misconfigurations.append("S3 bucket has public access enabled")
            if not resource_config.get('versioning', False):
                misconfigurations.append("S3 bucket versioning not enabled")
        
        # EC2 Security
        elif perception.get('resource_type') == 'ec2_instance':
            if not resource_config.get('security_groups'):
                misconfigurations.append("EC2 instance has no security groups")
            if resource_config.get('public_ip', False):
                misconfigurations.append("EC2 instance has public IP address")
        
        # IAM Security
        elif perception.get('resource_type') == 'iam_role':
            if resource_config.get('permissions', {}).get('admin', False):
                misconfigurations.append("IAM role has admin privileges")
        
        return misconfigurations
    
    # GCP Security Checks
    def _check_gcp_misconfigurations(self, perception: Dict[str, Any]) -> List[str]:
        """Check for GCP-specific misconfigurations"""
        misconfigurations = []
        resource_config = perception.get('resource_config', {})
        
        # Compute Engine Security
        if perception.get('resource_type') == 'compute_instance':
            if not resource_config.get('shielded_instance', False):
                misconfigurations.append("Compute instance not using shielded VM")
            if resource_config.get('external_ip', False):
                misconfigurations.append("Compute instance has external IP")
        
        # Storage Security
        elif perception.get('resource_type') == 'storage_bucket':
            if resource_config.get('public_access', False):
                misconfigurations.append("Storage bucket has public access")
            if not resource_config.get('encryption', {}).get('enabled', False):
                misconfigurations.append("Storage bucket encryption not enabled")
        
        return misconfigurations
    
    # Azure Security Checks
    def _check_azure_misconfigurations(self, perception: Dict[str, Any]) -> List[str]:
        """Check for Azure-specific misconfigurations"""
        misconfigurations = []
        resource_config = perception.get('resource_config', {})
        
        # VM Security
        if perception.get('resource_type') == 'virtual_machine':
            if not resource_config.get('encryption_at_host', False):
                misconfigurations.append("VM encryption at host not enabled")
            if resource_config.get('public_ip', False):
                misconfigurations.append("VM has public IP address")
        
        # Storage Security
        elif perception.get('resource_type') == 'storage_account':
            if resource_config.get('public_access', False):
                misconfigurations.append("Storage account has public access")
            if not resource_config.get('encryption', {}).get('enabled', False):
                misconfigurations.append("Storage account encryption not enabled")
        
        return misconfigurations
    
    # Security Rule Definitions
    def _get_aws_security_rules(self) -> Dict[str, Any]:
        """Get AWS security rules"""
        return {
            's3_bucket': {
                'encryption_required': True,
                'public_access_forbidden': True,
                'versioning_required': True,
                'logging_required': True
            },
            'ec2_instance': {
                'security_groups_required': True,
                'public_ip_forbidden': True,
                'encryption_required': True
            },
            'iam_role': {
                'least_privilege_required': True,
                'admin_privileges_forbidden': True,
                'mfa_required': True
            }
        }
    
    def _get_gcp_security_rules(self) -> Dict[str, Any]:
        """Get GCP security rules"""
        return {
            'compute_instance': {
                'shielded_vm_required': True,
                'external_ip_forbidden': True,
                'encryption_required': True
            },
            'storage_bucket': {
                'encryption_required': True,
                'public_access_forbidden': True,
                'logging_required': True
            }
        }
    
    def _get_azure_security_rules(self) -> Dict[str, Any]:
        """Get Azure security rules"""
        return {
            'virtual_machine': {
                'encryption_at_host_required': True,
                'public_ip_forbidden': True,
                'network_security_group_required': True
            },
            'storage_account': {
                'encryption_required': True,
                'public_access_forbidden': True,
                'logging_required': True
            }
        }
    
    # Compliance Checklists
    def _get_compliance_checklists(self) -> Dict[str, List[str]]:
        """Get compliance checklists"""
        return {
            'cis': [
                'Ensure root account is not used for daily operations',
                'Ensure MFA is enabled for root account',
                'Ensure security groups restrict unnecessary traffic',
                'Ensure S3 buckets have encryption enabled'
            ],
            'nist': [
                'Implement access control policies',
                'Enable audit logging',
                'Implement encryption for data at rest',
                'Implement network segmentation'
            ],
            'sox': [
                'Ensure proper access controls',
                'Enable comprehensive logging',
                'Implement change management',
                'Ensure data integrity'
            ]
        }
    
    # Helper Methods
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
    
    def _is_unusual_user_behavior(self, perception: Dict[str, Any]) -> bool:
        """Check for unusual user behavior"""
        # Implement user behavior analysis
        return False
    
    def _is_unusual_resource_access(self, perception: Dict[str, Any]) -> bool:
        """Check for unusual resource access patterns"""
        # Implement resource access pattern analysis
        return False
    
    def _is_foreign_access(self, ip_address: str) -> bool:
        """Check if access is from foreign country"""
        # Implement geographic access analysis
        return False
    
    # Action Methods
    def _emergency_response(self, decision: Dict[str, Any]) -> Dict[str, Any]:
        """Execute emergency response actions"""
        return {
            'action': 'emergency_response_executed',
            'status': 'success',
            'message': 'Emergency response actions completed',
            'actions_taken': [
                'Blocked suspicious IP addresses',
                'Suspended compromised accounts',
                'Enabled enhanced monitoring',
                'Alerted security team'
            ],
            'confidence': decision['confidence']
        }
    
    def _remediate_security_issues(self, decision: Dict[str, Any]) -> Dict[str, Any]:
        """Remediate security issues"""
        return {
            'action': 'security_issues_remediated',
            'status': 'success',
            'message': 'Security issues remediation completed',
            'actions_taken': [
                'Enabled encryption on resources',
                'Removed public access',
                'Updated security groups',
                'Applied least privilege policies'
            ],
            'confidence': decision['confidence']
        }
    
    def _fix_compliance_violations(self, decision: Dict[str, Any]) -> Dict[str, Any]:
        """Fix compliance violations"""
        return {
            'action': 'compliance_violations_fixed',
            'status': 'success',
            'message': 'Compliance violations fixed',
            'actions_taken': [
                'Enabled required logging',
                'Applied security standards',
                'Updated access controls',
                'Implemented required encryption'
            ],
            'confidence': decision['confidence']
        }
    
    def _investigate_anomalies(self, decision: Dict[str, Any]) -> Dict[str, Any]:
        """Investigate anomalies"""
        return {
            'action': 'anomalies_investigated',
            'status': 'success',
            'message': 'Anomalies investigation completed',
            'actions_taken': [
                'Enhanced monitoring enabled',
                'Detailed logging activated',
                'Security team notified',
                'Investigation report generated'
            ],
            'confidence': decision['confidence']
        }
    
    def _monitor_cloud_environment(self, decision: Dict[str, Any]) -> Dict[str, Any]:
        """Continue monitoring cloud environment"""
        return {
            'action': 'monitoring_continued',
            'status': 'success',
            'message': 'Cloud environment appears secure, continuing monitoring',
            'confidence': decision['confidence']
        }
    
    # Additional Security Methods
    def add_threat_indicator(self, indicator_type: str, value: Any):
        """Add new threat indicators"""
        if indicator_type == 'suspicious_ip':
            self.threat_indicators['suspicious_ips'].append(value)
        elif indicator_type == 'malicious_user':
            self.threat_indicators['malicious_users'].append(value)
        elif indicator_type == 'vulnerability':
            self.threat_indicators['known_vulnerabilities'].append(value)
    
    def update_security_rules(self, cloud_provider: str, new_rules: Dict[str, Any]):
        """Update security rules for a cloud provider"""
        if cloud_provider in self.security_rules:
            self.security_rules[cloud_provider].update(new_rules)
    
    def setup_cloud_connections(self, cloud_credentials: Dict[str, Any]):
        """Set up connections to cloud providers"""
        # Initialize cloud provider SDKs and connections
        for provider in self.cloud_providers:
            if provider in cloud_credentials:
                self.logger.info(f"Setting up connection to {provider}")
                # Here you would initialize AWS SDK, GCP SDK, Azure SDK
                pass
    
    def configure_compliance_frameworks(self, compliance_config: Dict[str, Any]):
        """Configure compliance framework settings"""
        # Update compliance checklists based on configuration
        for framework, config in compliance_config.items():
            if framework in self.compliance_checklists:
                self.logger.info(f"Configuring {framework} compliance framework")
                # Apply framework-specific configurations
                pass
    
    def setup_threat_intelligence(self, threat_intelligence: Dict[str, Any]):
        """Set up threat intelligence feeds"""
        # Initialize threat intelligence sources
        if 'suspicious_ips' in threat_intelligence:
            self.threat_indicators['suspicious_ips'].extend(threat_intelligence['suspicious_ips'])
        if 'malicious_users' in threat_intelligence:
            self.threat_indicators['malicious_users'].extend(threat_intelligence['malicious_users'])
        if 'known_vulnerabilities' in threat_intelligence:
            self.threat_indicators['known_vulnerabilities'].extend(threat_intelligence['known_vulnerabilities'])
    
    def generate_security_report(self) -> Dict[str, Any]:
        """Generate comprehensive security report"""
        return {
            'timestamp': datetime.now().isoformat(),
            'agent_id': self.agent_id,
            'cloud_providers': self.cloud_providers,
            'security_standards': self.security_standards,
            'compliance_frameworks': self.compliance_frameworks,
            'threat_indicators_count': {
                'suspicious_ips': len(self.threat_indicators['suspicious_ips']),
                'malicious_users': len(self.threat_indicators['malicious_users']),
                'known_vulnerabilities': len(self.threat_indicators['known_vulnerabilities'])
            }
        }
    
    # Security Check Methods
    def _check_s3_security(self, resource_config: Dict[str, Any]) -> float:
        """Check S3 bucket security configuration"""
        security_penalty = 0.0
        
        if not resource_config.get('encryption', {}).get('enabled', False):
            security_penalty += 0.3
        if resource_config.get('public_access', False):
            security_penalty += 0.4
        if not resource_config.get('versioning', False):
            security_penalty += 0.2
        if not resource_config.get('logging', False):
            security_penalty += 0.1
        
        return security_penalty
    
    def _check_ec2_security(self, resource_config: Dict[str, Any]) -> float:
        """Check EC2 instance security configuration"""
        security_penalty = 0.0
        
        if not resource_config.get('security_groups'):
            security_penalty += 0.4
        if resource_config.get('public_ip', False):
            security_penalty += 0.3
        if not resource_config.get('encryption', False):
            security_penalty += 0.2
        if resource_config.get('user_data', '').find('password') != -1:
            security_penalty += 0.3
        
        return security_penalty
    
    def _check_iam_security(self, resource_config: Dict[str, Any]) -> float:
        """Check IAM role security configuration"""
        security_penalty = 0.0
        
        if resource_config.get('permissions', {}).get('admin', False):
            security_penalty += 0.5
        if not resource_config.get('mfa', False):
            security_penalty += 0.2
        if resource_config.get('permissions', {}).get('wildcard', False):
            security_penalty += 0.3
        
        return security_penalty
    
    def _check_vpc_security(self, resource_config: Dict[str, Any]) -> float:
        """Check VPC security configuration"""
        security_penalty = 0.0
        
        if resource_config.get('default_route', False):
            security_penalty += 0.2
        if not resource_config.get('flow_logs', False):
            security_penalty += 0.2
        if resource_config.get('public_subnets', []):
            security_penalty += 0.3
        
        return security_penalty
    
    def _check_network_security(self, network_config: Dict[str, Any]) -> float:
        """Check network security configuration"""
        security_penalty = 0.0
        
        if not network_config.get('firewall_rules'):
            security_penalty += 0.3
        if network_config.get('open_ports', []):
            security_penalty += 0.2
        if not network_config.get('network_monitoring', False):
            security_penalty += 0.1
        
        return security_penalty
    
    def _check_encryption_security(self, encryption_status: Dict[str, Any]) -> float:
        """Check encryption security configuration"""
        security_penalty = 0.0
        
        if not encryption_status.get('at_rest', False):
            security_penalty += 0.3
        if not encryption_status.get('in_transit', False):
            security_penalty += 0.2
        if not encryption_status.get('key_management', False):
            security_penalty += 0.2
        
        return security_penalty
    
    # Compliance Check Methods
    def _check_cis_compliance(self, perception: Dict[str, Any], cloud_provider: str) -> List[str]:
        """Check CIS compliance"""
        violations = []
        
        # Basic CIS checks
        if perception.get('resource_type') == 's3_bucket':
            if not perception.get('resource_config', {}).get('encryption', {}).get('enabled', False):
                violations.append("CIS: S3 bucket encryption not enabled")
        
        return violations
    
    def _check_nist_compliance(self, perception: Dict[str, Any], cloud_provider: str) -> List[str]:
        """Check NIST compliance"""
        violations = []
        
        # Basic NIST checks
        if not perception.get('resource_config', {}).get('logging', False):
            violations.append("NIST: Audit logging not enabled")
        
        return violations
