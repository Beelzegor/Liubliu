/* Pasa el micrófono a 16 kHz, 16 bits, que es lo que pide Gemini */
class Micro extends AudioWorkletProcessor{
  constructor(){super();this.paso=sampleRate/16000;this.suma=0;this.n=0;this.falta=this.paso;this.b=new Int16Array(800);this.i=0}
  process(e){const c=e[0][0];if(!c)return true;
    for(const x of c){this.suma+=x;this.n++;this.falta--;if(this.falta<=0){const v=Math.max(-1,Math.min(1,this.suma/this.n));this.b[this.i++]=v<0?v*32768:v*32767;this.suma=0;this.n=0;this.falta+=this.paso;
      if(this.i===800){this.port.postMessage(this.b.buffer,[this.b.buffer]);this.b=new Int16Array(800);this.i=0}}}
    return true}}
registerProcessor("micro",Micro);
