from mcp.server.fastmcp import FastMCP
import math
from typing import List, Tuple

mcp = FastMCP("momentum")

@mcp.tool()
def linear_momentum(mass: float, velocity: float) -> str:
    p = mass * velocity
    return (
        f"Step-by-step Momentum Calculation:\n"
        f"1. Formula: p = m × v\n"
        f"2. Given: m = {mass} kg, v = {velocity} m/s\n"
        f"3. Multiply:\n   p = {mass} × {velocity} = {p:.4f} kg·m/s\n"
        f"\n✅ Final Answer: Momentum is {p:.2f} kg·m/s."
    )

@mcp.tool()
def momentum_2d(mass: float, speed: float, angle_deg: float) -> str:
    angle_rad = math.radians(angle_deg)
    px = mass * speed * math.cos(angle_rad)
    py = mass * speed * math.sin(angle_rad)
    return (
        f"Step-by-step 2D Momentum Calculation:\n"
        f"1. Formula: px = m·v·cos(θ), py = m·v·sin(θ)\n"
        f"2. Given: m = {mass} kg, v = {speed} m/s, θ = {angle_deg}°\n"
        f"3. Convert angle: θ_rad = {angle_rad:.4f} rad\n"
        f"4. Compute px:\n   px = {mass} × {speed} × cos({angle_deg}) = {px:.4f} kg·m/s\n"
        f"5. Compute py:\n   py = {mass} × {speed} × sin({angle_deg}) = {py:.4f} kg·m/s\n"
        f"\n✅ Final Answer: px = {px:.2f} kg·m/s, py = {py:.2f} kg·m/s."
    )

@mcp.tool()
def impulse(force: float, time: float) -> str:
    j = force * time
    return (
        f"Step-by-step Impulse Calculation:\n"
        f"1. Formula: J = F × t\n"
        f"2. Given: F = {force} N, t = {time} s\n"
        f"3. Multiply:\n   J = {force} × {time} = {j:.4f} N·s\n"
        f"\n✅ Final Answer: Impulse is {j:.2f} N·s."
    )

@mcp.tool()
def change_in_momentum(mass: float, initial_velocity: float, final_velocity: float) -> str:
    delta_p = mass * (final_velocity - initial_velocity)
    return (
        f"Step-by-step Change in Momentum Calculation:\n"
        f"1. Formula: Δp = m × (vf - vi)\n"
        f"2. Given: m = {mass} kg, vi = {initial_velocity} m/s, vf = {final_velocity} m/s\n"
        f"3. Subtract velocities: vf - vi = {final_velocity} - {initial_velocity} = {final_velocity - initial_velocity:.4f}\n"
        f"4. Multiply:\n   Δp = {mass} × ({final_velocity - initial_velocity:.4f}) = {delta_p:.4f} kg·m/s\n"
        f"\n✅ Final Answer: Δp = {delta_p:.2f} kg·m/s."
    )

@mcp.tool()
def impulse_momentum_theorem(impulse_value: float, mass: float) -> str:
    delta_v = impulse_value / mass
    return (
        f"Step-by-step Impulse-Momentum Theorem:\n"
        f"1. Formula: J = Δp = m × Δv → Δv = J / m\n"
        f"2. Given: J = {impulse_value} N·s, m = {mass} kg\n"
        f"3. Divide:\n   Δv = {impulse_value} / {mass} = {delta_v:.4f} m/s\n"
        f"\n✅ Final Answer: Change in velocity is {delta_v:.2f} m/s."
    )

@mcp.tool()
def conservation_1d(m1: float, v1i: float, m2: float, v2i: float, v1f: float) -> str:
    # Solve for final velocity of second object
    p_initial = m1 * v1i + m2 * v2i
    p1_final = m1 * v1f
    v2f = (p_initial - p1_final) / m2
    return (
        f"Step-by-step 1D Momentum Conservation:\n"
        f"1. Formula: m1·v1i + m2·v2i = m1·v1f + m2·v2f\n"
        f"2. Solve for v2f:\n   v2f = (m1·v1i + m2·v2i - m1·v1f) / m2\n"
        f"3. Plug in: v2f = ({m1}×{v1i} + {m2}×{v2i} - {m1}×{v1f}) / {m2}\n"
        f"4. Result: v2f = {v2f:.4f} m/s\n"
        f"\n✅ Final Answer: Final velocity of object 2 is {v2f:.2f} m/s."
    )

