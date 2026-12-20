"""Planar 2-link arm in MuJoCo. Decoded class probabilities set the reaching goal (a soft mixture of 4 targets)."""
from __future__ import annotations

import numpy as np

ARM_XML = """
<mujoco model="reacher2d">
  <compiler angle="radian"/>
  <option timestep="0.005" gravity="0 0 0"/>
  <worldbody>
    <body name="upper" pos="0 0 0">
      <joint name="shoulder" type="hinge" axis="0 0 1" damping="0.5"/>
      <geom type="capsule" fromto="0 0 0 0.3 0 0" size="0.02" mass="1"/>
      <body name="fore" pos="0.3 0 0">
        <joint name="elbow" type="hinge" axis="0 0 1" damping="0.5" range="-2.8 2.8" limited="true"/>
        <geom type="capsule" fromto="0 0 0 0.25 0 0" size="0.02" mass="0.7"/>
        <site name="hand" pos="0.25 0 0" size="0.02"/>
      </body>
    </body>
  </worldbody>
  <actuator>
    <motor joint="shoulder" gear="1" ctrlrange="-5 5" ctrllimited="true"/>
    <motor joint="elbow" gear="1" ctrlrange="-5 5" ctrllimited="true"/>
  </actuator>
</mujoco>
"""

L1, L2 = 0.3, 0.25
# left hand, right hand, feet, tongue -> left, right, down, up
TARGETS = np.array([[-0.25, 0.30], [0.25, 0.30], [0.0, 0.15], [0.0, 0.50]])


def ik(p):
    x, y = p
    d = np.clip((x * x + y * y - L1 ** 2 - L2 ** 2) / (2 * L1 * L2), -1, 1)
    q2 = np.arccos(d)
    q1 = np.arctan2(y, x) - np.arctan2(L2 * np.sin(q2), L1 + L2 * np.cos(q2))
    return np.array([q1, q2])


class Arm:
    def __init__(self, kp: float = 40.0, kd: float = 4.0):
        import mujoco

        self.mj = mujoco
        self.model = mujoco.MjModel.from_xml_string(ARM_XML)
        self.data = mujoco.MjData(self.model)
        self.kp, self.kd = kp, kd

    def reset(self):
        self.mj.mj_resetData(self.model, self.data)
        self.data.qpos[:] = ik(np.array([0.0, 0.3]))  # start in the centre
        self.mj.mj_forward(self.model, self.data)

    def hand(self):
        return self.data.site("hand").xpos[:2].copy()

    def reach(self, probs: np.ndarray, seconds: float = 1.5):
        """Drive the hand to sum_k p_k * target_k with joint-space PD control; returns final hand position."""
        goal = probs @ TARGETS
        q_goal = ik(goal)
        self.reset()
        for _ in range(int(seconds / self.model.opt.timestep)):
            q, dq = self.data.qpos, self.data.qvel
            self.data.ctrl[:] = self.kp * (q_goal - q) - self.kd * dq
            self.mj.mj_step(self.model, self.data)
        return self.hand()


def softmax(z, temp: float = 1.0):
    z = np.asarray(z, float) / temp
    z = z - z.max(-1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(-1, keepdims=True)


def evaluate_reaching(scores: np.ndarray, y: np.ndarray, tol: float = 0.05, temp: float = 0.1):
    """scores: (trials, 4) decoder outputs (ridge decision values, roughly in [-1, 1]; temp 0.1 makes a confident
    decoder drive the hand close to one target while an unsure one ends between targets). Success = hand ends within `tol` metres of the true target."""
    arm = Arm()
    P = softmax(scores, temp)
    errs = np.array([np.linalg.norm(arm.reach(p) - TARGETS[c]) for p, c in zip(P, y)])
    return {"reach_success": float((errs < tol).mean()), "reach_error_mean_m": float(errs.mean())}
