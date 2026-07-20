import { useState } from "react";

function App() {

  const [file, setFile] = useState(null);
  const [uploadStatus, setUploadStatus] = useState("");

  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [agent, setAgent] = useState("");

  const [uploadLoading, setUploadLoading] = useState(false);
  const [chatLoading, setChatLoading] = useState(false);



  const uploadDocument = async () => {

    if (!file) {
      setUploadStatus("Please choose a file first.");
      return;
    }


    const formData = new FormData();

    formData.append(
      "file",
      file
    );


    setUploadLoading(true);
    setUploadStatus("Uploading...");


    try {

      const response = await fetch(
        "http://127.0.0.1:8000/upload/",
        {
          method: "POST",
          body: formData,
        }
      );


      const data = await response.json();


      if (!response.ok) {

        throw new Error(
          data.detail || "Upload failed"
        );

      }


      setUploadStatus(
        `Uploaded successfully: ${data.filename}`
      );


    } catch(error) {


      console.error(
        "Upload error:",
        error
      );


      setUploadStatus(
        `Upload failed: ${error.message}`
      );


    } finally {

      setUploadLoading(false);

    }

  };




  const askQuestion = async () => {


    if (!question.trim()) {

      setAnswer(
        "Please enter a question."
      );

      return;

    }



    setChatLoading(true);

    setAnswer(
      "Generating answer..."
    );

    setAgent("");



    try {


      const response = await fetch(
        "http://127.0.0.1:8000/chat",
        {
          method: "POST",

          headers: {
            "Content-Type": "application/json",
          },


          body: JSON.stringify({

            question: question

          }),

        }
      );



      const data = await response.json();



      if (!response.ok) {

        throw new Error(
          data.detail || "Request failed"
        );

      }



      setAgent(
        data.agent
      );


      setAnswer(
        data.answer
      );



    } catch(error) {


      console.error(
        "Chat error:",
        error
      );


      setAnswer(
        error.message
      );



    } finally {


      setChatLoading(false);


    }

  };




  return (

    <div className="app-shell">


      <h1>
        AI EPC Project Intelligence Platform
      </h1>


      <p>
        Upload engineering documents and ask
        project-related questions.
      </p>




      <div className="card">


        <h2>
          Upload Document
        </h2>



        <input

          type="file"

          onChange={(event)=>{

            setFile(
              event.target.files?.[0] || null
            );

            setUploadStatus("");

          }}

        />



        {
          file && (

            <p>
              Selected: {file.name}
            </p>

          )
        }




        <button

          onClick={uploadDocument}

          disabled={uploadLoading}

        >

          {
            uploadLoading
            ?
            "Uploading..."
            :
            "Upload"
          }

        </button>




        <p className="status">

          {uploadStatus}

        </p>



      </div>






      <div className="card">


        <h2>
          Ask AI Assistant
        </h2>



        <textarea

          rows="5"

          value={question}

          onChange={(event)=>
            setQuestion(
              event.target.value
            )
          }

          placeholder="Example: How to troubleshoot CrashLoopBackOff?"

        />



        <br />



        <button

          onClick={askQuestion}

          disabled={chatLoading}

        >

          {
            chatLoading
            ?
            "Thinking..."
            :
            "Ask"
          }


        </button>





        {
          agent && (

            <div className="answer">


              <h3>
                Agent:
              </h3>


              <p>
                {agent}
              </p>


            </div>

          )
        }





        {
          answer && (

            <div className="answer">


              <h3>
                Answer:
              </h3>


              <p>
                {answer}
              </p>


            </div>

          )
        }



      </div>




    </div>

  );

}


export default App;