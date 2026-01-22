# DAY-1 Learnings

## New Concepts Learned

1. **Initializing a Git Repository**:
   - **What I Wanted to Do**: Start tracking changes in my project folder using Git.
   - **Why I Wanted to Do It**: To enable version control and keep a history of changes made to the project.
   - **What Action I Took**: Ran the command `git init` to initialize a new Git repository in the project folder.

2. **Staging and Committing Changes**:
   - **What I Wanted to Do**: Save the current state of my project files in Git.
   - **Why I Wanted to Do It**: To create a snapshot of the project that I can revert to if needed.
   - **What Action I Took**: Used `git add .` to stage all changes and `git commit -m "Initial commit"` to save them with a message.

3. **Connecting to a Remote Repository**:
   - **What I Wanted to Do**: Link my local repository to a remote repository on GitHub.
   - **Why I Wanted to Do It**: To back up my project and collaborate with others.
   - **What Action I Took**: Ran the command `git remote add origin <REMOTE_URL>` to connect the local repository to the remote repository.

4. **Renaming the Default Branch**:
   - **What I Wanted to Do**: Change the default branch name from `master` to `main`.
   - **Why I Wanted to Do It**: To follow modern Git conventions and ensure consistency with the remote repository.
   - **What Action I Took**: Used the command `git branch -M main` to rename the branch.

5. **Pushing Changes to Remote**:
   - **What I Wanted to Do**: Upload my local commits to the remote repository.
   - **Why I Wanted to Do It**: To ensure my changes are backed up and accessible from anywhere.
   - **What Action I Took**: Ran the command `git push -u origin main` to push the changes to the remote repository.

6. **Pulling Changes from Remote**:
   - **What I Wanted to Do**: Synchronize my local repository with the latest changes from the remote repository.
   - **Why I Wanted to Do It**: To ensure my local branch is up-to-date and avoid conflicts.
   - **What Action I Took**: Used the command `git pull origin main` to fetch and merge changes from the remote repository.

7. **Merging Unrelated Histories**:
   - **What I Wanted to Do**: Combine my local repository with a remote repository that had its own history.
   - **Why I Wanted to Do It**: To integrate the two repositories into a single shared history.
   - **What Action I Took**: Used the command `git pull origin main --allow-unrelated-histories` to merge the unrelated histories.

---

## Errors Faced and Debugging

1. **Error: `! [rejected] main -> main (fetch first)`**
   - **What I Did**: I tried to push my local changes to the remote repository using `git push origin main`.
   - **What the Error Meant**: The remote repository already contained commits that were not present in my local repository. Git rejected the push to prevent overwriting those changes.
   - **How I Resolved It**: I ran `git pull origin main` to fetch and merge the remote changes into my local branch. After resolving any conflicts, I committed the merge and then pushed the changes using `git push origin main`.

2. **Error: `fatal: refusing to merge unrelated histories`**
   - **What I Did**: I initialized a new Git repository locally and made some commits. Then, I tried to pull changes from a remote repository that already had its own history.
   - **What the Error Meant**: My local repository and the remote repository had no shared commit history, so Git refused to merge them automatically.
   - **How I Resolved It**: I used the command `git pull origin main --allow-unrelated-histories` to force Git to merge the two unrelated histories. After resolving any conflicts, I committed the merge and pushed the changes.

3. **Error: `Updates were rejected because the remote contains work that you do not have locally`**
   - **What I Did**: I attempted to push my local changes to the remote repository without first pulling the latest changes from the remote.
   - **What the Error Meant**: The remote repository had new commits that were not present in my local branch. Git rejected the push to avoid overwriting those changes.
   - **How I Resolved It**: I ran `git pull origin main` to fetch the remote changes. After resolving any merge conflicts, I staged the resolved files, committed the merge, and then pushed my changes using `git push origin main`.

---

