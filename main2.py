
from mip import *

m=mip.Model(sense=mip.MIN, solver_name=GRB)
c=[0.5, 0.35]
vincoli=[[0.8, 0.6], [1, 0.6], [0.8, 0.9]]
vcost=[2.8, 9, 10]
x=[m.add_var(var_type=mip.CONTINUOUS) for i in range(2)]
for i,v in enumerate(vincoli):
    m+=xsum(v[j]*x[j] for j in range(2))>=vcost[i]
m.objective=xsum(c[i]*x[i] for i in range(2))
s=m.optimize()
if s==OptimizationStatus.OPTIMAL:
    print(f"soluzione ottimale: {m.objective_value}")
    print(f"x1={x[0].x}, x2={x[1].x}")
else: print("Errore")