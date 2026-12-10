import itertools
import math

def rows(dataset):
    dims=dataset["id"]
    sizes=dataset["size"]
    if len(dims)!=len(sizes) or len(set(dims))!=len(dims):
        raise ValueError("Invalid dimensions")
    axes=[]
    for dim,size in zip(dims,sizes):
        idx=dataset["dimension"][dim]["category"]["index"]
        if isinstance(idx,dict):
            if sorted(idx.values())!=list(range(size)):
                raise ValueError("Invalid category index")
            idx=sorted(idx,key=idx.get)
        if len(idx)!=size or len(set(idx))!=size:
            raise ValueError("Invalid category count")
        axes.append(idx)
    values=dataset["value"]
    count=math.prod(sizes)
    if isinstance(values,list) and len(values)!=count:
        raise ValueError("Invalid value count")
    if isinstance(values,dict) and any(not k.isdigit() or int(k)>=count for k in values):
        raise ValueError("Invalid sparse index")
    status=dataset.get("status",{})
    for i,coords in enumerate(itertools.product(*axes)):
        value=values.get(str(i)) if isinstance(values,dict) else values[i]
        flag=status.get(str(i)) if isinstance(status,dict) else status[i] if isinstance(status,list) else status
        yield {"coordinates":dict(zip(dims,coords)),"value":value,"status":flag}
