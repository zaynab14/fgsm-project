"use client";

import { useState } from "react";
import "../styles/fgsm.css";


interface AttackResult {
  clean_prediction: number;
  adversarial_prediction: number;
  adversarial_image: string;
  attack_success: boolean;
}


export default function Home() {

  const [file, setFile] = useState<File | null>(null);

  const [epsilon, setEpsilon] = useState<number>(0.3);

  const [result, setResult] = useState<AttackResult | null>(null);

  const [originalImage, setOriginalImage] = useState<string | null>(null);

  const [fileName,setFileName] = useState("No file chosen");

  // Handle image selection
const handleFileChange = (event: any) => {

const selectedFile = event.target.files[0];

if(!selectedFile){

setFileName("No file chosen");

return;

}

setFile(selectedFile);

setOriginalImage(URL.createObjectURL(selectedFile));

setFileName(selectedFile.name);

};



  // Call FastAPI Backend
  const runAttack = async () => {

    if (!file) {

      alert("Please upload an image");

      return;

    }

    const formData = new FormData();

    formData.append("file", file);


    const response = await fetch(

      `http://http://13.60.229.46:8000/attack?epsilon=${epsilon}`,

      {
        method: "POST",
        body: formData
      }

    );


    const data = await response.json();

    setResult(data);

  };



  return (

  <>

  {/* Animated Background */}

  <div className="bg"></div>
  <div className="bg bg2"></div>
  <div className="bg bg3"></div>



  {/* HEADER NAVBAR */}

  <div className="navbar">

    <div className="navTitle">

      FGSM ADVERSARIAL ATTACK 

    </div>

  </div>



  <div className="container">


  <p className="subtitle">

  Test neural network robustness using FGSM adversarial attack

  </p>



  {/* Upload Card */}

  <div className="card">


  <div className="uploadBox">

  Upload Image

  </div>


  <br/>


  {/* Custom File Button */}

  <label className="fileButton">

  Choose File

  <input
  type="file"
  accept="image/png,image/jpeg"
  onChange={handleFileChange}
  style={{display:"none"}}
  />

  </label>
  <p style={{marginTop:"10px",fontWeight:"bold",color:"#333"}}>
  {fileName}
  </p>

  <br/><br/>


  <h3>Epsilon: {epsilon}</h3>

  <input
  className="slider"
  type="range"
  min="0"
  max="0.5"
  step="0.01"
  value={epsilon}
  onChange={(e)=>setEpsilon(parseFloat(e.target.value))}
  />


  <br/><br/>


  <button
  className="button"
  onClick={runAttack}
  >

  Run FGSM Attack

  </button>

  </div>



  {/* Results Section */}

  {result && (

  <div className="resultsCard">

  <h2>Results</h2>


  <div className="predictions">

  <div className="predBox">

  Clean Prediction

  <h2>

  {result.clean_prediction}

  </h2>

  </div>



  <div className="predBox">

  Adversarial Prediction

  <h2>

  {result.adversarial_prediction}

  </h2>

  </div>

  </div>



  <h3>

  Attack Success:

  <span style={{

  color: result.attack_success ? "green":"red",

  marginLeft:"10px"

  }}>

  {result.attack_success ? "YES":"NO"}

  </span>

  </h3>



  <div className="images">


  <div>

  <h3>Original</h3>

  {originalImage && (

  <img
  src={originalImage}
  className="image"
  />

  )}

  </div>



  <div>

  <h3>Adversarial</h3>

  <img
  src={`data:image/png;base64,${result.adversarial_image}`}
  className="image"
  />

  </div>


  </div>


  </div>

  )}


  </div>

  </>

  );

}