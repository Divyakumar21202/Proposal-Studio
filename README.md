# Job Proposal Maker

- AI Agent Application which helps to create job proposal based on given information and data in form of .txt/.pdf files.
- The browser UI is built in Python with Streamlit.

## Run the app

1. Install the dependencies with `pip install -r requirements.txt`.
2. Set `OPENAI_API_KEY` in a `.env` file in the project directory.
3. Run `streamlit run streamlit_app.py` and open the local address shown in your browser.
4. Upload a PDF/TXT profile or select one from `user_data`, paste a job description, and generate a proposal.

The browser UI is the recommended way to use the app. The original interactive CLI remains available with `python main.py`.
Profile text and job descriptions are sent to OpenAI when a proposal is generated.

The `user_data` folder is ignored by Git because it may contain private profile information.

## Contribution

- Contributions are welcome. Feel free to open an issue or fix the issue.


