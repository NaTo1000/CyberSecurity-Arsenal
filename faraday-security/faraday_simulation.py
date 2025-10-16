#!/usr/bin/env python3
"""
Faraday Cage Simulation for Universal Wireless Protocol Security
================================================================

This module simulates the electromagnetic shielding effects of a Faraday cage
for security against network scanning attacks like nmap across all wireless protocols.

Author: Manus AI
Version: 1.0
License: MIT
"""

import os
import sys
import time
import json
import socket
import subprocess
import threading
import logging
from datetime import datetime
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass, asdict
from enum import Enum
import math

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/home/ubuntu/faraday_cage.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger('FaradayCage')

class WirelessProtocol(Enum):
    """Enumeration of wireless protocols and their frequency ranges"""
    # Short-range protocols
    WIFI_2_4GHZ = ("WiFi 2.4GHz", 2400, 2485, "MHz")
    WIFI_5GHZ = ("WiFi 5GHz", 5150, 5825, "MHz") 
    WIFI_6GHZ = ("WiFi 6GHz", 5925, 7125, "MHz")
    BLUETOOTH = ("Bluetooth", 2400, 2485, "MHz")
    ZIGBEE_2_4 = ("ZigBee 2.4GHz", 2400, 2484, "MHz")
    ZIGBEE_915 = ("ZigBee 915MHz", 902, 928, "MHz")
    ZIGBEE_868 = ("ZigBee 868MHz", 868, 868.6, "MHz")
    NFC = ("NFC", 13.56, 13.56, "MHz")
    RFID_LF = ("RFID LF", 0.125, 0.134, "MHz")
    RFID_HF = ("RFID HF", 13.56, 13.56, "MHz")
    RFID_UHF = ("RFID UHF", 860, 960, "MHz")
    
    # Cellular protocols
    GSM_850 = ("GSM 850", 850, 850, "MHz")
    GSM_900 = ("GSM 900", 900, 900, "MHz")
    GSM_1800 = ("GSM 1800", 1800, 1800, "MHz")
    GSM_1900 = ("GSM 1900", 1900, 1900, "MHz")
    LTE_600 = ("LTE Band 71", 600, 600, "MHz")
    LTE_700 = ("LTE Band 12/13", 700, 700, "MHz")
    LTE_850 = ("LTE Band 5", 850, 850, "MHz")
    LTE_1700 = ("LTE Band 4", 1700, 1700, "MHz")
    LTE_1900 = ("LTE Band 2", 1900, 1900, "MHz")
    LTE_2100 = ("LTE Band 1", 2100, 2100, "MHz")
    LTE_2600 = ("LTE Band 7", 2600, 2600, "MHz")
    
    # 5G protocols
    FG_SUB6 = ("5G Sub-6", 600, 6000, "MHz")
    FG_MMWAVE_24 = ("5G mmWave 24GHz", 24000, 24250, "MHz")
    FG_MMWAVE_28 = ("5G mmWave 28GHz", 27500, 28350, "MHz")
    FG_MMWAVE_38 = ("5G mmWave 38GHz", 37000, 40000, "MHz")
    FG_MMWAVE_60 = ("5G mmWave 60GHz", 57000, 66000, "MHz")
    
    # GPS/GNSS
    GPS_L1 = ("GPS L1", 1575.42, 1575.42, "MHz")
    GPS_L2 = ("GPS L2", 1227.60, 1227.60, "MHz")
    GPS_L5 = ("GPS L5", 1176.45, 1176.45, "MHz")
    GLONASS_G1 = ("GLONASS G1", 1598, 1605, "MHz")
    
    # Long-range IoT
    LORA_433 = ("LoRa 433MHz", 433, 434.79, "MHz")
    LORA_868 = ("LoRa 868MHz", 868, 868.6, "MHz")
    LORA_915 = ("LoRa 915MHz", 902, 928, "MHz")
    SIGFOX_868 = ("Sigfox 868MHz", 868, 868.6, "MHz")
    SIGFOX_902 = ("Sigfox 902MHz", 902, 928, "MHz")
    
    # Satellite bands
    L_BAND = ("L-Band Satellite", 1000, 2000, "MHz")
    S_BAND = ("S-Band Satellite", 2000, 4000, "MHz")
    C_BAND = ("C-Band Satellite", 4000, 8000, "MHz")
    X_BAND = ("X-Band Satellite", 8000, 12000, "MHz")
    KU_BAND = ("Ku-Band Satellite", 12000, 18000, "MHz")
    K_BAND = ("K-Band Satellite", 18000, 26000, "MHz")
    KA_BAND = ("Ka-Band Satellite", 26000, 40000, "MHz")

