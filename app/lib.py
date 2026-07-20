#load legal llama
from llama_cpp import Llama

llm = Llama.from_pretrained(
	repo_id="simmo/legal-llama-3",
	filename="legal-llama-3-unsloth.Q4_K_M.gguf",
)

output = llm(
	"Once upon a time,",
	max_tokens=512,
	echo=True
)
print(output)

''' 
llama-ccp-python
uvicorn
fastapi[standard]
'''