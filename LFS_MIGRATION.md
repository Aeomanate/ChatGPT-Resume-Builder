# Git LFS setup for the example resume

`MyCurrentResume.docx` is intentionally a binary sample. Before the first repository push, track it with Git LFS so the example is stored as an LFS object rather than a normal Git blob.

From the repository root, with Git LFS installed:

```sh
git lfs install
git lfs track "MyCurrentResume.docx"
git add .gitattributes MyCurrentResume.docx
git lfs ls-files
```

Confirm that `MyCurrentResume.docx` appears in `git lfs ls-files`, then commit and push normally. Git LFS uploads the binary object during the push.

Do not commit a hand-written LFS pointer without uploading the matching LFS object. A pointer without its object makes the example unavailable to people cloning the repository.
