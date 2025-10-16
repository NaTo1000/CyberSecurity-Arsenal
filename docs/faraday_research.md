# Faraday Cage Research for WiFi Security

## Core Physics Principles

### Electromagnetic Field Cancellation
- Faraday cages work by **canceling** electromagnetic fields, not blocking them
- Uses superposition principle: creates a second electric field in opposite direction
- Net result is zero electric field inside the cage
- Without electric field, electromagnetic waves cannot exist

### Conductor Properties
- Made from electrically conductive metals (copper, aluminum, steel)
- Free electrons can move between atoms in conductors
- When external EM field encounters conductor, charges redistribute
- Charges move to surface and arrange to create zero internal field

### Key Mechanism
1. External EM wave hits conductive cage
2. Free electrons in conductor respond to electric field
3. Electrons redistribute on surface to cancel internal field
4. Result: zero electric field inside cage
5. No EM wave can propagate without electric field component

### Magnetic Field Considerations
- Magnetic fields are not canceled the same way (no magnetic charges)
- However, EM waves require BOTH electric and magnetic components
- Canceling electric field eliminates the EM wave entirely

## Applications for Communications
- Prevents devices from communicating with outside world
- Works bidirectionally: blocks incoming and outgoing signals
- Used for WiFi, Bluetooth, 5G, radio waves
- Can create "stealth mode" for electronic devices



## WiFi Frequency Specifications

### Operating Frequencies
- **2.4 GHz band**: 2.400 - 2.485 GHz
- **5 GHz band**: 5.150 - 5.825 GHz
- **Wavelength calculations**:
  - 2.4 GHz: λ = c/f = 3×10⁸ / 2.4×10⁹ = 0.125 m = 12.5 cm
  - 5 GHz: λ = c/f = 3×10⁸ / 5×10⁹ = 0.06 m = 6 cm

## Mesh Size Calculations for Faraday Cages

### Cutoff Frequency Formula
- **fc = c/(2w)** where:
  - fc = cutoff frequency
  - c = speed of light (3×10⁸ m/s)
  - w = width of mesh opening

### Rule of Thumb
- **λc ≈ largest feature size × 2**
- For effective blocking: **hole size < λ/20**
- Common engineering rule: **hole size < λ/10**

### WiFi Blocking Requirements
- **2.4 GHz (λ = 12.5 cm)**:
  - Maximum hole size: 12.5/20 = 0.625 cm = 6.25 mm
  - Conservative: 12.5/10 = 1.25 cm = 12.5 mm
- **5 GHz (λ = 6 cm)**:
  - Maximum hole size: 6/20 = 0.3 cm = 3 mm
  - Conservative: 6/10 = 0.6 cm = 6 mm

### Attenuation Formula
- Below cutoff frequency: **exponential decay**
- Decay constant: **α ≈ 2π/λc**
- Power loss (dB): **(l/largest_feature_size) × 48.6 dB**
  - l = thickness of cage material

### Practical Implications
- For 5 GHz WiFi: mesh holes must be < 3mm for strong attenuation
- For 2.4 GHz WiFi: mesh holes must be < 6mm for strong attenuation
- Thicker cage material = more attenuation
- Signal creates standing wave patterns inside cage


## Comprehensive Wireless Protocol Frequency Ranges

### Short-Range Protocols (< 100m)
- **WiFi**: 2.4 GHz (2.400-2.485 GHz), 5 GHz (5.150-5.825 GHz), 6 GHz (5.925-7.125 GHz)
- **Bluetooth**: 2.4 GHz ISM band (2.400-2.485 GHz)
- **Zigbee**: 2.4 GHz (2.400-2.484 GHz), 915 MHz (US), 868 MHz (Europe)
- **Thread**: 2.4 GHz ISM band
- **NFC**: 13.56 MHz
- **RFID**: 125-134 kHz (LF), 13.56 MHz (HF), 860-960 MHz (UHF)

### Medium-Range Protocols (100m - 10km)
- **2G GSM**: 850 MHz, 900 MHz, 1800 MHz, 1900 MHz
- **3G UMTS/WCDMA**: 850 MHz, 900 MHz, 1700 MHz, 1900 MHz, 2100 MHz
- **4G LTE**: 600-2600 MHz (multiple bands)
  - Band 13: 700 MHz (Verizon primary)
  - Band 2: 1900 MHz
  - Band 4: 1700/2100 MHz (AWS)
  - Band 12: 700 MHz
  - Band 66: 1700/2100 MHz
- **5G Sub-6**: 600 MHz - 6 GHz
- **5G mmWave**: 24-40 GHz (26, 28, 38, 60 GHz primary)

### Long-Range Protocols (> 10km)
- **LoRa/LoRaWAN**: 
  - 433 MHz (Asia)
  - 868 MHz (Europe) 
  - 915 MHz (North America)
- **Sigfox**: 868 MHz (Europe), 902 MHz (US)
- **NB-IoT**: Uses LTE frequency bands
- **LTE-M**: Uses LTE frequency bands
- **Satellite L-band**: 1-2 GHz

