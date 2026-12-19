# youtube-auto
Automated Denmark YouTube videos. A video is a folder under `videos/` (script + engine); GitHub Actions
renders it (`.github/workflows/render.yml`). `setup.sh` rebuilds the /root layout the scripts expect.
See PIPELINE.md for the pipeline notes. YouTube upload is not set up yet.

Two channels: Denmark (videos/<slug> copied from videos/windback, see TEMPLATE.md) and Finance (English money history + news, copied from videos/finance_tpl, engine in fin/). See TEMPLATE.md.
