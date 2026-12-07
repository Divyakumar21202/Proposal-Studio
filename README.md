<div align="center">
  <img src="assets/social-preview.png" alt="Proposal Studio — profile-grounded job proposal writing" width="100%">
  <h1><img src="assets/proposal-studio-logo.svg" alt="" width="40" height="40" align="middle"> Proposal Studio</h1>
  <p><strong>Turn real experience into a better introduction.</strong></p>
  <p>Generate a clear, tailored job proposal without inventing your story.</p>
</div>

## How it works

Upload a PDF or TXT profile, paste a job description, and generate a draft grounded in your experience. Review it, then download it as a text file.

## Run locally

1. Install dependencies: `pip install -r requirements.txt`
2. Add `OPENAI_API_KEY=your-api-key` to `.env` in the project directory.
3. Run `streamlit run streamlit_app.py` and open the local URL.

## Privacy

Your profile, job description, and optional guidance are sent to OpenAI when generating a draft. The `user_data/` folder is ignored by Git because it may contain private profile information.

## Contributing

Contributions and fixes are welcome.

