---
layout: quarterly-newsletter
issue_label: Winter / Fall 2026
issue_date: 2026-11-30
summary: Discover the latest news, collaborations, events, and progress across NSDF.
cover_image: /assets/nsdf/newsletters/fall_winter_2026.png
cover_alt: NSDF Quarterly Newsletter — Winter / Fall 2026
featured: true
og_image: /assets/nsdf/og/fall_winter_2026.jpg
---
<!-- Introduction Section -->
<section class="newsletter-content" aria-labelledby="welcome-heading">
    <div class="newsletter-section-bar">Introduction</div>
    <div class="newsletter-welcome-intro">
        <!-- Welcome Section -->
        <div class="newsletter-welcome-content">
            <h1 id="welcome-heading">Welcome</h1>
            <p>This quarter NSDF moved from research pilot to national service. With support from NSF's Integrated Data Systems and Services (IDSS) program, five partners are building a federated digital backbone that connects scientific facilities, data, AI, and people: the University of Tennessee, Knoxville, the University of Utah, Purdue University, the Texas Advanced Computing Center (TACC), and MLCommons.</p>
            <p>The results are already reaching researchers. Our collaboration with CHESS, ORNL, NIST, and ViSOAR won the 2026 HPCwire Editors' Choice Award for running autonomous experiments across facilities. NASA climate simulations of up to 2.8 petabytes can now be explored from a laptop browser. A dark matter dataset once locked in a custom collaboration format is now open to anyone.</p>
            <p>We also brought the community together, first at our Summit on Federated Autonomous Science in Chicago in October and then at three Birds of a Feather sessions at SC26 in November. This issue covers those stories, how to get involved, and what's ahead in 2027, including our first webinar and the launch of the NSDF Fellows program. </p>
            <p class="newsletter-signature"><b>Best regards,</b><br><strong> The NSDF Leadership Team </strong><br>Michela Taufer · Valerio Pascucci · Carol Song · Virginia Trueheart · Alexandros Karargyris</p>
        </div>
        <!-- How to Get Involved Section -->
        <aside class="newsletter-get-involved" aria-labelledby="get-involved-header">
            <h2 id="get-involved-header">Get involved</h2>
            <div class="newsletter-get-involved-list">
                <div class="newsletter-get-involved-item"><p><strong>Bring your science or data.</strong> Tell us about a data challenge in your research. We'll set up a 30-minute scoping call, and pilot partners get a domain liaison and early access to NSDF services. <a href="https://docs.google.com/forms/d/e/1FAIpQLScfzFErU4BV46cyEy_AB_T8muuy6MSM8m6wLh70VQOGncrr1A/viewform" target="_blank">Contact us about your science or data.</a></p></div>
                <div class="newsletter-get-involved-item"><p><strong>Learn and train.</strong> Join our webinars, data challenges, Summer Institute, and Fellows program. <a href="https://docs.google.com/forms/d/e/1FAIpQLSePJhL04ih_ykVSV61-kJgwx5WFP5_mvi4-bMASEh32EEKF4A/viewform" target="_blank">Contact us about opportunities.</a></p></div>
                <div class="newsletter-get-involved-item"><p><strong>Build science benchmarks.</strong> With MLCommons, we turn real experiments into MLPerf benchmarks. Propose a dataset or run the benchmarks on your systems. <a href="https://docs.google.com/forms/d/e/1FAIpQLSdfMrINLMmvfhb9nWsekRmGSsMm3QpMQiAgSUZCqoh_VRwBpg/viewform" target="_blank">Contact us to suggest a dataset or workflow, or volunteer to run a benchmark.</a></p></div>
                <div class="newsletter-get-involved-item"><p><strong>Host an entry point.</strong> Put NSDF compute and storage next to your data and join the national federation. Purdue and TACC are the first two sites. <a href="https://docs.google.com/forms/d/e/1FAIpQLSfqrjTcXj_rmNR16wkws7kRL9sd1ndWXkgimHGK6DaRMZg2sw/viewform?pli=1" target="_blank">Contact us to host an entry point.</a></p></div>
                <div class="newsletter-get-involved-item"><p><strong>Try NSDF yourself.</strong> Replay the autonomous neutron experiment on the NSDF × INTERSECT dashboard, or explore petascale NASA climate data in your browser. You can also browse real dark matter detector events on the Nexus-DM dashboard, built with CU Denver. Pick an event, detector, and channel and view the signals, with no special software to install, or analyze the data with the Python command-line tool. <a href="https://nationalsciencedatafabric.org/data-services/" target="_blank">Explore our dashboards.</a></p></div>
                <div class="newsletter-get-involved-item"><p><strong>Stay in touch.</strong> Follow us on <a href="https://www.linkedin.com/company/nsdf/posts/" target="_blank">LinkedIn</a>, visit <a href="https://nationalsciencedatafabric.org/news/" target="_blank">nationalsciencedatafabric.org</a>, and share this newsletter with colleagues. <a href="https://docs.google.com/forms/d/e/1FAIpQLSe6OSrq1-W6nR2gSUtTRupw3AJL7gyvDzZjN0asmOPkXCaGzg/viewform" target="_blank">Sign up for our newsletter.</a></p></div>
            </div>
        </aside>
    </div>
