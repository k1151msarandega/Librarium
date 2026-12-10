import json, os, shutil, sys, re
sys.path.insert(0,'/home/claude/audit')
import extract
from PIL import Image, ImageFilter, ImageDraw
KP='/home/claude/work/kp'
C=KP+'/content'
M=json.load(open('/home/claude/audit/mapping.json'))
sets={e['heading']:e['media'] for v in M.values() for e in v}
def S(prefix): 
    for k,v in sets.items():
        if k.startswith(prefix): return v
    raise KeyError(prefix)
def full(h):
    for k in extract.idx:
        if k.startswith(h): return extract.idx[k]
    raise KeyError(h)

def q(s): return json.dumps(s,ensure_ascii=False)
def fm(d):
    return '---\n'+json.dumps(d,ensure_ascii=False,indent=1)+'\n---\n'

def prep(src,dst,blur=None,crop_top=None):
    ext=os.path.splitext(src)[1].lower()
    if ext=='.gif':
        shutil.copy(src,dst.rsplit('.',1)[0]+'.gif'); return os.path.basename(dst.rsplit('.',1)[0]+'.gif')
    im=Image.open(src).convert('RGB')
    if crop_top: im=im.crop((0,int(im.height*crop_top),im.width,im.height))
    if blur:
        cx,cy,r=blur; w,h=im.size
        box=(int((cx-r)*w),int((cy-r*1.3)*h),int((cx+r)*w),int((cy+r*1.3)*h))
        reg=im.crop(box).filter(ImageFilter.GaussianBlur(max(w,h)//60))
        mask=Image.new('L',reg.size,0);ImageDraw.Draw(mask).ellipse((0,0)+reg.size,fill=255)
        im.paste(reg,box[:2],mask)
    im.thumbnail((1600,1600))
    dst=dst.rsplit('.',1)[0]+'.jpg'
    im.save(dst,quality=84)
    return os.path.basename(dst)

def clear(sec):
    p=f'{C}/{sec}'
    for d in os.listdir(p):
        if os.path.isdir(f'{p}/{d}'): shutil.rmtree(f'{p}/{d}')

def entry(sec,slug,weight,meta,body='',media=(),render=False):
    d=f'{C}/{sec}/{slug}'; os.makedirs(d,exist_ok=True)
    ml=[]
    for i,it in enumerate(media):
        src,cap=it[0],it[1]; opts=it[2] if len(it)>2 else {}
        f=prep(full(src),f'{d}/m{i+1:02d}.jpg',**opts)
        ml.append({'file':f,'caption':cap})
    meta=dict(meta); meta['weight']=weight; meta['media']=ml
    if not render: meta['build']={'render':'never','list':'always'}
    open(f'{d}/index.md','w').write(fm(meta)+body)

for s in ['research-publications','professional-experience','builds-hackathons','scientific-engagement']: clear(s)

W=S('BQP'); SP=S('Ultrafast'); SS=S('“Quantum'); MM=S('Multiscale'); VQ=S('Variational'); PA=S('Partnership')
def pick(lst,*ix): return [lst[i-1] for i in ix]
R='research-publications'
# --- WISER
entry(R,'wiser',1,{
 'title':'BQP and the Washington Institute for STEM, Entrepreneurship and Research (WISER)',
 'org_links':[['BQP','https://www.bqpsim.com/'],['WISER','https://www.thewiser.org/']],
 'role':'Quantum Solutions Research Fellow','period':'Dec 2025 – present',
 'focus':'Quantum simulation for mission-critical applications.',
 'links':[['Coauthored paper: Quaternionic geometric framework for viscous vorticity and coherent structure formation in nonlinear flows','https://www.sciencedirect.com/science/article/abs/pii/S0960077926005114?via%3Dihub']],
 'relevant':{'Atoms & Bits':'Simulating physical systems with tensor-network and quantum methods.'}},
 'I develop hybrid tensor-network and quantum simulation algorithms for computational fluid dynamics. Part of this is an operator compilation pipeline that rewrites a flow problem in forms that matrix product states and operators can handle. I am also designing a curriculum on AI for quantum hardware design and autonomous experimentation.\n\nThe fellowship grew out of the WISER 2025 hackathon project, [Eigenflow](/builds-hackathons/eigenflow/).',
 media=[(pick(W,11)[0],'Fluent CFD computation of a plane. Image: [Ansys](https://ansys.synopsys.com/ko-kr/blog/new-era-ansys-fluent-computations)')],render=False)
# --- Autonomous
entry(R,'autonomous-spin-qubit-tuning',2,{
 'title':'Autonomous Spin Qubit Tuning','title_link':'https://huggingface.co/spaces/100enigma/quantum-dot-cartography',
 'role':'Independent Researcher','period':'Oct 2025 – present',
 'focus':'Choosing which measurement to take next when tuning coupled quantum dots, so the device is mapped while it is measured.',
 'links':[['Interactive demo','https://huggingface.co/spaces/100enigma/quantum-dot-cartography']],
 'relevant':{'Atoms & Bits':'Autonomous experimentation on a physical device.','Biotrek':'Automated characterisation of nanoscale quantum devices.'}},
 'I call the method Active Cartographic Tuning (ACT). It was tested in simulation on 200 four-dot devices, 167 of which were reachable. ACT found the target in five readings in 98% of runs, against 22–52% for black-box tuners.\n\nTwo tests showed where it breaks. With an offset charge of ±0.5 e the success rate fell to 0.74 and 0.81, and a 10% error in the mutual capacitance broke the uncertainty calibration. The next step is hardware.',
 media=[(pick(W,1)[0],'The demo: tuning a quantum device by mapping it while it is measured.'),
 (pick(W,2)[0],'The active tuning loop: belief, acquire, read, update, then a plug-in decision.'),
 (pick(W,3)[0],'Two double quantum dots coupled through a cross capacitance.'),
 (pick(W,4)[0],'Disagreement, sensitivity and readout density, used to pick the next measurement.'),
 (pick(W,5)[0],'Active tuning against random and Sobol acquisition: parameter error, calibration and interval coverage by readings.'),
 (pick(W,6)[0],'Active tuning against black-box tuners: median margin and success rate by readings.'),
 (pick(W,9)[0],'With Andreas Wallraff at the 2026 Quantum Devices Workshop.')])
# --- Spin lab
entry(R,'ultrafast-spintronics-lab',3,{
 'title':'Ultrafast Spintronics Lab','title_link':'https://sites.google.com/view/spin-lab/home?authuser=0',
 'role':'Undergraduate Researcher','period':'Aug 2023 – Jan 2025',
 'people':[['Advisor: ',[['Dr Weigang Wang','https://physics.arizona.edu/people/weigang-wang']]]],
 'focus':'Spin-related phenomena in various materials at the nanoscale and in reduced dimensions.',
 'relevant':{'Biotrek':'Spintronic memory devices, the same family as spin-orbit-torque switching for energy-efficient hardware.','Camera Culture':'Optical (MOKE) measurement of magnetic devices.'}},
 'I worked on spintronic memory devices: PtMn-based spin-orbit-torque magnetic tunnel junctions, measured with MOKE and TMR, with LabVIEW automation. The work covered nanoscale fabrication of 3–10 nm films, X-ray reflectivity and diffraction to check the materials, and debugging a probing and wiring fault that was hiding a high TMR signal.\n\nThe automated MOKE stage I built here is on the [Builds & Hackathons](/builds-hackathons/) page.',
 media=[(pick(SP,1)[0],'In the cleanroom.'),(pick(SP,2)[0],'A vacuum chamber.'),(pick(SP,3)[0],'A thin-film sample.'),(pick(SP,4)[0],'Inside a vacuum chamber.'),(pick(SP,5)[0],'A sample on a probe stage.'),(pick(SP,6)[0],'Resistance readings logged by hand for a sample bar.'),(pick(SP,7)[0],'Devices on a chip, seen under the probe-station microscope.'),(pick(SP,8)[0],'The probe station.'),(pick(SP,9)[0],'Probing devices on a chip.'),(pick(SP,10)[0],'Certificate: Fast Track: Semiconductor Manufacturing, University of Arizona, Nov 2024.')])
# --- Summer school
entry(R,'quantum-chips-summer-school',4,{
 'title':'“Quantum + Chips” Summer School','title_link':'https://sites.google.com/umn.edu/quantum/home',
 'role':'Admittee','period':'Summer 2023',
 'people':[['Advisors: ',[['Dr Tony Low','https://cse.umn.edu/ece/tony-low'],['Dr Steve Koester','https://cse.umn.edu/dsi/steven-koester'],['Dr Young Duck Kim','https://khu.elsevierpure.com/en/persons/youngduck-kim/']]]],
 'focus':'A deep dive into the future of semiconductor technologies.'},'',
 media=[(SS[0],'In the cleanroom.'),(SS[1],'Hard-drive platters on display.'),(SS[2],'A patterned copper board.'),(SS[3],'Cabling on a measurement system.'),(SS[4],'In a research lab.',{'blur':(0.43,0.57,0.06)}),(SS[5],'A tool seen through the cleanroom window.'),(SS[6],'A glass vacuum tube.'),(SS[7],'Lecture: fabrication of graphene nanoribbon transistors.'),(SS[8],'Lecture: quantum versus quantum-inspired computing.'),(SS[9],'Lecture: the semiconductor manufacturing process.'),(SS[10],'Lecture: the spin-polarised tunnelling problem.')])
# --- M2D
entry(R,'m2d-lab',5,{
 'title':'Multiscale Advanced Materials Design (M2D) Lab','title_link':'https://sites.google.com/view/heejeongkim/about?authuser=0',
 'role':'Undergraduate Researcher','period':'May 2023 – Sept 2024',
 'people':[['Advisors: ',[['Dr Hee-Jeong Kim','https://caem.engineering.arizona.edu/faculty-staff/faculty/hee-jeong-kim'],['Dr Angelina Anani','https://mining.arizona.edu/faculty-staff/faculty/angelina-anani']]]],
 'focus':'Multiscale chemo-mechanical characterisation, machine learning and digital fabrication.',
 'links':[['Coauthored: A Comparative Exploration of Machine Learning Techniques for Compressive Strength Prediction in Copper Mine Tailing Concretes','https://link.springer.com/article/10.1007/s42461-025-01250-z']],
 'relevant':{'Atoms & Bits':'Machine learning on materials data.'}},
 'I implemented and benchmarked machine-learning models, including CatBoost, to predict the compressive strength of sustainable concrete in which copper mine tailings partly replace fine aggregate. I also built the data-integration pipeline that brought the lab’s measurements together, and the work became the paper linked above.',
 media=[(MM[0],'A concrete sample in a test fixture.'),(MM[1],'An experimental vacuum system.'),(MM[2],'Developing the models in Google Colab.',{'crop_top':0.2})])
# --- VQC
entry(R,'variational-quantum-classifiers',6,{
 'title':'Variational Quantum Classifiers','role':'Class project','period':'2025',
 'focus':'Quantum variational classifiers on large and complex datasets, benchmarked against classical machine learning for accuracy, scalability and computational efficiency.',
 'links':[['APS Doc Brown Future of Physics Days Travel Grant','']]},
 'The project was recognised with an APS Doc Brown Future of Physics Days Travel Grant and presented at the 2025 APS Global Physics Summit.',
 media=[(VQ[0],'Presenting at the 2025 APS Global Physics Summit.'),(VQ[1],'PCA projections of the datasets.'),(VQ[2],'Accuracy by dataset and algorithm.')])
# --- PACT
entry(R,'pact',7,{
 'title':'Partnership for Proactive Cybersecurity Training (PACT)','title_link':'https://pact.arizona.edu/',
 'role':'Pre-Baccalaureate Researcher','period':'Summer 2020','people':[['Advisor: ',[['Quyet Van Nguyen','']]]],
 'focus':'Modelled and evaluated secure communication protocols between distributed network nodes in the NS-3 network simulator.'},'',
 media=[(PA[0],'Certificate of participation, PACT 2020.')])

# --- Professional
P='professional-experience'
entry(P,'quantrolox',1,{
 'title':'Quantum EDGE Academy (QuantrolOx)','role':'Quantum Hardware Content Contributor','period':'July 2025 – present',
 'people':[['Supervisor: ',[['Jonathan Dexter','https://www.linkedin.com/in/jonathan-dexter-bb29911b2/']]]],
 'focus':'Educational content for a hands-on platform that teaches quantum hardware skills through simulated laboratories.',
 'skills':'Quantum computing · Scientific writing · Curriculum development · Quantum hardware · Technical education · Superconducting qubits'},
 'Quantum EDGE Academy runs on QuantrolOx’s Quantum EDGE measurement and automation software. I develop learning materials that help students and early-career researchers understand quantum hardware, experimental workflows and the measurement techniques used in quantum computing laboratories.',
 media=[(S('Quantum EDGE')[0],'QuantrolOx')],render=False)
entry(P,'inov',2,{
 'title':'INOV Inc.','role':'Optical Research Engineer Intern','period':'Mar 2025 – Jan 2026',
 'people':[['Supervisor: ',[['Fred Bushroe','https://www.linkedin.com/in/inov1/']]]],
 'focus':'A novel optical sensing platform: fibre-coupled laser diodes and the optomechanics around them.',
 'skills':'Optomechanics · Optical design · CAD · FEA · DOE · Laser systems · Fibre optics',
 'relevant':{'Camera Culture':'Optical sensing hardware, laser and fibre systems.'}},
 'I integrated custom-wavelength laser diodes into fibre-coupled optical systems and supported the optomechanical design and analysis. That meant designing optical assemblies in CAD, evaluating precision-mirror distortion with finite-element analysis (with physics-informed neural-network surrogates for the same problem), and using Design of Experiments to optimise UV-curable optical formulations for visibility-critical sensing.',
 media=[(S('INOV')[0],'INOV Inc.')])

# --- Builds
B='builds-hackathons'
entry(B,'quantum-nhodo',1,{
 'title':'Quantum Nhodo','title_link':'https://qollab.xyz/u/vanilla-plasma/quantum-nhodo',
 'role':'Quantum Ramsey interferometry reimagined as the Zimbabwean game of Nhodo','period':'Qollab × IonQ 2026',
 'awards':['🥉 Bronze Medal','Best of Quantum Playground','Best Documentation Award (LATAM Quantum Node)'],
 'people':[['Teammates: ',[['My grandmothers, Belania and Magret','']]]],
 'embeds':['https://drive.google.com/file/d/1I9OKb4byk9bAwSPx7se1Ckdb6Dxsyhl7/preview','https://www.youtube.com/embed/A8bqoTsP3PU']},'',render=True)
entry(B,'eigenflow',2,{
 'title':'Eigenflow','title_link':'https://github.com/k1151msarandega/Quantum-Algorithm-as-a-PDE-Solver-for-Computational-Fluid-Dynamics-CFD-',
 'role':'Hydrodynamic Schrödinger equation approach to solving the 1D viscous Burgers’ equation','period':'WISER 2025',
 'awards':['🥇 Best Research Project'],
 'people':[['Teammates: ',[['Luis Gerardo Ayala Bertel','https://www.linkedin.com/in/luis-gerardo-ayala-bertel/'],['Islam M. Albazlamit','https://www.linkedin.com/in/islambzl/']]]],
 'links':[['Publication: Quaternionic geometric framework for viscous vorticity and coherent structure formation in nonlinear flows','https://www.sciencedirect.com/science/article/abs/pii/S0960077926005114?via%3Dihub'],['Challenge statement: Quantum PDE Solver for CFD, Summer Program 2025','https://www.thewiser.org/learn/summer-program-2025/bqp-2025-industry-challenge']],
 'vertical':True},'',
 media=[(h,c) for h,c in zip(S('Eigenflow'),['Team and title slide.','Our solution: the four-step mapping and quantum circuit.','Results: Burgers’ solution and velocity gradients.','Results: full scope of results capture.'])],render=True)
entry(B,'international-physicists-tournament',3,{
 'title':'International Physicists’ Tournament (IPT)','title_link':'https://iptnet.info/',
 'role':'Experimental STEM and scientific debate tournament','period':'Team USA 2024, 2025',
 'awards':['🥈 United States IPT, 2023','🥈 United States IPT, 2024','Semifinalist, IPT 2024, Zürich'],
 'people':[['Patrons: ',[['Manolis Drimalas','https://tap.arizona.edu/person/emmanouil-drimalas'],['Dr Joe Haley','https://www.linkedin.com/in/joe-haley-a5538b51/'],['Dr Rosty Martinez Duque','https://www.linkedin.com/in/rosty-martinez-duque-a7b26240/']]],['Sponsor: ',[['Charles Lyons','https://www.linkedin.com/in/chip-lyons/']]]]},'',
 media=[(h,c) for h,c in zip([S('International')[i-1] for i in (3,2,7,4,8,11,12,5,6)],['ETH Zürich with the other teams.','Team USA at ETH Zürich.','Team USA.','At the CERN Science Gateway.','Presenting to the jury.','Taking questions from the jury.','All the teams.','Preparing an experiment.','Experiment preparation.'])],render=True)
entry(B,'auto-moke',4,{
 'title':'Auto-MOKE','title_link':'https://scaniverse.com/scan/ckay5cqt3w7ryz7e',
 'role':'Automating a magneto-optic Kerr effect (MOKE) stage with Arduino','period':'Wang Spin Lab, 2024',
 'links':[['View the Gaussian splat scene','https://scaniverse.com/scan/ckay5cqt3w7ryz7e']]},
 'As an undergraduate researcher, I was often frustrated by the inefficiencies in cutting-edge experimentation. In this case, it was spintronics research.\n\nWe used MOKE to observe, map and time-resolve electron spin polarisation, which often involved manually aligning a laser, orienting a magnet, and moving a sample across a stage about half a centimetre at a time. It became a clear automation use case for me, and while this was not in the lab’s priorities, the time I spent in that lab basement sparked an interest in physical AI and automated experimentation.\n\nI immortalised that formative experience as a Gaussian splat scene you can view.',
 media=[(h,'Gaussian splat of the automated MOKE stage.') for h in pick(S('Auto-MOKE'),1,4,5)],render=True)

# --- Scientific engagement
E='scientific-engagement'
SE=S('Reflecting'); SF=S('Shaping'); SA=S('Making'); RB=S('Rebranding'); MN=S('Mentoring')
def para(*p): return '\n\n'.join(p)
entry(E,'diffie-hellman',1,{'title':'Reflecting on the Wisdom of Foolishness','role':'“Our shared future” | 2026','period':'Project Manager and Lead Ambassador, Diffie-Hellman 50th anniversary',
 'people':[['Working under: ',[['Mei Lin Fung','https://www.linkedin.com/in/meilinfung/']]]]},
 para('I serve as Project Manager and Lead Ambassador for the global 50th anniversary celebration of the Diffie-Hellman key exchange, working under the leadership of [Mei Lin Fung](https://www.linkedin.com/in/meilinfung/), Vice Chair of the UN AI for Good initiative. My role involves translating a broad strategic vision into an executable programme, coordinating stakeholders across academia, industry and civil society while helping shape the initiative’s messaging, partnerships and public engagement strategy. A central goal is to connect the historical significance of modern cryptography with contemporary conversations about quantum computing, artificial intelligence, digital public infrastructure, trust, privacy and societal resilience.','In addition to managing sponsorship development and institutional partnerships, I collaborate with researchers, technologists and organisational leaders to develop a flagship global event and supporting initiatives. This has included engagement with representatives from ACM, Stanford University and other institutions. I am also contributing to a knowledge-sharing platform that captures perspectives on how AI and digital technologies are reshaping everyday life.'),
 media=[(SE[0],'The Diffie-Hellman 50th anniversary global celebration.'),(SE[1],'Public interest technology.')])
entry(E,'space-future',2,{'title':'Shaping Arizona’s Space Future','role':'“Soaring to New Frontiers” | 2025','period':'Paragon Science, Tech Policy Fellow',
 'links':[['Paragon project page','https://www.paragonfellowship.org/projects/strengthening-arizona%27s-space-industry']]},
 para('As a [Paragon Science, Tech Policy Fellow](https://www.paragonfellowship.org/projects/strengthening-arizona%27s-space-industry), I contributed to a policy research project examining how to strengthen Arizona’s position in the growing space economy. Working with a multidisciplinary team, I researched the state’s aerospace and defence ecosystem, analysed industry challenges and opportunities, and helped develop recommendations on workforce development, innovation, supplier networks, public-private partnerships and stakeholder engagement. The project produced a literature review and policymaker-facing materials to support long-term planning for Arizona’s space sector.','I also attended discussions with members of the Arizona Space Commission, policymakers and industry stakeholders. Seeing how technical expertise, economic development and public policy meet broadened my view beyond engineering problems alone.'),
 media=[(SF[0],'Space telescope model on display.'),(SF[1],'Spacecraft model on display.'),(SF[2],'A missile in its silo.'),(SF[3],'With AZ Space Commissioner Dr Erika Hamden.')])
entry(E,'spatial-ai',3,{'title':'Making the Case for Spatial AI','role':'“You’ll Feel Spatial. We Promise.” | 2025','period':'Gracia AI at AWE 2025',
 'links':[['Gracia AI','https://gracia.ai/'],['Augmented World Expo 2025','https://www.awexr.com/usa-2025/']],
 'relevant':{'Camera Culture':'4D Gaussian splatting: reconstructing scenes from camera captures.'}},
 para('As a physics tutor and supplemental instruction leader, I regularly reviewed and gave feedback on augmented and virtual reality (AR and VR) educational tools. For my Bachelor’s thesis I investigated the compute, latency, bandwidth and memory trade-offs of real-time virtual reality pipelines using 4D Gaussian Splatting. I had so much fun working out how to represent complex engineering environments in virtual space without expensive motion-capture or camera-array systems that I accepted an opportunity to represent [Gracia AI](https://gracia.ai/) at the [2025 Augmented World Expo (AWE)](https://www.awexr.com/usa-2025/).','Gracia develops world-reconstruction technology that turns multi-camera captures into photorealistic, free-viewpoint 4D Gaussian Splatting experiences for VR, XR and spatial computing, from capture and reconstruction through compression, editing and streaming to headsets such as the Meta Quest and Apple Vision Pro.','At AWE I gave product demonstrations and spoke with prospective partners from companies including Red Bull and Aston Martin F1, explaining the technology and what it is for. It was my first experience at the intersection of graphics research, product development and technical sales.'),
 media=[(h,c) for h,c in zip(SA,['The AUGGIE Awards at AWE.','The expo floor.','Demonstrating the Gracia booth.','At the Gracia booth.','At the Gracia booth.','At the Gracia booth.','At AWE.'])])
entry(E,'rebranding-arizonas-semiconductor-identity',4,{'title':'Rebranding Arizona’s Semiconductor Identity','role':'“Chip in for Arizona” | 2025','period':'Winner, statewide semiconductor naming competition, SEMI Arizona Breakfast Forum',
 'people':[['Acknowledgements: ',[['Ruthie Dierdorff','https://www.linkedin.com/in/ruth-dierdorff/'],['Dr Weigang Wang','https://www.linkedin.com/in/weigang-wang-29809212/']]]]},
 para('I was selected as the winner of Arizona’s statewide semiconductor branding competition, hosted at the 2025 SEMI Arizona Breakfast Forum.','My proposal, Silicon Diyógí, reimagined the state’s identity through a culturally grounded, visually rich and inclusive narrative that fused Indigenous weaving metaphors with the semiconductor supply chain. As the brand engineer, I developed the name, brand story, vision statement, rollout strategy and impact plan, and presented to an audience that included the Arizona Governor, the Phoenix Mayor, industry leaders, executives and educators.','Although it won both the live and panel votes, Silicon Diyógí had mixed reviews, and some did not see the relevance of the Navajo word for rug to the semiconductor industry. Only months later did I learn about [the role of Navajo women in the early semiconductor industry](https://lisanakamura.net/wp-content/uploads/2011/01/indigenous-circuits-nakamura-aq.pdf). It taught me how industry, academia and policy have to move together to drive innovation and impact.'),
 media=[(RB[0],'Presenting Silicon Diyógí at the SEMI Arizona Breakfast Forum.'),(RB[1],'Joe Stockunas, President of SEMI Americas, at the forum.'),(RB[2],'At the podium.'),(RB[3],'Arizona Governor Katie Hobbs at the forum.'),(RB[4],'Chip In for Arizona: winner, Silicon Diyógí, 30 April 2025.')])
entry(E,'chips-and-wafers',5,{'title':'Mentoring Arizona’s Semiconductor Future','role':'“Chips and Wafers” Summer Camp | 2024','period':'University of Arizona Center for Semiconductor Manufacturing',
 'links':[['About the camp','https://csm.arizona.edu/news/high-school-students-dive-semiconductors-chips-and-wafers-summer-camp']]},
 para('Mentoring at the University of Arizona Center for Semiconductor Manufacturing’s inaugural [Chips and Wafers summer camp](https://csm.arizona.edu/news/high-school-students-dive-semiconductors-chips-and-wafers-summer-camp) challenged me to draw on my spintronics research and explain it to non-technical people. Through demonstrations and discussions, I helped introduce high school students to the science and engineering behind modern semiconductor manufacturing, alongside faculty and fellow researchers.','My demo on emerging memory technologies, including magnetic tunnel junctions and spintronic devices, used a digital microscope to take apart and examine storage devices from different generations. We discussed how advances in materials, device architecture and manufacturing have raised memory density and performance. Device-inspection exercises and games with quantum locking helped students connect physics and materials science to the technologies behind computing and data storage.'),
 media=[(MN[0],'Working with students at the camp.'),(MN[1],'A magnetic-levitation demonstration.')])
print('content done')
