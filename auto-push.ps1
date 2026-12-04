
git add .

git diff --cached --quiet

if ($LASTEXITCODE -ne 0) {
    git commit -m "Automatic update after code execution"
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Commit failed!"
        exit 1
    }
}

git push origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host "Successfully pushed to GitHub!"
}
