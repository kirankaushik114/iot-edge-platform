from opcua import Server
import time

# Import your processing pipeline
from services.modbus_collector.main import read_modbus
from services.processing_service.main import filter_data, aggregate_data


def start_opcua_server():
    server = Server()
    server.set_endpoint("opc.tcp://0.0.0.0:4840")

    # Namespace
    uri = "http://iot-edge-platform"
    idx = server.register_namespace(uri)

    # Create objects
    objects = server.get_objects_node()

    # Create variables
    raw_var = objects.add_variable(idx, "RawData", "")
    filtered_var = objects.add_variable(idx, "FilteredData", "")
    avg_var = objects.add_variable(idx, "Average", 0.0)

    # Make writable (optional)
    raw_var.set_writable()
    filtered_var.set_writable()
    avg_var.set_writable()

    server.start()
    print("✅ OPC UA Server started at opc.tcp://0.0.0.0:4840")

    try:
        while True:
            # Get data
            raw = read_modbus()
            filtered = filter_data(raw)
            aggregated = aggregate_data(filtered)

            # Update OPC UA nodes
            raw_var.set_value(str(raw))
            filtered_var.set_value(str(filtered))
            avg_var.set_value(aggregated["avg"])

            print("Updated OPC UA:", aggregated)

            time.sleep(5)

    finally:
        server.stop()


if __name__ == "__main__":
    start_opcua_server()