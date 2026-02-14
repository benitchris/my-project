/* ==========================================
   PASTE THIS CODE INTO PACKET TRACER DEVICE
   Device Type: SBC (Single Board Computer)
   Tab: Programming -> New Project -> JavaScript (main.js)
   ========================================== */

var realIp = "192.168.1.100"; // CHANGE THIS to your PC's real LAN IP
var port = 5000;

function setup() {
    Serial.println("Starting Reporting Agent (JS)...");
}

function loop() {
    // Simulate a sensor value
    var value = Math.floor(Math.random() * 100);

    // Create the JSON payload
    var payload = {
        "source": "PT-Device-JS",
        "message": "Sensor Value: " + value,
        "level": "INFO"
    };

    // Convert to string
    var jsonString = JSON.stringify(payload);

    Serial.println("Sending data to " + realIp + "...");

    // Use RealHttpClient to talk to the real network
    // Note: The Multiuser Bridge must be set up correctly!
    var client = new RealHttpClient();

    client.onFinish = function (status, data) {
        if (status == 200 || status == 201) {
            Serial.println("Success: Data sent.");
        } else {
            Serial.println("Error: HTTP " + status);
        }
    };

    client.post("http://" + realIp + ":" + port + "/api/logs", jsonString);

    // Wait 5 seconds before next send
    delay(5000);
}
