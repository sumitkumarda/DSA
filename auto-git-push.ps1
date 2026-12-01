while ($true) {
    $changes = git status --porcelain

    if ($changes) {
        git add -A

        if (git diff --cached --quiet) {
            # No staged changes
        }
        else {
            $msg = "Auto commit: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"

            git commit -m $msg

            if ($LASTEXITCODE -eq 0) {
                git push
            }
        }
    }

    Start-Sleep -Seconds 5
}