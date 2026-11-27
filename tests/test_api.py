from fastapi.testclient import TestClient
from app.main import app

c = TestClient(app)
P = "/api/v1"


def test_health():
    assert c.get("/health").json()["status"] == "ok"


def test_led_resistor():
    r = c.post(f"{P}/electronics/led-resistor", json={"supply_v": 5, "led_forward_v": 2, "led_current_ma": 10}).json()
    assert r["exact_ohms"] == 300 and r["standard_e12_ohms"] == 330 and r["actual_current_ma"] == 9.09


def test_led_invalid_voltage():
    r = c.post(f"{P}/electronics/led-resistor", json={"supply_v": 1.5, "led_forward_v": 2})
    assert r.status_code == 422


def test_led_warning_high_current():
    r = c.post(f"{P}/electronics/led-resistor", json={"supply_v": 5, "led_forward_v": 2, "led_current_ma": 50}).json()
    assert r["warnings"]


def test_ohm():
    r = c.post(f"{P}/electronics/ohm", json={"voltage_v": 12, "resistance_ohm": 100}).json()
    assert r["current_a"] == 0.12 and r["power_w"] == 1.44


def test_ohm_requires_two():
    assert c.post(f"{P}/electronics/ohm", json={"voltage_v": 12}).status_code == 422


def test_divider():
    assert c.post(f"{P}/electronics/voltage-divider", json={"vin_v": 5, "r1_ohm": 10000, "r2_ohm": 10000}).json()["vout_v"] == 2.5


def test_color_code():
    r = c.post(f"{P}/electronics/resistor-color-code", json={"bands": ["brown", "black", "red", "gold"]}).json()
    assert r["ohms"] == 1000 and r["readable"] == "1 kΩ ±5%"


def test_color_code_invalid():
    assert c.post(f"{P}/electronics/resistor-color-code", json={"bands": ["pink", "black", "red", "gold"]}).status_code == 422


def test_battery():
    assert c.post(f"{P}/electronics/battery-runtime", json={"capacity_mah": 2000, "load_ma": 400}).json()["runtime_hours"] == 4.0


def test_servo():
    assert c.post(f"{P}/robotics/servo-pulse", json={"angle_deg": 90}).json()["pulse_us"] == 1500


def test_servo_out_of_range():
    assert c.post(f"{P}/robotics/servo-pulse", json={"angle_deg": 200}).status_code == 422


def test_diff_drive_straight():
    r = c.post(f"{P}/robotics/differential-drive", json={"linear_mps": 0.5, "wheel_base_m": 0.2, "wheel_radius_m": 0.03}).json()
    assert r["left_mps"] == r["right_mps"] == 0.5
