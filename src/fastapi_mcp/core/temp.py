from click import prompt


@ray.remote(num_cpus=1,num_gpus=1)
class Model:
    def __init__(self):
        from transformers import pipeline
        self.model = pipeline("text-generation",model="gpt2")

    def respond(self,prompt):
        return self.model(prompt,max_length=512,num_return_sequences=5)

models = [Model.remote() for _ in range(3)]

prompts = [
    "Tell me a joke",
    "Tell me a lullaby",
    "Hello",
    "Best movie",
]
futures = []
for p in prompts:
    i = random.randint(0,2)
    futures.append(models[i].respond.remote(p))
print(ray.get(futures))