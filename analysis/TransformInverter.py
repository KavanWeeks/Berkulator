import numpy as np

def invtransform(T):
    R = T[:3, :3]
    t = T[:3, 3]

    Rinv =  np.linalg.inv(R)

    T_inv = np.eye(4)
    T_inv[:3, :3] = Rinv
    T_inv[:3, 3]  = - Rinv @ t
    return T_inv


