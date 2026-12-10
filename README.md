# Resume analyzer
Compare a plain-text resume with a job description locally. The examples use an IT service desk role.

## First run
Install Python 3.12. Open a terminal in this extracted folder. On Windows you can type cmd into the File Explorer address bar and press Enter. Run each line separately. If Windows only recognizes py, use py in place of python.

```sh
python -m pip install -r requirements.txt
python app.py
```

Expect Windows, VPN and ServiceNow as matches. Active Directory and Outlook appear as terms to review. Add Outlook to the fictional sample resume and run again to see the change.

## Try your own files
Save two UTF-8 plain text files outside the repository. Provide the resume first and job description second.

```sh
python app.py "../my-resume.txt" "../my-job.txt"
```

Keep personal files off GitHub. Only add skills to your resume that reflect your experience.

## How it works
The script looks for phrases from the SKILLS list in both files. Edit the list to cover more roles. Separately, it uses TF-IDF and cosine similarity to estimate word overlap from 0 to 1. This number cannot predict hiring decisions. The keyword list misses synonyms and cannot tell whether a skill is optional or whether someone has experience with it.
