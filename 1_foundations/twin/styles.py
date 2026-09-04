
"""One Piece-inspired styling constants for the Digital Twin Gradio app."""

# ---------- Theme palette ----------
OCEAN = "#071A2B"
OCEAN_DEEP = "#04111D"
RED = "#C62828"
RED_DARK = "#8E1B1B"
GOLD = "#F2C14E"
GOLD_BRIGHT = "#FFD166"
PARCHMENT = "#F3E3B3"
PARCHMENT_DARK = "#D7C18A"
INK = "#17130D"
WHITE = "#F8F4E8"
MUTED = "#AFA58D"
WOOD = "#5C3A21"
BORDER = "#8A6A38"

# ---------- Example prompts ----------
EXAMPLES = [
    "Tell me about your background and journey.",
    "What projects are you currently working on?",
    "What are your strongest technical skills?",
    "What is your vision for the future?",
]


CSS = """
/* =========================================================
   GRAND LINE — Digital Twin
   One Piece-inspired pirate / adventure aesthetic
   ========================================================= */

:root {
  --twin-ocean: #071A2B;
  --twin-ocean-deep: #04111D;

  --twin-red: #C62828;
  --twin-red-dark: #8E1B1B;

  --twin-gold: #F2C14E;
  --twin-gold-bright: #FFD166;

  --twin-parchment: #F3E3B3;
  --twin-parchment-dark: #D7C18A;

  --twin-ink: #17130D;
  --twin-text: #F8F4E8;
  --twin-muted: #AFA58D;

  --twin-wood: #5C3A21;
  --twin-border: #8A6A38;

  --twin-surface: #0B2236;
  --twin-surface-2: #102D43;
}


/* ---------- Global ---------- */

html,
body,
gradio-app {
  background:
    radial-gradient(
      circle at 50% -20%,
      #123A55 0%,
      var(--twin-ocean) 45%,
      var(--twin-ocean-deep) 100%
    ) !important;

  color: var(--twin-text) !important;
}


/* ---------- Main container ---------- */

.gradio-container {
  background: transparent !important;
  color: var(--twin-text) !important;

  font-family:
    Georgia,
    'Times New Roman',
    serif !important;

  width: 100% !important;
  max-width: 920px !important;
  min-width: 0 !important;

  margin: 0 auto !important;
  padding: 34px 24px 50px !important;
}

.gradio-container .main,
.gradio-container .contain,
.gradio-container .wrap {
  width: 100% !important;
  max-width: 100% !important;
  min-width: 0 !important;
}

.gradio-container * {
  min-width: 0;
}


/* =========================================================
   TITLE — WANTED POSTER / GRAND LINE IDENTITY
   ========================================================= */

.gradio-container h1 {
  position: relative;

  color: var(--twin-gold-bright) !important;

  font-family:
    Georgia,
    'Times New Roman',
    serif !important;

  font-size: 32px !important;
  font-weight: 900 !important;

  letter-spacing: 0.04em !important;
  text-transform: uppercase;

  text-align: center !important;

  margin: 4px 0 20px !important;
  padding: 18px 20px !important;

  background:
    linear-gradient(
      180deg,
      rgba(92, 58, 33, 0.55),
      rgba(45, 28, 16, 0.45)
    ) !important;

  border: 2px solid var(--twin-gold) !important;

  box-shadow:
    0 0 0 4px rgba(242, 193, 78, 0.08),
    0 8px 30px rgba(0, 0, 0, 0.35) !important;
}


/* Decorative title lines */

.gradio-container h1::before,
.gradio-container h1::after {
  content: "⚓";
  color: var(--twin-red);
  margin: 0 18px;
}


/* =========================================================
   STRUCTURAL ELEMENTS
   ========================================================= */

.chatbot,
.chatbot *,
.block,
.form,
button,
input,
textarea,
.examples button {
  border-radius: 4px !important;
}

.block,
.form {
  background: transparent !important;
  box-shadow: none !important;
}


/* =========================================================
   CHATBOT FRAME
   ========================================================= */

.chatbot,
.chatbot.block {
  background:
    linear-gradient(
      135deg,
      rgba(16, 45, 67, 0.97),
      rgba(7, 26, 43, 0.98)
    ) !important;

  border: 2px solid var(--twin-border) !important;

  min-height: 460px !important;

  box-shadow:
    0 14px 35px rgba(0, 0, 0, 0.35),
    inset 0 0 30px rgba(0, 0, 0, 0.15) !important;
}

.chatbot .placeholder,
.chatbot .placeholder * {
  color: var(--twin-muted) !important;
}


/* ---------- Hide default Gradio chatbot label ---------- */

.chatbot > .block-label,
.chatbot > label,
.chatbot .label-wrap,
.chatbot .block-label,
.chatbot > .label-container {
  display: none !important;
}


/* =========================================================
   MESSAGE ROWS
   ========================================================= */

.message-row,
.message-row > div,
.message-row .role,
.message-wrap,
.bubble-wrap {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}


/* ---------- Base message ---------- */

.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
  border: 0 !important;
  box-shadow: none !important;

  padding: 10px 14px !important;

  font-size: 15px !important;
  line-height: 1.6 !important;
}


/* =========================================================
   USER MESSAGE
   ========================================================= */

.message-row.user-row .message,
.message-row.user-row .message-bubble,
.message-row.user-row .bubble,
.message-row[data-role="user"] .message,
.message-row[data-role="user"] .message-bubble {

  background:
    linear-gradient(
      135deg,
      var(--twin-red),
      var(--twin-red-dark)
    ) !important;

  color: #FFFFFF !important;

  border: 1px solid #E04A4A !important;

  box-shadow:
    0 4px 12px rgba(198, 40, 40, 0.18) !important;
}


/* =========================================================
   DIGITAL TWIN / ASSISTANT MESSAGE
   ========================================================= */

.message-row.bot-row .message,
.message-row.bot-row .message-bubble,
.message-row.bot-row .bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .message-bubble {

  background:
    linear-gradient(
      135deg,
      rgba(243, 227, 179, 0.96),
      rgba(215, 193, 138, 0.96)
    ) !important;

  color: var(--twin-ink) !important;

  border: 1px solid var(--twin-gold) !important;

  border-left: 5px solid var(--twin-red) !important;

  box-shadow:
    0 5px 16px rgba(0, 0, 0, 0.22) !important;
}


/* Prevent nested bubbles from creating multiple borders */

.message-row.bot-row .message .message,
.message-row.bot-row .message .bubble,
.message-row.bot-row .message .message-bubble,
.message-row.bot-row .bubble .message,
.message-row.bot-row .bubble .bubble,
.message-row.bot-row .bubble .message-bubble,
.message-row.bot-row .message-bubble .message,
.message-row.bot-row .message-bubble .bubble,
.message-row.bot-row .message-bubble .message-bubble,
.message-row[data-role="assistant"] .message .message,
.message-row[data-role="assistant"] .message .bubble,
.message-row[data-role="assistant"] .message .message-bubble {
  border-left: 0 !important;
}


/* =========================================================
   MESSAGE TYPOGRAPHY
   ========================================================= */

.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
  font-size: 15px !important;
  line-height: 1.6 !important;
}

.message-row .message p,
.message-row .message-bubble p,
.message-row .bubble p,
.message-row .prose p {
  font-size: 15px !important;
  line-height: 1.6 !important;

  margin: 0 0 9px !important;
  color: inherit !important;
}

.message-row .message p:last-child,
.message-row .message-bubble p:last-child,
.message-row .bubble p:last-child,
.message-row .prose p:last-child {
  margin-bottom: 0 !important;
}


/* Strip unwanted internal styling */

.message-row .message *,
.message-row .message-bubble *,
.message-row .bubble * {
  background: transparent !important;
  box-shadow: none !important;
  color: inherit !important;
}


/* Links */

.message-row .message a,
.message-row .message-bubble a {
  color: var(--twin-red-dark) !important;
  font-weight: 700 !important;
  text-decoration: underline;
}


/* =========================================================
   INPUT
   ========================================================= */

.input-row,
.gr-input-row,
.chat-input-row,
form[class*="input"] {
  align-items: stretch !important;
}


textarea,
input[type="text"] {

  background:
    rgba(4, 17, 29, 0.95) !important;

  border: 2px solid var(--twin-border) !important;

  color: var(--twin-text) !important;

  font-family:
    Georgia,
    'Times New Roman',
    serif !important;

  font-size: 15px !important;

  padding: 13px 15px !important;

  line-height: 1.45 !important;

  min-height: 50px !important;
}


textarea:focus,
input[type="text"]:focus {

  border-color: var(--twin-gold) !important;

  outline: none !important;

  box-shadow:
    0 0 0 2px rgba(242, 193, 78, 0.18) !important;
}


textarea::placeholder,
input::placeholder {
  color: var(--twin-muted) !important;
}


/* =========================================================
   BUTTONS
   ========================================================= */

button {

  font-family:
    Georgia,
    'Times New Roman',
    serif !important;

  letter-spacing: 0.08em !important;

  text-transform: uppercase !important;

  font-size: 11px !important;

  font-weight: 700 !important;

  border: 1px solid var(--twin-border) !important;

  background:
    rgba(11, 34, 54, 0.9) !important;

  color: var(--twin-gold-bright) !important;

  padding: 0 16px !important;

  min-height: 48px !important;

  align-self: stretch !important;

  display: inline-flex !important;

  align-items: center !important;
  justify-content: center !important;

  cursor: pointer;

  transition:
    all 0.18s ease !important;
}


button:hover {

  background:
    var(--twin-red) !important;

  border-color:
    var(--twin-gold) !important;

  color:
    #FFFFFF !important;

  transform:
    translateY(-1px);
}


/* ---------- Primary / Send button ---------- */

button.primary,
button[variant="primary"],
button.submit,
button.submit-button,
.submit-button,
button.lg.primary {

  background:
    linear-gradient(
      135deg,
      var(--twin-red),
      var(--twin-red-dark)
    ) !important;

  border:
    1px solid var(--twin-gold) !important;

  color:
    #FFFFFF !important;

  min-height:
    48px !important;
}


button.primary:hover,
button.submit:hover,
.submit-button:hover,
button.lg.primary:hover {

  background:
    var(--twin-gold) !important;

  border-color:
    var(--twin-gold-bright) !important;

  color:
    var(--twin-ink) !important;
}


/* Submit icon */

button.submit svg,
button.submit-button svg,
.submit-button svg,
button.primary svg,
button[variant="primary"] svg {

  width: 18px !important;
  height: 18px !important;

  margin: 0 auto !important;

  display: block !important;

  align-self: center !important;

  color: currentColor !important;
}


/* =========================================================
   EXAMPLE QUESTIONS
   ========================================================= */

.examples,
.examples-holder,
[data-testid="examples"] {

  background: transparent !important;

  padding: 0 !important;

  margin-top: 18px !important;
}


.examples table,
.examples-table {

  background: transparent !important;

  border: 0 !important;
}


.examples button,
.example,
.examples td button,
[data-testid="examples"] button {

  background:
    rgba(11, 34, 54, 0.85) !important;

  border:
    1px solid var(--twin-border) !important;

  color:
    var(--twin-parchment) !important;

  text-transform:
    none !important;

  letter-spacing:
    0 !important;

  font-family:
    Georgia,
    'Times New Roman',
    serif !important;

  font-size:
    13px !important;

  font-weight:
    400 !important;

  padding:
    11px 14px !important;

  text-align:
    left !important;

  min-height:
    0 !important;

  display:
    inline-block !important;
}


.examples button:hover,
.example:hover,
[data-testid="examples"] button:hover {

  border-color:
    var(--twin-gold) !important;

  color:
    var(--twin-gold-bright) !important;

  background:
    rgba(198, 40, 40, 0.35) !important;
}


/* =========================================================
   ICON BUTTONS
   ========================================================= */

.icon-button,
.chatbot .icon-button {

  color:
    var(--twin-muted) !important;

  background:
    transparent !important;

  border:
    0 !important;

  min-height:
    0 !important;

  padding:
    4px !important;

  display:
    inline-flex !important;

  align-items:
    center !important;

  justify-content:
    center !important;
}


.icon-button:hover,
.chatbot .icon-button:hover {

  color:
    var(--twin-gold-bright) !important;
}


/* =========================================================
   SCROLLBAR
   ========================================================= */

::-webkit-scrollbar {
  width: 10px;
  height: 10px;
}

::-webkit-scrollbar-track {
  background:
    var(--twin-ocean-deep);
}

::-webkit-scrollbar-thumb {
  background:
    var(--twin-border);

  border:
    1px solid var(--twin-ocean);
}

::-webkit-scrollbar-thumb:hover {
  background:
    var(--twin-red);
}


/* =========================================================
   TEXT SELECTION
   ========================================================= */

::selection {
  background:
    var(--twin-gold);

  color:
    var(--twin-ink);
}


/* =========================================================
   MOBILE
   ========================================================= */

@media (max-width: 640px) {

  .gradio-container {
    padding:
      22px 14px 36px !important;
  }

  .gradio-container h1 {
    font-size:
      23px !important;

    padding:
      14px 10px !important;
  }

  .gradio-container h1::before,
  .gradio-container h1::after {
    margin:
      0 7px;
  }

  .message-row .message,
  .message-row .message-bubble,
  .message-row .bubble {
    font-size:
      14px !important;
  }
}
"""