</section>



<!-- News This Quarter Section -->
<section class="newsletter-content" id="news" aria-labelledby="news-heading">
    <div class="newsletter-section-bar">News This Quarter</div>
    <h2 id="news-heading">Building momentum across the NSDF community</h2>
    <!-- HPC Wire News -->
    <article class="newsletter-news-item">
    <div class="newsletter-news-image">
        <img src="/assets/nsdf/newsletters/news-HPCwire.png" alt="HPCwire logo">
    </div>
    <div>
        <h3>NSDF wins HPCwire Editors' Choice Award</h3><p>NSDF and its collaborators received the 2026 HPCwire Editors' Choice Award for Best HPC–AI Collaboration in Academia, Government, and Industry, presented at SC26 in Chicago (November 15–20).</p>
        <p>The award recognizes NSDF, led by co-directors Michela Taufer (University of Tennessee, Knoxville) and Valerio Pascucci (University of Utah), along with the Cornell High Energy Synchrotron Source (CHESS), Oak Ridge National Laboratory (ORNL), the National Institute of Standards and Technology (NIST), and industry partner ViSOAR LLC. Together they turned autonomous experimentation from a single-facility concept into a nationally distributed capability.</p>
        <p><b> What the team did </b></p>
        <ul>
            <li><b>First autonomous experiments at ORNL's Spallation Neutron Source.</b> NSDF connected two neutron diffraction instruments to AI active-learning services developed by ORNL and NIST. The AI evaluated results and proposed where to sample next, while ViSOAR provided live visualization and NSDF preserved the data for replay and sharing.</li>
            <li><b>Cross-country experiment in June 2026.</b> NSDF linked the CHESS X-ray beamline in New York to ORNL's AI and computing in Tennessee. The campaign ran for more than 12 hours and collected more than 500 measurements with no manual intervention.</li>
            <li><b>No custom wiring per instrument.</b> The same NSDF infrastructure worked across different instruments and control systems, showing it can be reused across institutions and sectors.</li>
        </ul>
        <div class="newsletter-news-box">
            <p>"Autonomous experimentation no longer has to stay within the walls of a single facility," said Michela Taufer, NSDF co-director and professor in UT's Min H. Kao Department of Electrical Engineering and Computer Science. "Our work enables synchronous national collaborations for the first time and broadens the range of research areas that can benefit from AI automation."</p>
        </div>
        <!-- Webinar callout: inside the story's right column -->
        <div class="newsletter-callout-box">
        <div class="newsletter-callout-box-label">Free webinar · January 15, 2027</div>
        <div class="newsletter-callout-box-title">Go behind the scenes of the award-winning experiment</div>
        <p>Join the NSDF, ORNL and CHESS team for our first webinar on autonomous experiments across facilities. Open to everyone.</p>
        <div class="newsletter-callout-box-action">
            <a class="newsletter-callout-box-button" href="https://tennessee.zoom.us/webinar/register/WN_O1CREXgER1ePkhxfNbImUA" target="_blank">Register now →</a>
        </div>
        </div>
        <a href="https://eecs.utk.edu/taufer-collaborators-win-hpcwire-editors-choice-award/" target="_blank">Read more about the HPCWire award</a>
    </div>
    </article>
     <!-- TACC News -->
    <article class="newsletter-news-item">
    <div class="newsletter-news-image">
        <img src="/assets/nsdf/newsletters/news-TACC.png" alt="TACC logo">
    </div>
    <div><h3>TACC joins NSDF as a funded partner</h3><p>The Texas Advanced Computing Center (TACC) at UT Austin joined NSDF in October, with support from NSF's IDSS program. TACC joins UT Knoxville and the University of Utah, home of NSDF co-directors Michela Taufer and Valerio Pascucci, along with Purdue University and MLCommons in growing NSDF from a research pilot into a national service for discovering, accessing, analyzing, and sharing scientific data.</p>
    <a href="https://tacc.utexas.edu/news/latest-news/2026/10/21/tacc-joins-effort-to-build-ai-driven-national-data-science-fabric/" target="_blank">Read the story</a></div>
    </article>
     <!-- Summit News -->
    <article class="newsletter-news-item">
    <div class="newsletter-news-image">
        <img src="/assets/nsdf/newsletters/news-summit.png" alt="Summit img">
    </div>
    <div><h3>NSDF Summit brings the community to Chicago</h3><p>On October 19, NSDF hosted the Summit on Federated Autonomous Science at the Discovery Partners Institute, held with PACT 2026. Researchers, national lab scientists, and infrastructure leaders covered materials science, energy, medicine, AI-ready data, and trustworthy autonomy. The goal was to move from position papers to collaborative pilots. The event closed with a joint NSDF–PACT keynote by Andrew Chien on the UpDown supercomputer. Slides and photos are now online.</p>
    <p> <a href="https://nationalsciencedatafabric.org/news/event-nsdf-summit/" target="_blank">Summit recap</a> · <a href="https://nationalsciencedatafabric.org/news/nsdf-summit-2026-gallery/" target="_blank">Photo gallery</a> · <a href="https://nationalsciencedatafabric.org/news/nsdf-summit-2026-gallery/" target="_blank">Slides</a> </p>
    <a href="https://nationalsciencedatafabric.org/news/event-nsdf-summit/" target="_blank">Read more about the NSDF Summit</a></div>
    </article>
     <!-- Neutron Experiment News -->
    <article class="newsletter-news-item">
    <div class="newsletter-news-image">
        <img src="/assets/nsdf/newsletters/news-neutron.png" alt="Neutron experiment at ORNL image">
    </div>
    <div><h3>Replay an AI-guided neutron experiment</h3><p>Now anyone can step inside one of the award-winning experiments. The new NSDF × INTERSECT Neutron Diffraction Dashboard is a public replay of our autonomous neutron experiments at Oak Ridge National Laboratory. Walk through every measurement and every decision the AI made, from the hematite spin-flop study to the follow-up run on ORNL's POWGEN diffractometer. Students and researchers can study a real autonomous run without needing beamtime.
    </p>
    <p><a href="https://intersect.nationalsciencedatafabric.org/ornl/neutron-diffraction" target="_blank">Replay the experiment on the NSDF Dashboard</a></p>
    <p><a href="https://ieeexplore.ieee.org/document/11744615" target="_blank">Read the paper in <i>Computing in Science & Engineering</i></a></p>
    <a href="https://nationalsciencedatafabric.org/news/nsdf-at-ornl/" target="_blank">Read more about the experiment</a></div>
    </article>
    <!-- SCIVIS News -->
    <article class="newsletter-news-item">
    <div class="newsletter-news-image">
        <img src="/assets/nsdf/newsletters/news-scivis-logo.png" alt="SciVis26 logo">
    </div>
    <div><h3>Petabytes of NASA climate data, on a laptop</h3><p>At IEEE VIS 2026 in Boston, every finalist in the IEEE SciVis Contest explored a roughly 3-petabyte NASA climate collection without a supercomputer. It was the first time the contest offered a petascale dataset. NSDF moved, indexed, and progressively streamed the data, working with the Open Science Data Federation (OSDF) and Pelican. Submissions nearly tripled, from 7–8 in past years to about 20. ViSOAR sponsored the prizes. The data is open to anyone, with no download or HPC allocation needed. 
    </p>
    <a href="https://sciviscontest2026.github.io" target="_blank">Contest Details</a></div>
    </article>
    <!-- Shared Data News -->
    <article class="newsletter-news-item">
    <div class="newsletter-news-image">
        <img src="/assets/nsdf/newsletters/news-shared-data.png" alt="SciVis26 logo">
    </div>
    <div><h3>Who gets credit for shared data?</h3><p>On November 14 at SESAPS 2026 (Kennesaw State University), NSDF and Nexus-DM hosted a moderated discussion on how physics fields license and credit open data. Contributors came from Georgia Tech, LIGO, Alabama, ORNL, Notre Dame, and Auburn. A license catalog, a discussion summary, and a data-licensing survey (with Suzie Allard, UT School of Information Sciences) will follow.
    </p>
    <a href="https://det-lab.github.io/open-physics-data-terms-site/" target="_blank">Read session contributors' perspectives</a></div>
    </article>