### GPS/GNSS Frequencies
- **GPS L1**: 1575.42 MHz
- **GPS L2**: 1227.60 MHz  
- **GPS L5**: 1176.45 MHz
- **GLONASS G1**: 1598-1605 MHz
- **Galileo E1**: 1575.42 MHz
- **BeiDou B1**: 1575.42 MHz

### Satellite Communication Bands
- **L-band**: 1-2 GHz (mobile satellite, GPS)
- **S-band**: 2-4 GHz (weather radar, WiFi)
- **C-band**: 4-8 GHz (satellite communication)
- **X-band**: 8-12 GHz (radar, satellite)
- **Ku-band**: 12-18 GHz (satellite TV, VSAT)
- **K-band**: 18-26 GHz (radar)
- **Ka-band**: 26-40 GHz (high-speed satellite)

### ISM Bands (Industrial, Scientific, Medical)
- **433 MHz**: 433.05-434.79 MHz
- **868 MHz**: 868-868.6 MHz (Europe)
- **915 MHz**: 902-928 MHz (North America)
- **2.4 GHz**: 2400-2483.5 MHz (worldwide)
- **5.8 GHz**: 5725-5875 MHz

### Complete Frequency Coverage Required
**For universal wireless protocol blocking, Faraday cage must attenuate:**
- **Low frequencies**: 125 kHz - 1 GHz (RFID, cellular, LoRa)
- **Mid frequencies**: 1-6 GHz (GPS, WiFi, Bluetooth, cellular)
- **High frequencies**: 6-40 GHz (5G mmWave, satellite)
- **Ultra-high frequencies**: 40+ GHz (future protocols)

### Mesh Size Calculations for Universal Coverage
**Most restrictive requirement (5G mmWave at 60 GHz):**
- Wavelength: λ = c/f = 3×10⁸ / 60×10⁹ = 0.005 m = 5 mm
- Maximum hole size: 5mm/20 = 0.25 mm
- **Conservative universal mesh size: < 0.25 mm**

**Practical considerations:**
- 0.25 mm mesh is extremely fine (like window screen)
- May need multiple layers or solid metal with minimal openings
- Ventilation becomes major challenge
- Cost and manufacturing complexity increase significantly


## Nmap Network Scanning Attack Techniques

### Core Nmap Scanning Methods
- **TCP SYN Scan (-sS)**: Default stealth scan, half-open connections
- **TCP Connect Scan (-sT)**: Full TCP connection, more detectable
- **UDP Scan (-sU)**: Scans UDP ports, slower but comprehensive
- **TCP ACK Scan (-sA)**: Firewall/filter detection
- **TCP Window Scan (-sW)**: Advanced firewall evasion
- **TCP Maimon Scan (-sM)**: Specialized evasion technique

### Host Discovery Techniques
- **Ping Sweep (-sn)**: Identify live hosts without port scanning
- **ARP Discovery (-PR)**: Local network host detection
- **TCP SYN Discovery (-PS)**: TCP-based host discovery
- **TCP ACK Discovery (-PA)**: ACK-based host discovery
- **UDP Discovery (-PU)**: UDP-based host discovery

### Vulnerability Detection Methods
- **NSE Vuln Scripts (--script vuln)**: Comprehensive vulnerability scanning
- **Vulners Script (--script vulners)**: Database of 2M+ security advisories
- **Service Version Detection (-sV)**: Identify service versions for exploit matching
- **OS Detection (-O)**: Operating system fingerprinting
- **Default Scripts (-sC)**: Safe discovery and enumeration scripts

### Advanced Evasion Techniques
- **Timing Controls (-T0 to -T5)**: From paranoid to insane speed
- **Fragmentation**: Split packets to evade detection
- **Decoy Scanning**: Use multiple source IPs to hide real attacker
- **Source Port Manipulation**: Spoof trusted ports
- **Idle Scan**: Use zombie hosts for anonymous scanning

### WiFi-Specific Attack Vectors
- **Network Discovery**: Scan entire WiFi subnet ranges
- **Service Enumeration**: Identify running services on WiFi devices
- **Vulnerability Assessment**: Find exploitable services
- **Device Fingerprinting**: Identify device types and OS
- **Wireless Access Point Scanning**: Discover and analyze APs

### Information Gathered by Nmap Attacks
1. **Network Topology**: Device locations and connections
2. **Open Ports**: Available services and potential entry points
3. **Service Versions**: Software versions for exploit matching
4. **Operating Systems**: OS fingerprints for targeted attacks
5. **Vulnerabilities**: Known security flaws and CVEs
6. **Device Types**: Routers, IoT devices, computers, phones
7. **Network Services**: DNS, DHCP, file shares, databases

### Why Faraday Cage Protection is Effective
- **Prevents Network Discovery**: Devices become invisible to external scanners
- **Blocks Service Enumeration**: No wireless signals = no service detection
- **Eliminates Remote Vulnerabilities**: Cannot exploit what cannot be reached
- **Stops Data Exfiltration**: Prevents wireless data transmission
- **Provides Air Gap Security**: Physical isolation from network attacks
- **Defeats Advanced Persistent Threats**: Breaks command & control channels

