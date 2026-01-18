import { useEffect, useState } from "react";
import SidebarConfig from "./components/SidebarConfig";
import ChatWindow from "./components/ChatWindow";
import { fetchProviders, fetchModels, fetchUsecases, sendChat } from "./api/client";

type Msg = { role: "user" | "assistant"; content: string };

export default function App() {
  const [providers, setProviders] = useState<string[]>([]);
  const [models, setModels] = useState<string[]>([]);
  const [usecases, setUsecases] = useState<string[]>([]);

  const [provider, setProvider] = useState("");
  const [model, setModel] = useState("");
  const [apiKey, setApiKey] = useState("");
  const [usecase, setUsecase] = useState("");
  const [tavilyApiKey, setTavilyApiKey] = useState("");


  const [threadId, setThreadId] = useState<string | null>(null);
  const [messages, setMessages] = useState<Msg[]>([]);
  const [input, setInput] = useState(""); 

  useEffect(() => {
    (async () => {
      setProviders(await fetchProviders());
      setUsecases(await fetchUsecases());
    })();
  }, []);

  useEffect(() => {
    if (!provider) return;
    (async () => {
      const ms = await fetchModels(provider);
      setModels(ms);
      setModel(ms[0] || "");
    })();
  }, [provider]);

  async function onSend() {
    if (!input.trim()) return;

    if (usecase === "web_search_chatbot" && !tavilyApiKey.trim()) {
  alert("Please enter your Tavily API key for Web Search usecase.");
  return;
}


    // add user msg
    const userMsg: Msg = { role: "user", content: input };
    setMessages(prev => [...prev, userMsg]);

    const payload = {
      provider,
      model,
      api_key: apiKey,
      usecase,
      thread_id: threadId,
      message: input,
      tavily_api_key: usecase === "web_search_chatbot" ? tavilyApiKey : null
    };

    setInput("");

    const res = await sendChat(payload);
    setThreadId(res.thread_id);

    const aiMsg: Msg = { role: "assistant", content: res.response };
    setMessages(prev => [...prev, aiMsg]);
  }

  return (
    <div style={{display:"flex", height:"100vh"}}>
      <SidebarConfig
        providers={providers}
        models={models}
        usecases={usecases}
        provider={provider}
        model={model}
        apiKey={apiKey}
        usecase={usecase}
        tavilyApiKey={tavilyApiKey}
        setProvider={setProvider}
        setModel={setModel}
        setApiKey={setApiKey}
        setUsecase={setUsecase}
        setTavilyApiKey={setTavilyApiKey}
      />

      <ChatWindow
        messages={messages}
        input={input}
        setInput={setInput}
        onSend={onSend}
      />
    </div>
  );
}
