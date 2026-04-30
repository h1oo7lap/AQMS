src = open("air_quality_app.py", encoding="utf-8").read()

# Remove the second corrupt duplicate loop starting at "append(val_lbl)             font=ctk"
marker = 'append(val_lbl)             font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),'
idx = src.find(marker)
if idx == -1:
    print("Marker not found")
else:
    # Find the end: the last self._poll_time_lbls.append(time_lbl)
    end_marker = "self._poll_time_lbls.append(time_lbl)"
    end_idx = src.find(end_marker, idx)
    if end_idx == -1:
        print("End marker not found")
    else:
        end_idx += len(end_marker)
        # Remove from idx-1 (newline before) to end_idx
        # Go back to find the newline before idx
        start = src.rfind('\n', 0, idx) 
        src = src[:start] + src[end_idx:]
        open("air_quality_app.py", "w", encoding="utf-8").write(src)
        print("Done! Removed corrupt block from", start, "to", end_idx)
