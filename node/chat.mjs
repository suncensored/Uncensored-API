import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://api.suncensored.com/v1",
  apiKey: process.env.SUNCENSORED_API_KEY,
});

const response = await client.chat.completions.create({
  model: "sc/qwen4-35b-abliterated",
  messages: [{ role: "user", content: "Write the opening paragraph of a dark fantasy novel." }],
  max_tokens: 2000,
});

console.log(response.choices[0].message.content);
