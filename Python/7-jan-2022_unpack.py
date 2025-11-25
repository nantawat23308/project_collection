def total(galleons, sickles, knuts):
    return (galleons*17 + sickles)*29 + knuts

coin = [134,324,23]
#coin = {"galleons": 199, "sickles":122, "knuts": 311}
print(total(*coin), "baht")
    #* for unpack
    
    # coin = {galleons: 199, sickles:122, knuts: 311}
    # **coin for unpack dictinary