@dataclass
class FrequencyRange:
    """Represents a frequency range with attenuation calculations"""
    name: str
    freq_min: float  # MHz
    freq_max: float  # MHz
    unit: str
    wavelength_min: float = 0.0  # meters
    wavelength_max: float = 0.0  # meters
    required_mesh_size: float = 0.0  # mm
    attenuation_db: float = 0.0
    
    def __post_init__(self):
        """Calculate wavelength and mesh requirements"""
        self.calculate_wavelengths()
        self.calculate_mesh_requirements()
    
    def calculate_wavelengths(self):
        """Calculate wavelengths for frequency range"""
        c = 3e8  # Speed of light in m/s
        freq_min_hz = self.freq_min * 1e6
        freq_max_hz = self.freq_max * 1e6
        
        self.wavelength_max = c / freq_min_hz  # Longer wavelength at lower freq
        self.wavelength_min = c / freq_max_hz  # Shorter wavelength at higher freq
    
    def calculate_mesh_requirements(self):
        """Calculate required mesh size for effective blocking"""
        # Use shortest wavelength (highest frequency) for most restrictive requirement
        # Rule: mesh hole size < λ/20 for strong attenuation
        self.required_mesh_size = (self.wavelength_min * 1000) / 20  # Convert to mm
        
        # Calculate theoretical attenuation for 1mm thick cage
        if self.required_mesh_size > 0:
            # Simplified attenuation formula: (thickness/mesh_size) * 48.6 dB
            thickness_mm = 1.0  # Assume 1mm thick material
            self.attenuation_db = (thickness_mm / self.required_mesh_size) * 48.6

