### Create env and activate it :
```bash
conda create -n maash python=3.12 -y
conda activate maash
conda deactivate
```
--------------------------
### Install Depe:
```bash
uv add azure-core azure-search-documents openai
```
---------------------------
* Add your credentials after copying `upload_docs _example.sh` to `upload_docs.sh`
* Add your API keys and endpoint credentials after copying `src/.env.example` to `.env.dev`
---------------------------
### RUN the app:
```bash
uvicorn maash.main:app --app-dir src --reload
```
-----------------------------