@mcp.tool()
def elastic_collision_1d(m1: float, v1i: float, m2: float, v2i: float) -> str:
    # Final velocities after elastic collision
    v1f = ((m1 - m2) / (m1 + m2)) * v1i + ((2 * m2) / (m1 + m2)) * v2i
    v2f = ((2 * m1) / (m1 + m2)) * v1i + ((m2 - m1) / (m1 + m2)) * v2i
    return (
        f"Step-by-step Elastic Collision Calculation:\n"
        f"1. Final velocities after elastic collision:\n"
        f"   v1f = ((m1 - m2) / (m1 + m2))·v1i + (2·m2 / (m1 + m2))·v2i\n"
        f"   v2f = (2·m1 / (m1 + m2))·v1i + ((m2 - m1) / (m1 + m2))·v2i\n"
        f"2. Plug in and compute:\n"
        f"   v1f = {v1f:.4f} m/s\n   v2f = {v2f:.4f} m/s\n"
        f"\n✅ Final Answer: v1f = {v1f:.2f} m/s, v2f = {v2f:.2f} m/s."
    )

@mcp.tool()
def inelastic_collision(m1: float, v1i: float, m2: float, v2i: float) -> str:
    vf = (m1 * v1i + m2 * v2i) / (m1 + m2)
    return (
        f"Step-by-step Perfectly Inelastic Collision:\n"
        f"1. Formula: vf = (m1·v1i + m2·v2i) / (m1 + m2)\n"
        f"2. Plug in:\n   vf = ({m1} × {v1i} + {m2} × {v2i}) / ({m1 + m2}) = {vf:.4f} m/s\n"
        f"\n✅ Final Answer: Final velocity after inelastic collision is {vf:.2f} m/s."
    )

@mcp.tool()
def add_momentum_vectors_polar(vectors: List[Tuple[float, float]]) -> str:
    """
    Adds 2D momentum vectors in polar form (magnitude, angle_deg).
    Returns net px, py, magnitude, and angle — with units.
    """
    import math  # safe here since this is MCP-controlled, not user-side

    steps = ["Step-by-step 2D Momentum Vector Addition:\n"]
    px_total = 0
    py_total = 0

    for i, (magnitude, angle_deg) in enumerate(vectors):
        angle_rad = math.radians(angle_deg)
        px = magnitude * math.cos(angle_rad)
        py = magnitude * math.sin(angle_rad)
        px_total += px
        py_total += py

        steps.append(
            f"Vector {i+1}:\n"
            f"  → magnitude = {magnitude} kg·m/s\n"
            f"  → angle = {angle_deg}° = {angle_rad:.4f} rad\n"
            f"  → px = {magnitude} × cos({angle_deg}) = {px:.4f} kg·m/s\n"
            f"  → py = {magnitude} × sin({angle_deg}) = {py:.4f} kg·m/s\n"
        )

    magnitude_total = math.hypot(px_total, py_total)
    angle_total_rad = math.atan2(py_total, px_total)
    angle_total_deg = math.degrees(angle_total_rad)

    steps.append(
        f"\nTotal px = {px_total:.4f} kg·m/s\n"
        f"Total py = {py_total:.4f} kg·m/s\n"
        f"Net magnitude = √(px² + py²) = {magnitude_total:.4f} kg·m/s\n"
        f"Net angle = atan2(py, px) = {angle_total_deg:.2f}°\n"
        f"\n✅ Final Answer: Net momentum is {magnitude_total:.2f} kg·m/s at {angle_total_deg:.2f}°."
    )

    return "\n".join(steps)

if __name__ == "__main__":
    mcp.run(transport="stdio")
