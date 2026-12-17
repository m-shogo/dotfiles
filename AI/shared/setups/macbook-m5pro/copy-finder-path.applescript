on run
    try
        tell application "Finder"
            if (count of Finder windows) is 0 then
                set targetFolder to desktop as alias
            else
                set targetFolder to (target of front Finder window) as alias
            end if
        end tell
        set the clipboard to POSIX path of targetFolder
        display notification "クリップボードにパスをコピーしました。" with title "フォルダのパスをコピー"
    on error errorMessage
        display alert "フォルダのパスをコピーできませんでした" message errorMessage
    end try
end run
