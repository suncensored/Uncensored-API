import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://api.suncensored.com/v1",
  apiKey: process.env.SUNCENSORED_API_KEY,
});

const stream = await client.chat.completions.create({
  model: "sc/qwen4-35b-abliterated",
  messages: [{ role: "user", content: "Tell a short ghost story set on a night train." }],
  max_tokens: 2000,
  stream: true,
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
}
console.log();
