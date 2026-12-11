from raft_sim import Cluster

print("=== Control: 3 nodes, 1 failed (quorum of 2 still possible) ===")
c = Cluster(3, 7)
c.crash(2)
c.run(1500)
print("Leader:", c.leader())
c.submit("test")
c.run(500)
print("Committed commands:", c.commandes_validees())

print()
print("=== Step 5: 3 nodes, 2 failed (no quorum possible) ===")
c = Cluster(3, 7)
c.crash(1)
c.crash(2)
c.run(5000)
print("Leader:", c.leader())
print("Submit result:", c.submit("test"))
print("Committed commands:", c.commandes_validees())
for nd in c.noeuds:
    print("N%d alive=%s state=%s term=%d log=%s" % (nd.i, nd.vivant, nd.etat, nd.terme, nd.journal))
print("Safety violations:", c.invariants() or "none")
