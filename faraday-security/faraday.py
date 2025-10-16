"""
Faraday Cage Security Monitoring API Routes
==========================================

Flask routes for controlling and monitoring the Faraday cage simulation
and network security monitoring functionality.
"""

from flask import Blueprint, jsonify, request, send_file
from datetime import datetime
import json
import os
import threading
import time
from src.faraday_simulation import FaradayCageSimulator, WirelessProtocol

# Create blueprint
faraday_bp = Blueprint('faraday', __name__)

# Global simulator instance
simulator = None
simulator_lock = threading.Lock()

def get_simulator():
    """Get or create the global simulator instance"""
    global simulator
    with simulator_lock:
        if simulator is None:
            simulator = FaradayCageSimulator()
        return simulator

@faraday_bp.route('/status', methods=['GET'])
def get_status():
    """Get current Faraday cage simulation status"""
    try:
        sim = get_simulator()
        
        status = {
            "timestamp": datetime.now().isoformat(),
            "simulation_active": sim.is_active,
            "total_protocols": len(sim.protocols),
            "config": sim.config,
            "recent_detections": len(sim.detection_log),
            "uptime": time.time() - getattr(sim, '_start_time', time.time())
        }
        
        return jsonify({"success": True, "data": status})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/protocols', methods=['GET'])
def get_protocols():
    """Get list of all monitored wireless protocols"""
    try:
        sim = get_simulator()
        
        protocols_data = []
        for name, protocol in sim.protocols.items():
            protocols_data.append({
                "name": name,
                "frequency_range_mhz": [protocol.freq_min, protocol.freq_max],
                "wavelength_range_m": [protocol.wavelength_min, protocol.wavelength_max],
                "required_mesh_size_mm": protocol.required_mesh_size,
                "theoretical_attenuation_db": protocol.attenuation_db
            })
        
        return jsonify({"success": True, "data": protocols_data})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/mesh-requirements', methods=['GET'])
def get_mesh_requirements():
    """Get universal mesh requirements for blocking all protocols"""
    try:
        sim = get_simulator()
        requirements = sim.calculate_universal_mesh_requirements()
        
        return jsonify({"success": True, "data": requirements})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/frequency-analysis', methods=['GET'])
def get_frequency_analysis():
    """Get frequency spectrum analysis"""
    try:
        sim = get_simulator()
        analysis = sim.analyze_frequency_coverage()
        
        return jsonify({"success": True, "data": analysis})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/start-monitoring', methods=['POST'])
def start_monitoring():
    """Start the Faraday cage monitoring simulation"""
    try:
        sim = get_simulator()
        
        if sim.is_active:
            return jsonify({"success": False, "error": "Monitoring already active"})
        
        sim._start_time = time.time()
        sim.start_monitoring()
        
        return jsonify({
            "success": True, 
            "message": "Monitoring started",
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/stop-monitoring', methods=['POST'])
def stop_monitoring():
    """Stop the Faraday cage monitoring simulation"""
    try:
        sim = get_simulator()
        
        if not sim.is_active:
            return jsonify({"success": False, "error": "Monitoring not active"})
        
        sim.stop_monitoring()
        
        return jsonify({
            "success": True, 
            "message": "Monitoring stopped",
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/activity', methods=['GET'])
def get_activity():
    """Get current wireless activity detection"""
    try:
        sim = get_simulator()
        activity = sim.detect_wireless_activity()
        
        return jsonify({"success": True, "data": activity})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/detection-log', methods=['GET'])
def get_detection_log():
    """Get recent detection log entries"""
    try:
        sim = get_simulator()
        
        # Get query parameters
        limit = request.args.get('limit', 100, type=int)
        offset = request.args.get('offset', 0, type=int)
        
        # Get log entries with pagination
        log_entries = sim.detection_log[offset:offset + limit]
        
        return jsonify({
            "success": True, 
            "data": {
                "entries": log_entries,
                "total": len(sim.detection_log),
                "limit": limit,
                "offset": offset
            }
        })
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/simulate-attenuation', methods=['POST'])
def simulate_attenuation():
    """Simulate electromagnetic attenuation for given parameters"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"success": False, "error": "No data provided"}), 400
        
        frequency_mhz = data.get('frequency_mhz')
        mesh_size_mm = data.get('mesh_size_mm', 0.25)
        thickness_mm = data.get('thickness_mm', 1.0)
        
        if frequency_mhz is None:
            return jsonify({"success": False, "error": "frequency_mhz is required"}), 400
        
        sim = get_simulator()
        attenuation = sim.simulate_electromagnetic_attenuation(
            frequency_mhz, mesh_size_mm, thickness_mm
        )
        
        # Calculate wavelength
        c = 3e8  # Speed of light
        wavelength_m = c / (frequency_mhz * 1e6)
        
        result = {
            "frequency_mhz": frequency_mhz,
            "wavelength_m": wavelength_m,
            "mesh_size_mm": mesh_size_mm,
            "thickness_mm": thickness_mm,
            "attenuation_db": attenuation,
            "blocked": attenuation > 60.0  # Default threshold
        }
        
        return jsonify({"success": True, "data": result})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/report', methods=['GET'])
def get_report():
    """Generate and return comprehensive simulation report"""
    try:
        sim = get_simulator()
        report = sim.generate_report()
        
        return jsonify({"success": True, "data": report})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/report/download', methods=['GET'])
def download_report():
    """Generate and download simulation report as JSON file"""
    try:
        sim = get_simulator()
        
        # Generate report with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"faraday_report_{timestamp}.json"
        filepath = f"/tmp/{filename}"
        
        # Save report to temporary file
        report = sim.generate_report()
        with open(filepath, 'w') as f:
            json.dump(report, f, indent=2)
        
        return send_file(
            filepath,
            as_attachment=True,
            download_name=filename,
            mimetype='application/json'
        )
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/config', methods=['GET'])
def get_config():
    """Get current simulation configuration"""
    try:
        sim = get_simulator()
        return jsonify({"success": True, "data": sim.config})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/config', methods=['POST'])
def update_config():
    """Update simulation configuration"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"success": False, "error": "No data provided"}), 400
        
        sim = get_simulator()
        
        # Update configuration
        for key, value in data.items():
            if key in sim.config:
                sim.config[key] = value
        
        return jsonify({
            "success": True, 
            "message": "Configuration updated",
            "data": sim.config
        })
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/nmap-detection', methods=['GET'])
def get_nmap_detection():
    """Get current nmap detection status"""
    try:
        sim = get_simulator()
        nmap_detected = sim._detect_nmap_activity()
        
        return jsonify({
            "success": True, 
            "data": {
                "nmap_detected": nmap_detected,
                "timestamp": datetime.now().isoformat(),
                "detection_method": "network_pattern_analysis"
            }
        })
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/interfaces', methods=['GET'])
def get_interfaces():
    """Get network interface information"""
    try:
        sim = get_simulator()
        interfaces = sim.get_network_interfaces()
        
        interface_data = []
        for interface in interfaces:
            analysis = sim._analyze_interface(interface)
            interface_data.append({
                "name": interface,
                **analysis
            })
        
        return jsonify({"success": True, "data": interface_data})
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@faraday_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "success": True,
        "service": "Faraday Cage Security Monitor",
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    })

