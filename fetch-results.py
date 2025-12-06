from qiskit_ibm_runtime import QiskitRuntimeService

JOB_ID = "d4pmj03her1c73baeje0"

service = QiskitRuntimeService()
job = service.job(JOB_ID)

print("Status:", job.status())

res = job.result()          # full PrimitiveResult
pub = res[0]                # SamplerPubResult
meas = pub.data.meas        # DataBin -> BitArray

counts = meas.get_counts()
print("GHZ measurement counts:")
print(counts)

# Optional: probabilities sorted
probs = {k: v/512 for k, v in counts.items()}
print("\nProbabilities:")
print(probs)
