type Props = {
  providers: string[];
  models: string[];
  usecases: string[];

  provider: string;
  model: string;
  apiKey: string;
  usecase: string;
  tavilyApiKey: string;                 // ✅ add
  setTavilyApiKey: (v: string) => void; // ✅ add


  setProvider: (v: string) => void;
  setModel: (v: string) => void;
  setApiKey: (v: string) => void;
  setUsecase: (v: string) => void;
};

export default function SidebarConfig(props: Props) {
  return (
    <div style={{width: 280, padding: 16, borderRight: "1px solid #ddd"}}>
      <h3>Config</h3>

      <label>LLM Provider</label>
      <select
        value={props.provider}
        onChange={(e) => props.setProvider(e.target.value)}
        style={{width:"100%", marginBottom: 12}}
      >
        <option value="">Select</option>
        {props.providers.map(p => <option key={p} value={p}>{p}</option>)}
      </select>

      <label>Model</label>
      <select
        value={props.model}
        onChange={(e) => props.setModel(e.target.value)}
        style={{width:"100%", marginBottom: 12}}
      >
        <option value="">Select</option>
        {props.models.map(m => <option key={m} value={m}>{m}</option>)}
      </select>

      <label>API Key</label>
      <input
        type="password"
        value={props.apiKey}
        onChange={(e) => props.setApiKey(e.target.value)}
        style={{width:"100%", marginBottom: 12}}
      />

      <label>Usecase</label>
      <select
        value={props.usecase}
        onChange={(e) => props.setUsecase(e.target.value)}
        style={{width:"100%", marginBottom: 12}}
      >
        <option value="">Select</option>
        {props.usecases.map(u => <option key={u} value={u}>{u}</option>)}
      </select>
      {props.usecase === "web_search_chatbot" && (
  <>
    <label>Tavily API Key</label>
    <input
      type="password"
      value={props.tavilyApiKey}
      onChange={(e) => props.setTavilyApiKey(e.target.value)}
      placeholder="tvly-..."
      style={{ width: "100%", marginBottom: 12 }}
    />
    <div style={{ fontSize: 12, color: "#666", marginBottom: 12 }}>
      Required only for Web Search usecase.
    </div>
  </>
)}

    </div>
  );
}
