# Fiat Egea (356/357) CAN-BUS & UDS Diagnostic Definitions
# Extracted from .PAR analysis and bench testing

# UDS Diagnostic Addressing (29-bit)
IPC_TX_ID = 0x18DA60F1  # Instrument Cluster (IPC) request address

# UDS Session Control Payloads (Service 0x10)
SESSION_DEFAULT = [0x02, 0x10, 0x01, 0x00, 0x00, 0x00, 0x00, 0x00]
SESSION_EXTENDED = [0x02, 0x10, 0x03, 0x00, 0x00, 0x00, 0x00, 0x00]

# UDS Services Used
SERVICE_READ_DATA_BY_ID = 0x22  # Odometer, VIN reading
SERVICE_READ_DTC = 0x19         # Diagnostic Trouble Codes
SERVICE_IO_CONTROL = 0x2F       # Actuator & gauge needle/lamp tests

# Broadcast IDs & Bridge Architecture Notes
# - 29-bit messages: UDS diagnostics & ECU/IPC communication
# - 11-bit messages: Telemetry broadcast (RPM, speed, status) for SimHub bridge
# - Firmware reference: VUPFMT02 (.swpkg) multimedia reverse engineering