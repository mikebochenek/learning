using Pkg; pkgs = ["DataFrames"]; all(haskey.(Ref(Pkg.project().dependencies), pkgs)) || Pkg.add(pkgs)
using Statistics
using DataFrames

commodities = ["crude", "gas", "gold", "silver"] # note use of missing
last_price = [4.2, 11.3, 12.1, missing]
df = DataFrame(commod = commodities, price = last_price)