</section>


<!-- News Event: NSDF at SC26 Section -->
<section class="newsletter-content newsletter-news-event" aria-labelledby="news-event-heading">
    <div class="newsletter-section-bar">NSDF at SC26</div>
    <h2 id="news-event-heading">NSDF at SC26</h2>
    <p class="newsletter-news-event-intro">
    SC26 in Chicago was the week NSDF accepted the HPCwire award. NSDF also hosted one Birds of a Feather session and co-organized a second, showing systems already in use, from live streaming of petabyte-scale NASA data to completed autonomous experiments.
    </p>
    <!-- Building the Scientific Data Fabric -->
    <article class="newsletter-news-event-event newsletter-news-event-event--featured">
        <div class="newsletter-news-event-image">
            <img src="/assets/nsdf/newsletters/sc26-building-SDF.png">
        </div>
        <div class="newsletter-news-event-content">
            <p class="newsletter-news-event-date">November 17</p>
            <h3>Building the Scientific Data Fabric Community for AI-Driven Discovery</h3>
            <p>
            NSDF co-directors Michela Taufer (UT Knoxville) and Valerio Pascucci (University of Utah), along with Co-PI Carol Song (Purdue), and David Kanter (MLCommons) led the session, which featured four live demonstrations:
            </p>
        </div>
        <div class="newsletter-news-event-demos">
            <section class="newsletter-news-event-demo">
            <h4>NASA climate data</h4>
            <p>
                Pascucci streamed a NASA simulation collection of more than 3 petabytes in real time, zooming in on salinity in the Strait of Gibraltar. The same data supported a NASA training with almost 1,000 participants worldwide. He also previewed an AI agent that explores a dataset from a plain-language request, so engineers don't have to learn visualization software first.
            </p>
            </section>
            <section class="newsletter-news-event-demo">
                <h4>Dark matter data</h4>
                <p>
                Amy Roberts (CU Denver) and the NSDF team showed the Nexus-DM dashboard. Detector data that the collaboration could not visualize for years can now be opened in a browser, even in the middle of a meeting, or analyzed in Python.
                </p>
            </section>
            <section class="newsletter-news-event-demo">
                <h4>Autonomous labs</h4>
                <p>
                    The team showed how the same NSDF services plugged into each facility's network for the experiments at ORNL and CHESS, so the setup could move from one beamline to the next. They also shared that they followed the CHESS run live from a restaurant outside the lab network.
                </p>
            </section>
            <section class="newsletter-news-event-demo">
                <h4>Benchmarks</h4>
                <p>
                    NSDF researcher Duncan McFarlane showed a benchmark that simulates and replays these experiments. A smarter measurement strategy cut a CHESS run from 2 hours 50 minutes to about 2 hours 10 minutes, and a comparable run on ORNL's VULCAN instrument from about 40 hours to about 18.Kanter explained how MLCommons' Croissant metadata standard and its new MLPerf Endpoints tools can help scientists turn NSDF datasets into benchmarks. Pascucci added that CHESS now uses NSDF dashboards in production on four beamlines.
                </p>
            </section>
        </div>
    </article>
    <!-- Autonomous Science Network -->
    <article class="newsletter-news-event-event">
        <div class="newsletter-news-event-image">
            <img src="/assets/nsdf/newsletters/sc26-auto.png">
        </div>
        <div class="newsletter-news-event-content">
            <p class="newsletter-news-event-date">November 18</p>
            <h3>Autonomous Science Network: A Grassroots Community for Trustworthy Science</h3>
            <p>
                Taufer co-organized the session with Rafael Ferreira da Silva (ORNL) and Tom Gibbs (NVIDIA). Speakers included Ravinder Kapoor of DOE, who described new robotics and lab-automation testbeds at four national labs, along with researchers from Argonne and CERN. In her talk, Taufer explained why autonomy matters at user facilities: beamtime can cost $10,000 an hour and take six months to secure. She also reported that about 70% of the software was reusable between the ORNL and CHESS experiments. Ferreira da Silva noted that the network's community roadmap has grown to 18 milestones. Learn more at <a href="https://autonomousscience.org" target="_blank">autonomousscience.org</a>.
            </p>
        </div>
    </article>
    <!-- MLPerf -->
    <article class="newsletter-news-event-event">
        <div class="newsletter-news-event-image">
            <img src="/assets/nsdf/newsletters/sc26-MLPerf.png">
        </div>
        <div class="newsletter-news-event-content">
            <p class="newsletter-news-event-date">November 18</p>
            <h3>MLPerf: A Benchmark for Machine Learning</h3>
            <p>
                MLCommons and industry and lab partners covered ML benchmarking, connected to NSDF's benchmarking work with MLCommons.
            </p>
        </div>
    </article>