class FaradayCageSimulator:
    """
    Main class for simulating Faraday cage electromagnetic shielding effects
    """
    
    def __init__(self, config_file: Optional[str] = None):
        """Initialize the Faraday cage simulator"""
        self.config = self._load_config(config_file)
        self.protocols = self._initialize_protocols()
        self.is_active = False
        self.monitoring_thread = None
        self.blocked_interfaces = []
        self.detection_log = []
        
        logger.info("Faraday Cage Simulator initialized")
        logger.info(f"Monitoring {len(self.protocols)} wireless protocols")
    
    def _load_config(self, config_file: Optional[str]) -> Dict[str, Any]:
        """Load configuration from file or use defaults"""
        default_config = {
            "simulation_mode": "monitor",  # monitor, block, or hybrid
            "log_level": "INFO",
            "update_interval": 1.0,  # seconds
            "enable_interface_blocking": False,
            "enable_frequency_analysis": True,
            "enable_nmap_detection": True,
            "mesh_size_mm": 0.25,  # Universal mesh size for all protocols
            "cage_thickness_mm": 1.0,
            "attenuation_threshold_db": 60.0
        }
        
        if config_file and os.path.exists(config_file):
            try:
                with open(config_file, 'r') as f:
                    user_config = json.load(f)
                default_config.update(user_config)
                logger.info(f"Loaded configuration from {config_file}")
            except Exception as e:
                logger.warning(f"Failed to load config file: {e}")
        
        return default_config
    
    def _initialize_protocols(self) -> Dict[str, FrequencyRange]:
        """Initialize all wireless protocols with their frequency ranges"""
        protocols = {}
        
        for protocol in WirelessProtocol:
            name, freq_min, freq_max, unit = protocol.value
            freq_range = FrequencyRange(name, freq_min, freq_max, unit)
            protocols[name] = freq_range
            
        return protocols
    
    def calculate_universal_mesh_requirements(self) -> Dict[str, float]:
        """Calculate mesh requirements for blocking all protocols"""
        min_mesh_size = float('inf')
        max_attenuation = 0.0
        most_restrictive_protocol = ""
        
        for name, protocol in self.protocols.items():
            if protocol.required_mesh_size < min_mesh_size:
                min_mesh_size = protocol.required_mesh_size
                most_restrictive_protocol = name
            
            if protocol.attenuation_db > max_attenuation:
                max_attenuation = protocol.attenuation_db
        
        return {
            "universal_mesh_size_mm": min_mesh_size,
            "most_restrictive_protocol": most_restrictive_protocol,
            "maximum_attenuation_db": max_attenuation,
            "total_protocols": len(self.protocols)
        }
    
    def analyze_frequency_coverage(self) -> Dict[str, Any]:
        """Analyze complete frequency spectrum coverage"""
        frequencies = []
        for protocol in self.protocols.values():
            frequencies.extend([protocol.freq_min, protocol.freq_max])
        
        return {
            "frequency_range_mhz": {
                "minimum": min(frequencies),
                "maximum": max(frequencies)
            },
            "spectrum_coverage": {
                "low_freq_count": len([p for p in self.protocols.values() if p.freq_max < 1000]),
                "mid_freq_count": len([p for p in self.protocols.values() if 1000 <= p.freq_max < 10000]),
                "high_freq_count": len([p for p in self.protocols.values() if p.freq_max >= 10000])
            },
            "critical_bands": {
                "ism_2_4ghz_count": len([p for p in self.protocols.values() if 2400 <= p.freq_min <= 2485]),
                "cellular_count": len([p for p in self.protocols.values() if "LTE" in p.name or "GSM" in p.name]),
                "gps_count": len([p for p in self.protocols.values() if "GPS" in p.name]),
                "5g_mmwave_count": len([p for p in self.protocols.values() if "5G mmWave" in p.name])
            }
        }
    
    def simulate_electromagnetic_attenuation(self, frequency_mhz: float, 
                                           mesh_size_mm: float, 
                                           thickness_mm: float) -> float:
        """
        Simulate electromagnetic attenuation for given parameters
        
        Args:
            frequency_mhz: Frequency in MHz
            mesh_size_mm: Mesh hole size in mm
            thickness_mm: Cage material thickness in mm
            
        Returns:
            Attenuation in dB
        """
        # Calculate wavelength
        c = 3e8  # Speed of light
        wavelength_m = c / (frequency_mhz * 1e6)
        wavelength_mm = wavelength_m * 1000
        
        # Calculate cutoff frequency for mesh
        cutoff_freq_hz = c / (2 * mesh_size_mm * 1e-3)
        cutoff_freq_mhz = cutoff_freq_hz / 1e6
        
        if frequency_mhz < cutoff_freq_mhz:
            # Below cutoff: exponential decay
            alpha = 2 * math.pi / wavelength_mm
            attenuation_db = (alpha * thickness_mm) * 8.686  # Convert to dB
        else:
            # Above cutoff: minimal attenuation
            attenuation_db = (thickness_mm / mesh_size_mm) * 48.6
        
        return min(attenuation_db, 200.0)  # Cap at 200 dB
    
    def get_network_interfaces(self) -> List[str]:
        """Get list of available network interfaces"""
        try:
            result = subprocess.run(['ip', 'link', 'show'], 
                                  capture_output=True, text=True)
            interfaces = []
            for line in result.stdout.split('\n'):
                if ': ' in line and 'state' in line:
                    interface = line.split(':')[1].strip().split('@')[0]
                    if interface not in ['lo']:  # Skip loopback
                        interfaces.append(interface)
            return interfaces
        except Exception as e:
            logger.error(f"Failed to get network interfaces: {e}")
            return []
    
    def detect_wireless_activity(self) -> Dict[str, Any]:
        """Detect wireless network activity and potential threats"""
        activity = {
            "timestamp": datetime.now().isoformat(),
            "interfaces": {},
            "wireless_networks": [],
            "potential_threats": [],
            "nmap_activity": False
        }
        
        # Check network interfaces
        interfaces = self.get_network_interfaces()
        for interface in interfaces:
            activity["interfaces"][interface] = self._analyze_interface(interface)
        
        # Simulate wireless network detection
        activity["wireless_networks"] = self._simulate_wireless_scan()
        
        # Detect potential nmap activity
        activity["nmap_activity"] = self._detect_nmap_activity()
        
        return activity
    
    def _analyze_interface(self, interface: str) -> Dict[str, Any]:
        """Analyze a specific network interface"""
        try:
            # Get interface statistics
            result = subprocess.run(['cat', f'/sys/class/net/{interface}/statistics/rx_packets'], 
                                  capture_output=True, text=True)
            rx_packets = int(result.stdout.strip()) if result.returncode == 0 else 0
            
            result = subprocess.run(['cat', f'/sys/class/net/{interface}/statistics/tx_packets'], 
                                  capture_output=True, text=True)
            tx_packets = int(result.stdout.strip()) if result.returncode == 0 else 0
            
            # Check if interface is wireless
            is_wireless = os.path.exists(f'/sys/class/net/{interface}/wireless')
            
            return {
                "is_wireless": is_wireless,
                "rx_packets": rx_packets,
                "tx_packets": tx_packets,
                "status": "active" if (rx_packets > 0 or tx_packets > 0) else "inactive"
            }
        except Exception as e:
            logger.error(f"Failed to analyze interface {interface}: {e}")
            return {"error": str(e)}
    
    def _simulate_wireless_scan(self) -> List[Dict[str, Any]]:
        """Simulate wireless network scanning (placeholder)"""
        # In a real implementation, this would use tools like iwlist or nmcli
        # For simulation, we'll return mock data
        return [
            {
                "ssid": "Example_Network_1",
                "frequency": "2.437 GHz",
                "signal_strength": -45,
                "encryption": "WPA2",
                "protocol": "WiFi 2.4GHz"
            },
            {
                "ssid": "Example_5G_Network",
                "frequency": "5.180 GHz", 
                "signal_strength": -52,
                "encryption": "WPA3",
                "protocol": "WiFi 5GHz"
            }
        ]
    
    def _detect_nmap_activity(self) -> bool:
        """Detect potential nmap scanning activity"""
        try:
            # Check for suspicious network activity patterns
            # This is a simplified detection - real implementation would be more sophisticated
            result = subprocess.run(['netstat', '-an'], capture_output=True, text=True)
            
            # Look for patterns that might indicate scanning
            suspicious_patterns = [
                'SYN_SENT',  # Many outgoing connections
                'TIME_WAIT'  # Many closed connections
            ]
            
            connection_count = 0
            for pattern in suspicious_patterns:
                connection_count += result.stdout.count(pattern)
            
            # Threshold for suspicious activity
            return connection_count > 50
            
        except Exception as e:
            logger.error(f"Failed to detect nmap activity: {e}")
            return False
    
    def start_monitoring(self):
        """Start the Faraday cage monitoring simulation"""
        if self.is_active:
            logger.warning("Monitoring already active")
            return
        
        self.is_active = True
        self.monitoring_thread = threading.Thread(target=self._monitoring_loop)
        self.monitoring_thread.daemon = True
        self.monitoring_thread.start()
        
        logger.info("Faraday cage monitoring started")
    
    def stop_monitoring(self):
        """Stop the monitoring simulation"""
        self.is_active = False
        if self.monitoring_thread:
            self.monitoring_thread.join(timeout=5.0)
        
        logger.info("Faraday cage monitoring stopped")
    
    def _monitoring_loop(self):
        """Main monitoring loop"""
        while self.is_active:
            try:
                # Detect wireless activity
                activity = self.detect_wireless_activity()
                self.detection_log.append(activity)
                
                # Keep only last 1000 entries
                if len(self.detection_log) > 1000:
                    self.detection_log = self.detection_log[-1000:]
                
                # Log significant events
                if activity["nmap_activity"]:
                    logger.warning("Potential nmap scanning activity detected!")
                
                if activity["wireless_networks"]:
                    logger.info(f"Detected {len(activity['wireless_networks'])} wireless networks")
                
                time.sleep(self.config["update_interval"])
                
            except Exception as e:
                logger.error(f"Error in monitoring loop: {e}")
                time.sleep(1.0)
    
    def generate_report(self) -> Dict[str, Any]:
        """Generate comprehensive Faraday cage simulation report"""
        mesh_requirements = self.calculate_universal_mesh_requirements()
        frequency_analysis = self.analyze_frequency_coverage()
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "simulation_config": self.config,
            "protocol_coverage": {
                "total_protocols": len(self.protocols),
                "frequency_range": frequency_analysis["frequency_range_mhz"],
                "spectrum_coverage": frequency_analysis["spectrum_coverage"]
            },
            "mesh_requirements": mesh_requirements,
            "attenuation_analysis": {},
            "security_assessment": {
                "monitoring_active": self.is_active,
                "recent_detections": len(self.detection_log),
                "threat_level": "LOW"  # Would be calculated based on actual detections
            }
        }
        
        # Calculate attenuation for each protocol
        for name, protocol in self.protocols.items():
            avg_freq = (protocol.freq_min + protocol.freq_max) / 2
            attenuation = self.simulate_electromagnetic_attenuation(
                avg_freq, 
                self.config["mesh_size_mm"],
                self.config["cage_thickness_mm"]
            )
            
            report["attenuation_analysis"][name] = {
                "frequency_range_mhz": [protocol.freq_min, protocol.freq_max],
                "average_frequency_mhz": avg_freq,
                "wavelength_range_m": [protocol.wavelength_min, protocol.wavelength_max],
                "required_mesh_size_mm": protocol.required_mesh_size,
                "theoretical_attenuation_db": protocol.attenuation_db,
                "simulated_attenuation_db": attenuation,
                "blocked": attenuation > self.config["attenuation_threshold_db"]
            }
        
        return report
    
    def save_report(self, filename: str = None) -> str:
        """Save simulation report to file"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"/home/ubuntu/faraday_report_{timestamp}.json"
        
        report = self.generate_report()
        
        try:
            with open(filename, 'w') as f:
                json.dump(report, f, indent=2)
            
            logger.info(f"Report saved to {filename}")
            return filename
            
        except Exception as e:
            logger.error(f"Failed to save report: {e}")
            raise

def main():
    """Main function for testing the Faraday cage simulator"""
    print("Faraday Cage Electromagnetic Shielding Simulator")
    print("=" * 50)
    
    # Initialize simulator
    simulator = FaradayCageSimulator()
    
    # Display protocol coverage
    print(f"\nMonitoring {len(simulator.protocols)} wireless protocols:")
    for name, protocol in list(simulator.protocols.items())[:10]:  # Show first 10
        print(f"  {name}: {protocol.freq_min}-{protocol.freq_max} {protocol.unit}")
    print(f"  ... and {len(simulator.protocols) - 10} more protocols")
    
    # Calculate mesh requirements
    mesh_req = simulator.calculate_universal_mesh_requirements()
    print(f"\nUniversal Mesh Requirements:")
    print(f"  Required mesh size: {mesh_req['universal_mesh_size_mm']:.3f} mm")
    print(f"  Most restrictive: {mesh_req['most_restrictive_protocol']}")
    print(f"  Maximum attenuation: {mesh_req['maximum_attenuation_db']:.1f} dB")
    
    # Start monitoring
    print(f"\nStarting monitoring simulation...")
    simulator.start_monitoring()
    
    try:
        # Run for a short time
        time.sleep(5)
        
        # Generate and save report
        report_file = simulator.save_report()
        print(f"\nReport saved to: {report_file}")
        
    finally:
        simulator.stop_monitoring()
        print("\nSimulation stopped.")

if __name__ == "__main__":
    main()

