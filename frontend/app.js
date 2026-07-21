/**
 * OmniPitch AI — Client Application Script (Retro Bento Edition)
 * Handles SSE Stream Reading, Chart.js, Mermaid.js, Theme Switcher, Audio Narrator, 
 * 2x2 Matrix, Financial Sliders, Single-Card AI Refresh, VC Q&A Modal, Cold Email & History JSON
 */

document.addEventListener('DOMContentLoaded', () => {
  // DOM Elements
  const deckForm = document.getElementById('deckForm');
  const ideaInput = document.getElementById('ideaInput');
  const generateBtn = document.getElementById('generateBtn');
  const streamStatus = document.getElementById('streamStatus');
  const statusText = document.getElementById('statusText');
  const deckWorkspace = document.getElementById('deckWorkspace');
  const exportPdfBtn = document.getElementById('exportPdfBtn');
  const backendStatusLabel = document.getElementById('backendStatusLabel');
  const termCodeIdea = document.getElementById('termCodeIdea');
  const themeSelect = document.getElementById('themeSelect');

  // New Feature Controls
  const playAudioBtn = document.getElementById('playAudioBtn');
  const coldEmailBtn = document.getElementById('coldEmailBtn');
  const vcQaBtn = document.getElementById('vcQaBtn');
  const historyBtn = document.getElementById('historyBtn');

  // Financial Sliders
  const sliderArpu = document.getElementById('sliderArpu');
  const sliderGrowth = document.getElementById('sliderGrowth');
  const arpuVal = document.getElementById('arpuVal');
  const growthVal = document.getElementById('growthVal');

  // Modals
  const vcQaModal = document.getElementById('vcQaModal');
  const closeVcQaBtn = document.getElementById('closeVcQaBtn');
  const vcQaContent = document.getElementById('vcQaContent');

  const coldEmailModal = document.getElementById('coldEmailModal');
  const closeColdEmailBtn = document.getElementById('closeColdEmailBtn');
  const emailSubject = document.getElementById('emailSubject');
  const emailBody = document.getElementById('emailBody');
  const copyEmailBtn = document.getElementById('copyEmailBtn');

  const historyModal = document.getElementById('historyModal');
  const closeHistoryBtn = document.getElementById('closeHistoryBtn');
  const historyList = document.getElementById('historyList');
  const exportJsonBtn = document.getElementById('exportJsonBtn');
  const importJsonInput = document.getElementById('importJsonInput');

  let chartInstanceBento = null;
  let eventSource = null;
  let currentDeckState = {};
  let currentFinancialData = null;
  let isSpeaking = false;

  // Initialize Mermaid
  if (window.mermaid) {
    mermaid.initialize({ 
      startOnLoad: false, 
      theme: 'neutral',
      fontFamily: 'JetBrains Mono, monospace' 
    });
  }

  // Health Check
  fetch('/api/health')
    .then(res => res.json())
    .then(data => {
      if (data && data.llm_provider && backendStatusLabel) {
        backendStatusLabel.textContent = `${data.llm_provider} Active`;
      }
    })
    .catch(() => {
      if (backendStatusLabel) backendStatusLabel.textContent = "FastAPI Backend Online";
    });

  // 1. Theme Switcher Engine
  if (themeSelect) {
    themeSelect.addEventListener('change', (e) => {
      document.body.className = e.target.value;
    });
  }

  // 2. Audio Pitch Narrator (Web Speech API)
  if (playAudioBtn) {
    playAudioBtn.addEventListener('click', () => {
      if (isSpeaking) {
        window.speechSynthesis.cancel();
        isSpeaking = false;
        playAudioBtn.innerHTML = `<span class="btn-icon">🎧</span> Audio Pitch`;
        return;
      }

      const tagline = document.getElementById('b-s1-tagline')?.textContent || "";
      const problem = document.getElementById('b-s1-problem')?.textContent || "";
      const solution = document.getElementById('b-s1-solution')?.textContent || "";
      const cta = document.getElementById('b-s5-cta')?.textContent || "";

      const pitchText = `Welcome to our pitch summary. ${tagline}. The problem we address: ${problem}. Our solution: ${solution}. ${cta}`;

      if ('speechSynthesis' in window) {
        const utterance = new SpeechSynthesisUtterance(pitchText);
        utterance.rate = 0.95;
        utterance.pitch = 1.0;
        utterance.onend = () => {
          isSpeaking = false;
          playAudioBtn.innerHTML = `<span class="btn-icon">🎧</span> Audio Pitch`;
        };
        window.speechSynthesis.speak(utterance);
        isSpeaking = true;
        playAudioBtn.innerHTML = `<span class="btn-icon">⏹️</span> Stop Audio`;
      } else {
        alert("Speech synthesis is not supported in your browser.");
      }
    });
  }

  // Quick Preset Pill Listeners
  document.querySelectorAll('.pill-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      ideaInput.value = btn.getAttribute('data-idea');
      deckForm.dispatchEvent(new Event('submit'));
    });
  });

  // Form Submit Handler (Triggers SSE Stream)
  deckForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const idea = ideaInput.value.trim();
    if (!idea) return;

    if (termCodeIdea) {
      termCodeIdea.innerHTML = `c = client.<span class="code-func">synthesize</span>(<span class="code-str">"${idea.slice(0, 25)}..."</span>)`;
    }

    startStreaming(idea);
  });

  // Mobile & Desktop Structured PDF Export
  exportPdfBtn.addEventListener('click', async () => {
    const bentoBoard = document.getElementById('bentoBoardContainer');
    if (!bentoBoard || deckWorkspace.classList.contains('hidden')) {
      alert("Please synthesize a pitch deck first before exporting.");
      return;
    }

    const ideaTitle = (ideaInput.value.trim() || "Startup").replace(/[^a-zA-Z0-9]/g, '_').slice(0, 20);
    const fileName = `OmniPitch_${ideaTitle}_Deck.pdf`;

    const originalBtnText = exportPdfBtn.innerHTML;
    exportPdfBtn.innerHTML = `<span class="btn-icon">⏳</span> Generating PDF...`;
    exportPdfBtn.disabled = true;

    if (window.html2pdf) {
      try {
        const opt = {
          margin:       [8, 8, 8, 8],
          filename:     fileName,
          image:        { type: 'jpeg', quality: 0.98 },
          html2canvas:  { scale: 2, useCORS: true, logging: false, scrollY: 0 },
          jsPDF:        { unit: 'mm', format: 'a4', orientation: 'landscape' },
          pagebreak:    { mode: ['avoid-all', 'css', 'legacy'] }
        };
        await html2pdf().set(opt).from(bentoBoard).save();
      } catch (err) {
        console.warn("html2pdf export fallback:", err);
        window.print();
      } finally {
        exportPdfBtn.innerHTML = originalBtnText;
        exportPdfBtn.disabled = false;
      }
    } else {
      window.print();
      exportPdfBtn.innerHTML = originalBtnText;
      exportPdfBtn.disabled = false;
    }
  });

  // SSE Stream Engine
  function startStreaming(idea) {
    if (eventSource) {
      eventSource.close();
    }
    
    currentDeckState = {};
    streamStatus.classList.remove('hidden');
    statusText.textContent = "Synthesizing...";
    generateBtn.disabled = true;
    deckWorkspace.classList.remove('hidden');

    const streamUrl = `/api/stream-deck?idea=${encodeURIComponent(idea)}`;
    eventSource = new EventSource(streamUrl);

    eventSource.onmessage = (event) => {
      try {
        const payload = JSON.parse(event.data);
        
        if (payload.type === 'status') {
          statusText.textContent = payload.message;
        } else if (payload.type === 'slide') {
          currentDeckState[payload.key] = payload.data;
          renderBentoCardData(payload.key, payload.data);
        } else if (payload.type === 'done') {
          statusText.textContent = "Bento Pitch Deck Synthesized Successfully!";
          saveDeckToHistory(idea, currentDeckState);
          setTimeout(() => {
            streamStatus.classList.add('hidden');
          }, 1500);
          generateBtn.disabled = false;
          eventSource.close();
        }
      } catch (err) {
        console.error("Error parsing SSE chunk:", err);
      }
    };

    eventSource.onerror = (err) => {
      console.warn("SSE stream completed or closed.");
      streamStatus.classList.add('hidden');
      generateBtn.disabled = false;
      eventSource.close();
    };
  }

  // 3. Render Slide Data into Bento Board DOM
  function renderBentoCardData(slideKey, data) {
    if (!data) return;

    if (slideKey === 'slide_1') {
      document.getElementById('b-s1-tagline').textContent = data.tagline || data.title || "";
      document.getElementById('b-s1-problem').textContent = data.problem || "Waiting for AI generation...";
      document.getElementById('b-s1-solution').textContent = data.solution || "Waiting for AI generation...";
    } 
    else if (slideKey === 'slide_2') {
      const tamVal = document.getElementById('tamValue');
      if (tamVal) tamVal.textContent = data.market_size || "$10B+ Global Market";

      // Personas
      const bPersonas = document.getElementById('b-s2-personas');
      if (bPersonas) {
        bPersonas.innerHTML = '';
        (data.personas || []).forEach(p => {
          const bItem = document.createElement('div');
          bItem.className = 'persona-bento-item';
          bItem.innerHTML = `
            <span class="persona-role">${p.name} (${p.role})</span>
            <p class="persona-desc">${p.pain_point}</p>
          `;
          bPersonas.appendChild(bItem);
        });
      }

      // Render 2x2 Matrix Quadrant
      renderMatrixQuadrant(data.matrix_data);

      // Differentiators
      const bDiffs = document.getElementById('b-s2-diffs');
      if (bDiffs) {
        bDiffs.innerHTML = '';
        (data.differentiators || []).forEach(d => {
          const li = document.createElement('li');
          li.textContent = d;
          bDiffs.appendChild(li);
        });
      }
    }
    else if (slideKey === 'slide_3') {
      const driver = document.getElementById('b-s3-driver');
      if (driver) driver.textContent = data.key_driver || "Subscription SaaS";

      const seedVal = document.getElementById('seedCostValue');
      if (seedVal && data.seed_cost) seedVal.textContent = data.seed_cost;

      currentFinancialData = data;
      renderFinancialChart(data);
    }
    else if (slideKey === 'slide_4') {
      const bTech = document.getElementById('b-s4-techstack');
      const bTechGrid = document.getElementById('b-s4-techgrid');
      
      if (bTech) {
        bTech.innerHTML = '';
        (data.tech_stack || []).forEach(ts => {
          const li = document.createElement('li');
          li.textContent = ts;
          bTech.appendChild(li);
        });
      }

      if (bTechGrid && data.tech_stack) {
        bTechGrid.innerHTML = '';
        const techBoxes = (data.tech_stack || []).slice(0, 5).map(ts => {
          return ts.split(':')[0].replace(/frontend|backend|cloud|ai/gi, '').trim() || ts.split(' ')[0];
        });

        if (techBoxes.length === 0) techBoxes.push("JS", "Python", "FastAPI", "Docker", "Groq");

        techBoxes.forEach(box => {
          const div = document.createElement('div');
          div.className = 'tech-box';
          div.textContent = box;
          bTechGrid.appendChild(div);
        });

        const plusDiv = document.createElement('div');
        plusDiv.className = 'tech-box highlight';
        plusDiv.textContent = '+';
        bTechGrid.appendChild(plusDiv);
      }

      if (data.mermaid_diagram) renderMermaidDiagram(data.mermaid_diagram);
    }
    else if (slideKey === 'slide_5') {
      const bTimeline = document.getElementById('b-s5-timeline');
      if (bTimeline) {
        bTimeline.innerHTML = '';
        (data.milestones || []).forEach(m => {
          const bCard = document.createElement('div');
          bCard.className = 'timeline-item';
          bCard.innerHTML = `
            <div class="timeline-phase">${m.phase}</div>
            <div class="timeline-goal">${m.goal}</div>
          `;
          bTimeline.appendChild(bCard);
        });
      }

      if (data.call_to_action) {
        const ctaEl = document.getElementById('b-s5-cta');
        if (ctaEl) ctaEl.textContent = data.call_to_action;
      }
    }
  }

  // 4. Render 2x2 Competitive Matrix Quadrant
  function renderMatrixQuadrant(matrixData) {
    const container = document.getElementById('bentoMatrixContainer');
    if (!container) return;

    const data = matrixData || {
      x_axis: "AI Automation Level",
      y_axis: "Domain Specialization",
      players: [
        { name: "Us", x: 88, y: 85, is_us: true },
        { name: "Legacy Manual", x: 18, y: 25 },
        { name: "Generic SaaS", x: 55, y: 20 },
        { name: "Point Solution", x: 32, y: 68 }
      ]
    };

    let dotsHtml = (data.players || []).map(p => {
      const posX = Math.min(Math.max(p.x, 12), 88);
      const posY = Math.min(Math.max(100 - p.y, 12), 88);
      return `
        <div class="matrix-dot-item ${p.is_us ? 'us-player' : ''}" style="left: ${posX}%; top: ${posY}%;">
          ${p.is_us ? '⚡ ' : ''}${p.name}
        </div>
      `;
    }).join('');

    container.innerHTML = `
      <div class="matrix-canvas-container">
        <!-- 2x2 Crosshair Lines -->
        <div class="matrix-crosshair-h"></div>
        <div class="matrix-crosshair-v"></div>

        <!-- Quadrant Labels -->
        <span class="quadrant-watermark q-top-right">LEADERS (US)</span>
        <span class="quadrant-watermark q-top-left">SPECIALISTS</span>
        <span class="quadrant-watermark q-bottom-left">LEGACY / MANUAL</span>
        <span class="quadrant-watermark q-bottom-right">COMMODITY SAAS</span>

        <!-- Axis Labels -->
        <span class="matrix-axis-y">▲ ${data.y_axis}</span>
        <span class="matrix-axis-x">${data.x_axis} ►</span>

        <!-- Players -->
        ${dotsHtml}
      </div>
    `;
  }

  // 5. Financial Simulator Sliders Engine
  function updateSliderChart() {
    if (!currentFinancialData) return;
    const arpuMult = parseFloat(sliderArpu.value);
    const growthMult = parseFloat(sliderGrowth.value);

    if (arpuVal) arpuVal.textContent = `${arpuMult.toFixed(1)}x`;
    if (growthVal) growthVal.textContent = `${growthMult.toFixed(1)}x`;

    const updatedData = {
      ...currentFinancialData,
      revenue: (currentFinancialData.revenue || []).map(r => Math.round(r * arpuMult)),
      users: (currentFinancialData.users || []).map(u => Math.round(u * growthMult))
    };

    renderFinancialChart(updatedData);
  }

  if (sliderArpu && sliderGrowth) {
    sliderArpu.addEventListener('input', updateSliderChart);
    sliderGrowth.addEventListener('input', updateSliderChart);
  }

  // 6. Single-Card AI Regeneration Engine
  document.querySelectorAll('.card-refresh-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.stopPropagation();
      const slideKey = btn.getAttribute('data-slide');
      const idea = ideaInput.value.trim() || "Startup Concept";

      btn.style.transform = "rotate(360deg)";
      fetch(`/api/regenerate-card?idea=${encodeURIComponent(idea)}&slide_key=${slideKey}`)
        .then(res => res.json())
        .then(resData => {
          if (resData && resData.data) {
            currentDeckState[slideKey] = resData.data;
            renderBentoCardData(slideKey, resData.data);
          }
        })
        .catch(err => console.error("Error refreshing card:", err));
    });
  });

  // 7. Mock VC Q&A Modal Engine
  if (vcQaBtn) {
    vcQaBtn.addEventListener('click', () => {
      const idea = ideaInput.value.trim() || "Startup Concept";
      vcQaContent.innerHTML = `<p style="text-align:center; padding:1.5rem; font-family:var(--font-mono)">Synthesizing VC interview questions...</p>`;
      vcQaModal.classList.remove('hidden');

      fetch(`/api/vc-qa?idea=${encodeURIComponent(idea)}`)
        .then(res => res.json())
        .then(data => {
          if (data && data.questions) {
            vcQaContent.innerHTML = data.questions.map((q, idx) => `
              <div class="qa-card-item">
                <div class="qa-question">Q${idx + 1}: ${q.question}</div>
                <div class="qa-answer"><strong>Strategic Answer:</strong> ${q.answer}</div>
              </div>
            `).join('');
          }
        })
        .catch(() => {
          vcQaContent.innerHTML = `<p style="color:var(--danger)">Unable to load VC questions.</p>`;
        });
    });
  }

  if (closeVcQaBtn) {
    closeVcQaBtn.addEventListener('click', () => vcQaModal.classList.add('hidden'));
  }

  // 8. Investor Cold Email Modal Engine
  if (coldEmailBtn) {
    coldEmailBtn.addEventListener('click', () => {
      const idea = ideaInput.value.trim() || "Startup Concept";
      const tagline = document.getElementById('b-s1-tagline')?.textContent || "";
      const problem = document.getElementById('b-s1-problem')?.textContent || "";
      const solution = document.getElementById('b-s1-solution')?.textContent || "";

      coldEmailModal.classList.remove('hidden');
      fetch(`/api/cold-email?idea=${encodeURIComponent(idea)}&tagline=${encodeURIComponent(tagline)}&problem=${encodeURIComponent(problem)}&solution=${encodeURIComponent(solution)}`)
        .then(res => res.json())
        .then(data => {
          if (data) {
            emailSubject.value = data.subject || "";
            emailBody.value = data.body || "";
          }
        });
    });
  }

  if (closeColdEmailBtn) {
    closeColdEmailBtn.addEventListener('click', () => coldEmailModal.classList.add('hidden'));
  }

  if (copyEmailBtn) {
    copyEmailBtn.addEventListener('click', () => {
      const textToCopy = `Subject: ${emailSubject.value}\n\n${emailBody.value}`;
      navigator.clipboard.writeText(textToCopy);
      copyEmailBtn.innerHTML = `<span class="btn-icon">✓</span> Copied!`;
      setTimeout(() => {
        copyEmailBtn.innerHTML = `<span class="btn-icon">📋</span> Copy Cold Email to Clipboard`;
      }, 2000);
    });
  }

  // 9. History Manager & JSON Import/Export Engine
  function saveDeckToHistory(idea, deckData) {
    let history = JSON.parse(localStorage.getItem('omnipitch_history') || '[]');
    history.unshift({
      id: Date.now(),
      idea: idea,
      date: new Date().toLocaleDateString(),
      deckData: deckData
    });
    if (history.length > 10) history = history.slice(0, 10);
    localStorage.setItem('omnipitch_history', JSON.stringify(history));
  }

  function renderHistoryList() {
    let history = JSON.parse(localStorage.getItem('omnipitch_history') || '[]');
    if (history.length === 0) {
      historyList.innerHTML = `<p style="font-family:var(--font-mono); font-size:0.85rem; color:var(--text-dim);">No saved pitch decks found.</p>`;
      return;
    }

    historyList.innerHTML = history.map(item => `
      <div class="history-item">
        <div>
          <div class="history-title">${item.idea}</div>
          <div class="history-date">${item.date}</div>
        </div>
        <button class="btn-secondary load-history-btn" data-id="${item.id}">Load Deck</button>
      </div>
    `).join('');

    document.querySelectorAll('.load-history-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const id = parseInt(btn.getAttribute('data-id'));
        const found = history.find(h => h.id === id);
        if (found && found.deckData) {
          deckWorkspace.classList.remove('hidden');
          currentDeckState = found.deckData;
          Object.keys(found.deckData).forEach(k => {
            renderBentoCardData(k, found.deckData[k]);
          });
          historyModal.classList.add('hidden');
        }
      });
    });
  }

  if (historyBtn) {
    historyBtn.addEventListener('click', () => {
      renderHistoryList();
      historyModal.classList.remove('hidden');
    });
  }

  if (closeHistoryBtn) {
    closeHistoryBtn.addEventListener('click', () => historyModal.classList.add('hidden'));
  }

  if (exportJsonBtn) {
    exportJsonBtn.addEventListener('click', () => {
      const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(currentDeckState, null, 2));
      const downloadAnchor = document.createElement('a');
      downloadAnchor.setAttribute("href", dataStr);
      downloadAnchor.setAttribute("download", `OmniPitch_Deck.json`);
      document.body.appendChild(downloadAnchor);
      downloadAnchor.click();
      downloadAnchor.remove();
    });
  }

  if (importJsonInput) {
    importJsonInput.addEventListener('change', (e) => {
      const file = e.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = (event) => {
        try {
          const importedDeck = JSON.parse(event.target.result);
          deckWorkspace.classList.remove('hidden');
          currentDeckState = importedDeck;
          Object.keys(importedDeck).forEach(k => {
            renderBentoCardData(k, importedDeck[k]);
          });
          historyModal.classList.add('hidden');
        } catch (err) {
          alert("Invalid deck JSON file.");
        }
      };
      reader.readAsText(file);
    });
  }

  // Render Financial Chart on Bento Canvas
  function renderFinancialChart(chartData) {
    const ctxBento = document.getElementById('bentoFinancialChart');
    if (!ctxBento) return;

    if (chartInstanceBento) chartInstanceBento.destroy();

    const configBento = {
      type: chartData.chart_type || 'line',
      data: {
        labels: chartData.labels || ["Y1 Q1", "Y1 Q3", "Y2 Q2", "Y2 Q4", "Y3 Q2", "Y3 Q4"],
        datasets: [
          {
            label: 'Revenue ($)',
            data: chartData.revenue || [35000, 140000, 520000, 1400000, 3200000, 7500000],
            borderColor: '#1A1A1A',
            backgroundColor: 'rgba(26, 26, 26, 0.08)',
            fill: true,
            tension: 0.3,
            borderWidth: 2.5,
            pointBackgroundColor: '#1A1A1A',
            yAxisID: 'y'
          },
          {
            label: 'Users',
            data: chartData.users || [900, 4800, 21000, 64000, 160000, 380000],
            borderColor: '#2563EB',
            backgroundColor: 'transparent',
            borderDash: [4, 4],
            tension: 0.3,
            borderWidth: 2,
            pointBackgroundColor: '#2563EB',
            yAxisID: 'y1'
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { 
            labels: { 
              color: '#1A1A1A', 
              font: { family: 'JetBrains Mono', weight: '700', size: 11 } 
            } 
          }
        },
        scales: {
          x: { 
            ticks: { color: '#555555', font: { family: 'JetBrains Mono', size: 10 } }, 
            grid: { color: 'rgba(0,0,0,0.06)' } 
          },
          y: { 
            type: 'linear', display: true, position: 'left',
            ticks: { color: '#555555', font: { family: 'JetBrains Mono', size: 10 } }, 
            grid: { color: 'rgba(0,0,0,0.06)' } 
          },
          y1: { 
            type: 'linear', display: true, position: 'right',
            ticks: { color: '#2563EB', font: { family: 'JetBrains Mono', size: 10 } }, 
            grid: { drawOnChartArea: false } 
          }
        }
      }
    };

    chartInstanceBento = new Chart(ctxBento.getContext('2d'), configBento);
  }

  // Render Mermaid Architecture Diagram
  async function renderMermaidDiagram(code) {
    if (!window.mermaid || !code) return;
    const cleanCode = code.replace(/\\n/g, '\n').trim();

    const container = document.getElementById('bentoMermaidContainer');
    if (!container) return;

    try {
      const uniqueId = 'mermaidSvg_' + Math.floor(Math.random() * 100000);
      const { svg } = await mermaid.render(uniqueId, cleanCode);
      container.innerHTML = svg;
    } catch (err) {
      console.warn("Mermaid render warning:", err);
      container.innerHTML = `
        <div style="text-align:center; padding: 1rem; color: #555; font-family: var(--font-mono); font-size: 0.85rem;">
          <div style="font-weight:700; color:var(--text-main); margin-bottom:0.4rem;">⚡ Cloud Architecture</div>
          <p>Client Browser ➔ FastAPI Gateway ➔ Groq Llama 3.3 Engine ➔ Cloud DB</p>
        </div>
      `;
    }
  }
});
