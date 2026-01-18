const BASE_URL = "http://localhost:8000/api";

export async function fetchProviders(): Promise<string[]> {
  const res = await fetch(`${BASE_URL}/llms`);
  const data = await res.json();
  return data.providers;
}

export async function fetchModels(provider: string): Promise<string[]> {
  const res = await fetch(`${BASE_URL}/models?provider=${provider}`);
  const data = await res.json();
  return data.models;
}

export async function fetchUsecases(): Promise<string[]> {
  const res = await fetch(`${BASE_URL}/usecases`);
  const data = await res.json();
  return data.usecases;
}

export async function sendChat(payload: any) {
  const res = await fetch(`${BASE_URL}/chat`, {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify(payload)
  });
  return res.json();
}
