on run argv
	-- file name without extension, output posix path, pdf|pptx. The file must ALREADY be opened with: open -a "Microsoft PowerPoint" <file>
	set nm to item 1 of argv
	set outP to item 2 of argv
	set outKind to item 3 of argv
	with timeout of 80 seconds
		tell application "Microsoft PowerPoint"
			repeat with k from 1 to 20
				repeat with i from 1 to (count of presentations)
					set p to presentation i
					if ((name of p) as text) starts with nm then
						if outKind is "pdf" then
							save p in (POSIX file outP) as save as PDF
						else
							save p in (POSIX file outP) as save as Open XML presentation
						end if
						set nn to (name of p) as text
						close p saving no
						return "OK " & nn
					end if
				end repeat
				delay 1
			end repeat
		end tell
	end timeout
	return "NOT OPEN " & nm
end run
