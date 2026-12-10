---
{
 "title": "Autonomous Spin Qubit Tuning",
 "title_link": "https://huggingface.co/spaces/100enigma/quantum-dot-cartography",
 "role": "Independent Researcher",
 "period": "Oct 2025 – present",
 "focus": "Choosing which measurement to take next when tuning coupled quantum dots, so the device is mapped while it is measured.",
 "links": [
  [
   "Interactive demo",
   "https://huggingface.co/spaces/100enigma/quantum-dot-cartography"
  ]
 ],
 "relevant": {
  "Atoms & Bits": "Autonomous experimentation on a physical device.",
  "Biotrek": "Automated characterisation of nanoscale quantum devices."
 },
 "weight": 2,
 "media": [
  {
   "file": "m01.jpg",
   "caption": "The demo: tuning a quantum device by mapping it while it is measured."
  },
  {
   "file": "m02.jpg",
   "caption": "The active tuning loop: belief, acquire, read, update, then a plug-in decision."
  },
  {
   "file": "m03.jpg",
   "caption": "Two double quantum dots coupled through a cross capacitance."
  },
  {
   "file": "m04.jpg",
   "caption": "Disagreement, sensitivity and readout density, used to pick the next measurement."
  },
  {
   "file": "m05.jpg",
   "caption": "Active tuning against random and Sobol acquisition: parameter error, calibration and interval coverage by readings."
  },
  {
   "file": "m06.jpg",
   "caption": "Active tuning against black-box tuners: median margin and success rate by readings."
  },
  {
   "file": "m07.jpg",
   "caption": "With Andreas Wallraff at the 2026 Quantum Devices Workshop."
  }
 ],
 "build": {
  "render": "never",
  "list": "always"
 }
}
---
I call the method Active Cartographic Tuning (ACT). It was tested in simulation on 200 four-dot devices, 167 of which were reachable. ACT found the target in five readings in 98% of runs, against 22–52% for black-box tuners.

Two tests showed where it breaks. With an offset charge of ±0.5 e the success rate fell to 0.74 and 0.81, and a 10% error in the mutual capacitance broke the uncertainty calibration. The next step is hardware.