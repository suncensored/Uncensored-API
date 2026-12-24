// List uncensored models with their current prices. No API key and no packages needed (Node.js >= 18).

const response = await fetch("https://api.suncensored.com/v1/models", {
  headers: { "User-Agent": "suncensored-examples" },
});

if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${response.statusText}`);
}

const { data: models } = await response.json();

for (const model of models) {
  if (model.uncensored && model.type === "chat") {
    const price = model.pricing;
    console.log(
      `${model.id.padEnd(45)} $${price.prompt_per_million_usd.toFixed(2)} in / $${price.completion_per_million_usd.toFixed(2)} out per 1M tokens`
    );
  }
}
