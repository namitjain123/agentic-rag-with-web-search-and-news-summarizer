type Msg = { role: "user" | "assistant"; content: string };

type Props = {
  messages: Msg[];
  input: string;
  setInput: (v: string) => void;
  onSend: () => void;
};

export default function ChatWindow({messages, input, setInput, onSend}: Props) {
  return (
    <div style={{flex: 1, display:"flex", flexDirection:"column"}}>
      <div style={{flex: 1, padding: 16, overflowY:"auto"}}>
        {messages.map((m, idx) => (
          <div key={idx} style={{marginBottom: 10}}>
            <b>{m.role === "user" ? "You" : "AI"}:</b> {m.content}
          </div>
        ))}
      </div>

      <div style={{display:"flex", padding: 16, borderTop:"1px solid #ddd"}}>
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Enter your message..."
          style={{flex: 1, padding: 10}}
          onKeyDown={(e) => { if (e.key === "Enter") onSend(); }}
        />
        <button onClick={onSend} style={{marginLeft: 8, padding: "10px 16px"}}>
          Send
        </button>
      </div>
    </div>
  );
}
