import ChatBox from "../components/ChatBox";
import FileUpload from "../components/FileUpload";
import SummaryBox from "../components/SummaryBox";

export default function Home() {
  return (
    <div className="container">
      <h1 className="title">Helpdesk AI Agent</h1>
      <div className="grid">
        <div className="card">
          <FileUpload />
        </div>
        <div className="card">
          <SummaryBox />
        </div>
      </div>
      <div className="card">
        <ChatBox />
      </div>
    </div>
  );
}