</section>

<!-- What's Next Section-->
<section class="newsletter-content last-section" id="news" aria-labelledby="whats-next-heading">
    <div class="newsletter-section-bar">What's Next?</div>
    <h2 id="whats-next-heading">Next at NSDF</h2>
    <main class="nsdf-newsletter newsletter-accordion-demo">
        <div class="newsletter-date-accordion">
            <details class="newsletter-date-accordion-item">
                <summary>
                    <span class="newsletter-date-accordion-date">Jan 15, 2027</span>
                    <span class="newsletter-date-accordion-title">First NSDF webinar: autonomous experiments at CHESS and ORNL</span>
                    <span class="newsletter-date-accordion-icon" aria-hidden="true"></span>
                </summary>
                <div class="newsletter-date-accordion-panel">
                    <p>Hear from the team behind the cross-country autonomous X-ray diffraction campaign recognized by HPCwire. AI in Tennessee steered measurements at a beamline in New York for more than 12 hours. Speakers (computing): Kin Hong Ng (University of Tennessee, Knoxville) and Giorgio Scorzelli (University of Utah). Michela Taufer, the MathWorks Professor in UT’s Min H. Kao Department of Electrical Engineering and Computer Science, and Valerio Pascucci, founding Director of the Center for Extreme Data Management, Analysis, and Visualization (CEDMAV) at the University of Utah, NSDF co-directors, will moderate. Open to everyone. <a href="https://tennessee.zoom.us/webinar/register/WN_O1CREXgER1ePkhxfNbImUA#/registration" target="_blank"> Register Here</a></p>
                </div>
            </details>
            <details class="newsletter-date-accordion-item">
                <summary>
                    <span class="newsletter-date-accordion-date">Spring 2027</span>
                    <span class="newsletter-date-accordion-title">NSDF Fellows Program. The first Fellows call opens in spring 2027. </span>
                    <span class="newsletter-date-accordion-icon" aria-hidden="true"></span>
                </summary>
                <div class="newsletter-date-accordion-panel">
                    <p>Up to 12 students and early-career researchers will be selected each year, and the first cohort will attend SC27. </p>
                </div>
            </details>
            <details class="newsletter-date-accordion-item">
                <summary>
                    <span class="newsletter-date-accordion-date">March 2027</span>
                    <span class="newsletter-date-accordion-title">NSDF Data Challenge coming in March, 2027.</span>
                    <span class="newsletter-date-accordion-icon" aria-hidden="true"></span>
                </summary>
                <div class="newsletter-date-accordion-panel">
                    <p>Building on the NASA climate dashboard used in the SciVis Contest, a new challenge will invite teams to explore petascale NASA climate data from a laptop, with no download or HPC allocation needed. Coming in March, 2027 </p>
                </div>
            </details>
            <details class="newsletter-date-accordion-item">
                <summary>
                    <span class="newsletter-date-accordion-date">Launching in 2027</span>
                    <span class="newsletter-date-accordion-title"> Data-licensing survey from UT School of Information Science. </span>
                    <span class="newsletter-date-accordion-icon" aria-hidden="true"></span>
                </summary>
                <div class="newsletter-date-accordion-panel">
                    <p>Following the SESAPS 2026 discussion, NSDF and Suzie Allard (UT School of Information Sciences) are surveying how research communities license and credit shared data.</p>
                </div>
            </details>
            <details class="newsletter-date-accordion-item">
                <summary>
                    <span class="newsletter-date-accordion-date">2027</span>
                    <span class="newsletter-date-accordion-title">Webinars, tutorials and training in 2027.</span>
                    <span class="newsletter-date-accordion-icon" aria-hidden="true"></span>
                </summary>
                <div class="newsletter-date-accordion-panel">
                    <p> Look for an MLPerf webinar and tutorial with MLCommons in winter–spring and an NSDF Summer Institute in summer 2027, with support for up to 20 participants.</p>
                </div>
            </details>
        </div>
    </main>
</section>

<!-- Contact / Footer Section -->
<div class="newsletter-contact-box">
    <h2 class="newsletter-contact-heading">Questions?</h2>
    <p class="newsletter-contact-email">
        <img class="newsletter-contact-icon" src="/assets/nsdf/newsletters/email-icon.png" alt="">
        <span>Email:</span>
        <a href="mailto:info@nationalsciencedatafabric.org">info@nationalsciencedatafabric.org</a>
    </p>
  </div>
<footer class="newsletter-footer">NSDF is led by co-directors <b>Michela Taufer</b> (University of Tennessee, Knoxville) and <b>Valerio Pascucci</b> (University of Utah) and is supported by National Science Foundation Awards #2609465 (current) and #2138811 (pilot).
</footer>
