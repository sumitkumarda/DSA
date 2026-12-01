# Run the current Python file
$file = Read-Host "Enter Python filename"

python $file

if ($LASTEXITCODE -ne 0) {
    Write-Host "Python program failed. Git push cancelled."
    exit
}

# Push changes to GitHub
git add -A

git diff --cached --quiet

if ($LASTEXITCODE -ne 0) {
    git commit -m "Auto update after successful run"

    if ($LASTEXITCODE -eq 0) {
        git push
    }
}
else {
    Write-Host "No new changes to push."
}