# =========================================================
# JavaScript
# =========================================================

JS = """
() => {

  /* Browser tab identity */
  document.title = 'Grand Line // Digital Twin';


  /* Automatically focus the message field */
  const focusInput = () => {

    const areas =
      document.querySelectorAll('textarea');

    if (areas.length) {
      areas[areas.length - 1].focus();
    }
  };


  setTimeout(focusInput, 300);


  /*
   * Re-focus the message field whenever Gradio
   * finishes generating a response.
   */

  const watchTextarea = (area) => {

    if (area.dataset.twinWatched) return;

    area.dataset.twinWatched = '1';

    let wasDisabled =
      area.disabled || area.readOnly;


    new MutationObserver(() => {

      const isDisabled =
        area.disabled || area.readOnly;

      if (wasDisabled && !isDisabled) {
        area.focus();
      }

      wasDisabled = isDisabled;

    }).observe(
      area,
      {
        attributes: true,
        attributeFilter: [
          'disabled',
          'readonly'
        ]
      }
    );
  };


  const scan = () =>
    document
      .querySelectorAll('textarea')
      .forEach(watchTextarea);


  setTimeout(scan, 500);


  new MutationObserver(scan)
    .observe(
      document.body,
      {
        childList: true,
        subtree: true
      }
    );
}
"""
