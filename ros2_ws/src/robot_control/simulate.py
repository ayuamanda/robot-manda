from pid import PID

pid = PID(kp=0.8, ki=1.5, kd=0.01, output_limit=105.0)
setpoint = 100.0
speed = 0.0
dt = 0.05

for step in range(101):
    output = pid.update(setpoint, speed, dt)
    speed += (output - speed) * dt / 0.5
    if step % 10 == 0:
        print(f"t={step * dt:.2f}s  speed={speed:.2f}  output={output:.2f}")
