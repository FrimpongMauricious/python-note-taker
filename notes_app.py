"""
My Notes — Tkinter Note Creation and Management Application
HCI Assignment 2

HCI Principles demonstrated:
  1. Visibility of System Status   — live status bar + top notification banner
  2. Error Prevention              — empty / overlength validation before commit
  3. Feedback                      — hover effects, confirmation dialogs, banners
  4. Recognition Rather than Recall — every control has a clear text label
  5. User Control and Freedom      — full undo/redo (Ctrl+Z / Ctrl+Y) for all
                                     add, edit, and delete actions; buttons grey
                                     out when history is empty (affordance)
  6. Minimalist Design (bonus)     — generous whitespace, only essential elements
"""

import copy
import tkinter as tk
from tkinter import font as tkfont

# ─────────────────────────────────────────────────────────────────────────────
#  Theme Dictionaries — every color value lives here; never hardcoded inline
# ─────────────────────────────────────────────────────────────────────────────

LIGHT_THEME = {
    # backgrounds
    "bg":                  "#F5F5F7",
    "header_bg":           "#FFFFFF",
    "list_bg":             "#F5F5F7",
    "status_bg":           "#EBEBED",
    "dialog_bg":           "#F5F5F7",
    # text
    "title_fg":            "#1A1A2E",
    "note_fg":             "#1A1A2E",
    "note_title_fg":       "#1A1A2E",
    "note_body_fg":        "#555570",
    "note_index_fg":       "#BABACE",
    "placeholder_fg":      "#A8A8B8",
    "placeholder_msg_fg":  "#BBBBCC",
    "counter_fg":          "#909090",
    "counter_warn_fg":     "#E67E22",
    "counter_err_fg":      "#C62828",
    # input
    "input_bg":            "#FFFFFF",
    "input_fg":            "#1A1A2E",
    "input_border":        "#C8C8D0",
    # note rows  (even = white, odd = soft grey)
    "note_even":           "#FFFFFF",
    "note_odd":            "#EFEFF4",
    "note_hover":          "#E3EDFB",
    # buttons — toggle
    "toggle_bg":           "#EFEFEF",
    "toggle_fg":           "#1A1A2E",
    "toggle_hover":        "#DCDCDC",
    # buttons — add
    "add_btn_bg":          "#4A90D9",
    "add_btn_fg":          "#FFFFFF",
    "add_btn_hover":       "#357ABD",
    # buttons — edit
    "edit_btn_bg":         "#EFEFEF",
    "edit_btn_fg":         "#333355",
    "edit_btn_hover":      "#DCDCDC",
    # buttons — delete
    "delete_fg":           "#CC4444",
    "delete_hover_fg":     "#AA1111",
    # dialog buttons
    "dlg_save_bg":         "#4A90D9",
    "dlg_save_fg":         "#FFFFFF",
    "dlg_save_hover":      "#357ABD",
    "dlg_cancel_bg":       "#E0E0E5",
    "dlg_cancel_fg":       "#333355",
    "dlg_cancel_hover":    "#CCCCCC",
    # confirm-delete dialog buttons
    "dlg_yes_bg":          "#D32F2F",
    "dlg_yes_fg":          "#FFFFFF",
    "dlg_yes_hover":       "#B71C1C",
    "dlg_no_bg":           "#E0E0E5",
    "dlg_no_fg":           "#333355",
    "dlg_no_hover":        "#CCCCCC",
    # top notification banner (vivid, same in both themes)
    "notif_add_bg":        "#388E3C",   # green  — note added
    "notif_del_bg":        "#C62828",   # red    — note deleted
    "notif_undo_bg":       "#1565C0",   # blue   — undo / redo
    "notif_fg":            "#FFFFFF",
    # misc
    "separator":           "#DCDCE0",
    "status_idle_fg":      "#808090",
    "status_ok_fg":        "#2E7D32",
    "status_err_fg":       "#C62828",
    "undo_disabled_fg":    "#C0C0CC",   # greyed text for disabled undo/redo buttons
}

DARK_THEME = {
    # backgrounds
    "bg":                  "#1E1E2E",
    "header_bg":           "#181825",
    "list_bg":             "#1E1E2E",
    "status_bg":           "#181825",
    "dialog_bg":           "#1E1E2E",
    # text
    "title_fg":            "#CDD6F4",
    "note_fg":             "#CDD6F4",
    "note_title_fg":       "#CDD6F4",
    "note_body_fg":        "#A6ADC8",
    "note_index_fg":       "#585B70",
    "placeholder_fg":      "#6C7086",
    "placeholder_msg_fg":  "#45475A",
    "counter_fg":          "#6C7086",
    "counter_warn_fg":     "#FAB387",
    "counter_err_fg":      "#F38BA8",
    # input
    "input_bg":            "#313244",
    "input_fg":            "#CDD6F4",
    "input_border":        "#45475A",
    # note rows  (even = slightly lighter dark, odd = slightly darker)
    "note_even":           "#24273A",
    "note_odd":            "#1E2030",
    "note_hover":          "#363A4F",
    # buttons — toggle
    "toggle_bg":           "#313244",
    "toggle_fg":           "#CDD6F4",
    "toggle_hover":        "#45475A",
    # buttons — add
    "add_btn_bg":          "#5B9BD5",
    "add_btn_fg":          "#FFFFFF",
    "add_btn_hover":       "#4A87C1",
    # buttons — edit
    "edit_btn_bg":         "#313244",
    "edit_btn_fg":         "#CDD6F4",
    "edit_btn_hover":      "#45475A",
    # buttons — delete
    "delete_fg":           "#E57373",
    "delete_hover_fg":     "#FFAAAA",
    # dialog buttons
    "dlg_save_bg":         "#5B9BD5",
    "dlg_save_fg":         "#FFFFFF",
    "dlg_save_hover":      "#4A87C1",
    "dlg_cancel_bg":       "#313244",
    "dlg_cancel_fg":       "#CDD6F4",
    "dlg_cancel_hover":    "#45475A",
    # confirm-delete dialog buttons
    "dlg_yes_bg":          "#EF5350",
    "dlg_yes_fg":          "#FFFFFF",
    "dlg_yes_hover":       "#C62828",
    "dlg_no_bg":           "#313244",
    "dlg_no_fg":           "#CDD6F4",
    "dlg_no_hover":        "#45475A",
    # top notification banner (vivid, same in both themes)
    "notif_add_bg":        "#388E3C",   # green
    "notif_del_bg":        "#C62828",   # red
    "notif_undo_bg":       "#1565C0",   # blue   — undo / redo
    "notif_fg":            "#FFFFFF",
    # misc
    "separator":           "#313244",
    "status_idle_fg":      "#6C7086",
    "status_ok_fg":        "#A6E3A1",
    "status_err_fg":       "#F38BA8",
    "undo_disabled_fg":    "#45475A",   # greyed text for disabled undo/redo buttons
}

MAX_TITLE_LEN = 80
MAX_BODY_LEN  = 500


# ─────────────────────────────────────────────────────────────────────────────
#  Tooltip — lightweight hover popup (no third-party deps)
# ─────────────────────────────────────────────────────────────────────────────

class Tooltip:
    """
    Shows a small popup label near the widget on mouse-enter and hides it on
    mouse-leave.  Call .set_text(str) to change the message at any time.
    Pass text=None (or empty string) to suppress the tooltip entirely.
    """

    _PAD   = 6    # inner padding (px)
    _DELAY = 400  # ms before tooltip appears

    def __init__(self, widget, text=""):
        self._widget  = widget
        self._text    = text
        self._win     = None   # the Toplevel popup
        self._job     = None   # pending after() id

        widget.bind("<Enter>", self._schedule, add="+")
        widget.bind("<Leave>", self._cancel,   add="+")
        widget.bind("<ButtonPress>", self._cancel, add="+")

    def set_text(self, text):
        self._text = text
        if self._win:
            self._win.destroy()
            self._win = None

    def _schedule(self, _event=None):
        self._cancel()
        if self._text:
            self._job = self._widget.after(self._PAD * 10 + self._DELAY,
                                           self._show)

    def _cancel(self, _event=None):
        if self._job:
            self._widget.after_cancel(self._job)
            self._job = None
        if self._win:
            self._win.destroy()
            self._win = None

    def _show(self):
        if not self._text:
            return
        w = self._widget
        x = w.winfo_rootx() + w.winfo_width() // 2
        y = w.winfo_rooty() + w.winfo_height() + 4
        self._win = tw = tk.Toplevel(w)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")
        tw.attributes("-topmost", True)
        lbl = tk.Label(
            tw, text=self._text, justify="left",
            background="#FFFDE7", foreground="#333333",
            relief=tk.SOLID, borderwidth=1,
            font=("Segoe UI", 9), padx=self._PAD, pady=self._PAD - 2,
        )
        lbl.pack()


# ─────────────────────────────────────────────────────────────────────────────
#  Main Application
# ─────────────────────────────────────────────────────────────────────────────

class App(tk.Tk):
    """Single-screen Note Manager — inherits from tk.Tk."""

    def __init__(self):
        super().__init__()

        # ── Window ───────────────────────────────────────────────────────── #
        self.title("My Notes")
        self.resizable(True, True)
        self.minsize(680, 480)
        self._center_window(960, 650)

        # ── State ────────────────────────────────────────────────────────── #
        # each note is  {"title": str, "body": str}
        self.notes          = []
        self.dark_mode      = False
        self.theme          = LIGHT_THEME
        self._notif_job     = None   # holds the after() id for banner auto-hide

        # ── Undo / Redo history ───────────────────────────────────────────── #
        # Each entry: {"notes": <deep copy of self.notes>, "label": <action str>}
        self._undo_stack    = []
        self._redo_stack    = []

        # ── Fonts ────────────────────────────────────────────────────────── #
        fams = tkfont.families()
        ff   = "Segoe UI" if "Segoe UI" in fams else \
               "Helvetica Neue" if "Helvetica Neue" in fams else "Arial"

        self.f_title   = tkfont.Font(family=ff, size=18, weight="bold")
        self.f_label   = tkfont.Font(family=ff, size=11)
        self.f_lbl_sm  = tkfont.Font(family=ff, size=10)
        self.f_btn     = tkfont.Font(family=ff, size=11, weight="bold")
        self.f_note_t  = tkfont.Font(family=ff, size=11, weight="bold")
        self.f_note_b  = tkfont.Font(family=ff, size=10)
        self.f_status  = tkfont.Font(family=ff, size=9)
        self.f_small   = tkfont.Font(family=ff, size=9)
        self.f_notif   = tkfont.Font(family=ff, size=10, weight="bold")

        self.setup_ui()

    # ── Helpers ──────────────────────────────────────────────────────────── #

    def _center_window(self, w, h):
        self.update_idletasks()
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        self.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")

    def _bind_hover(self, widget, key_normal, key_hover):
        """Attach enter/leave color-swap to any button using theme keys."""
        widget.bind("<Enter>", lambda _: widget.config(bg=self.theme[key_hover]))
        widget.bind("<Leave>", lambda _: widget.config(bg=self.theme[key_normal]))

    # ── UI Construction ───────────────────────────────────────────────────── #

    def setup_ui(self):
        """
        Build all UI regions:
          Row 0 — Header
          Row 1 — Notification banner  (hidden by default, auto-shows on add/delete)
          Row 2 — Separator
          Row 3 — Input section  (title field + body textarea)
          Row 4 — Separator
          Row 5 — Notes list     (weight=1, fills remaining space)
          Row 6 — Separator
          Row 7 — Status bar
        """
        t = self.theme
        self.configure(bg=t["bg"])

        for r in range(8):
            self.rowconfigure(r, weight=1 if r == 5 else 0)
        self.columnconfigure(0, weight=1)

        # ── Row 0: Header ────────────────────────────────────────────────── #
        self.frm_header = tk.Frame(self, bg=t["header_bg"])
        self.frm_header.grid(row=0, column=0, sticky="ew")
        self.frm_header.columnconfigure(0, weight=1)

        self.lbl_title = tk.Label(
            self.frm_header, text="  My Notes",
            font=self.f_title, bg=t["header_bg"], fg=t["title_fg"],
            anchor="w", pady=14,
        )
        self.lbl_title.grid(row=0, column=0, sticky="w", padx=(16, 0))

        # Undo button — disabled until there is history to revert
        # Icon: ↺ (U+21BA, anticlockwise open circle arrow — standard undo icon)
        self.btn_undo = tk.Button(
            self.frm_header, text="\u21ba",
            font=tkfont.Font(family="Segoe UI Symbol", size=14),
            bg=t["edit_btn_bg"], fg=t["edit_btn_fg"],
            disabledforeground=t["undo_disabled_fg"],
            activebackground=t["edit_btn_hover"], activeforeground=t["edit_btn_fg"],
            relief=tk.FLAT, cursor="", padx=8, pady=5,
            state=tk.DISABLED,
            command=self.undo,
        )
        self.btn_undo.grid(row=0, column=1, sticky="e", padx=(0, 2), pady=8)
        self.btn_undo.bind(
            "<Enter>",
            lambda e: self.btn_undo.config(bg=self.theme["edit_btn_hover"])
                      if self.btn_undo["state"] != tk.DISABLED else None,
        )
        self.btn_undo.bind("<Leave>", lambda e: self.btn_undo.config(bg=self.theme["edit_btn_bg"]))
        self._tooltip_undo = Tooltip(self.btn_undo, "")

        # Redo button — disabled until something has been undone
        # Icon: ↻ (U+21BB, clockwise open circle arrow — standard redo icon)
        self.btn_redo = tk.Button(
            self.frm_header, text="\u21bb",
            font=tkfont.Font(family="Segoe UI Symbol", size=14),
            bg=t["edit_btn_bg"], fg=t["edit_btn_fg"],
            disabledforeground=t["undo_disabled_fg"],
            activebackground=t["edit_btn_hover"], activeforeground=t["edit_btn_fg"],
            relief=tk.FLAT, cursor="", padx=8, pady=5,
            state=tk.DISABLED,
            command=self.redo,
        )
        self.btn_redo.grid(row=0, column=2, sticky="e", padx=(0, 10), pady=8)
        self.btn_redo.bind(
            "<Enter>",
            lambda e: self.btn_redo.config(bg=self.theme["edit_btn_hover"])
                      if self.btn_redo["state"] != tk.DISABLED else None,
        )
        self.btn_redo.bind("<Leave>", lambda e: self.btn_redo.config(bg=self.theme["edit_btn_bg"]))
        self._tooltip_redo = Tooltip(self.btn_redo, "")

        self.btn_toggle = tk.Button(
            self.frm_header, text=" \u263e  Dark Mode",
            font=self.f_label, bg=t["toggle_bg"], fg=t["toggle_fg"],
            activebackground=t["toggle_hover"], activeforeground=t["toggle_fg"],
            relief=tk.FLAT, cursor="hand2", padx=14, pady=7,
            command=self.toggle_dark_mode,
        )
        self.btn_toggle.grid(row=0, column=3, sticky="e", padx=(0, 16), pady=8)
        self._bind_hover(self.btn_toggle, "toggle_bg", "toggle_hover")

        # ── Row 1: Notification banner (hidden until triggered) ───────────── #
        self.frm_notif = tk.Frame(self, bg=t["notif_add_bg"])
        self.frm_notif.columnconfigure(0, weight=1)

        self.lbl_notif = tk.Label(
            self.frm_notif, text="",
            font=self.f_notif, bg=t["notif_add_bg"], fg=t["notif_fg"],
            anchor="center", pady=9,
        )
        self.lbl_notif.grid(row=0, column=0, sticky="ew")
        # Not gridded yet — _show_notification() will grid/ungrid it

        # ── Row 2: Separator ─────────────────────────────────────────────── #
        self.sep1 = tk.Frame(self, bg=t["separator"], height=1)
        self.sep1.grid(row=2, column=0, sticky="ew")

        # ── Row 3: Input section ─────────────────────────────────────────── #
        self.frm_input = tk.Frame(self, bg=t["bg"], padx=22, pady=16)
        self.frm_input.grid(row=3, column=0, sticky="ew")
        self.frm_input.columnconfigure(0, weight=1)
        self.frm_input.columnconfigure(1, weight=0)

        # — Title label
        self.lbl_input_title = tk.Label(
            self.frm_input, text="Note Title",
            font=self.f_lbl_sm, bg=t["bg"], fg=t["note_fg"], anchor="w",
        )
        self.lbl_input_title.grid(row=0, column=0, sticky="w", pady=(0, 3))

        # — Title entry (border wrapper gives it a visible 1-px border)
        self.frm_title_border = tk.Frame(
            self.frm_input, bg=t["input_border"], padx=1, pady=1
        )
        self.frm_title_border.grid(row=1, column=0, sticky="ew", padx=(0, 12))
        self.frm_title_border.columnconfigure(0, weight=1)

        self.ent_title = tk.Entry(
            self.frm_title_border,
            font=self.f_label, bg=t["input_bg"],
            fg=t["placeholder_fg"], insertbackground=t["input_fg"],
            relief=tk.FLAT, bd=0,
        )
        self.ent_title.grid(row=0, column=0, sticky="ew", ipady=8, padx=8)

        # Title placeholder
        self._title_ph_text = "Enter a title for your note..."
        self._title_ph_on   = True
        self.ent_title.insert(0, self._title_ph_text)
        self.ent_title.bind("<FocusIn>",  self._title_focus_in)
        self.ent_title.bind("<FocusOut>", self._title_focus_out)
        self.ent_title.bind("<Return>",   lambda _: self.txt_body.focus_set())

        # — Body label
        self.lbl_input_body = tk.Label(
            self.frm_input, text="Note Content",
            font=self.f_lbl_sm, bg=t["bg"], fg=t["note_fg"], anchor="w",
        )
        self.lbl_input_body.grid(row=2, column=0, sticky="w", pady=(10, 3))

        # — Body textarea (border wrapper)
        self.frm_body_border = tk.Frame(
            self.frm_input, bg=t["input_border"], padx=1, pady=1
        )
        self.frm_body_border.grid(row=3, column=0, sticky="ew", padx=(0, 12))
        self.frm_body_border.columnconfigure(0, weight=1)

        self.txt_body = tk.Text(
            self.frm_body_border,
            font=self.f_label, bg=t["input_bg"],
            fg=t["placeholder_fg"], insertbackground=t["input_fg"],
            relief=tk.FLAT, bd=0,
            height=4, wrap="word", undo=True,
        )
        self.txt_body.grid(row=0, column=0, sticky="ew", padx=8, pady=6)

        # Body placeholder
        self._body_ph_text = "Write your note content here..."
        self._body_ph_on   = True
        self.txt_body.insert("1.0", self._body_ph_text)
        self.txt_body.bind("<FocusIn>",    self._body_focus_in)
        self.txt_body.bind("<FocusOut>",   self._body_focus_out)
        self.txt_body.bind("<KeyRelease>", self._on_body_key)

        # — Add Note button (right column, spans title+body rows, anchored bottom)
        self.btn_add = tk.Button(
            self.frm_input, text="  + Add Note",
            font=self.f_btn, bg=t["add_btn_bg"], fg=t["add_btn_fg"],
            activebackground=t["add_btn_hover"], activeforeground=t["add_btn_fg"],
            relief=tk.FLAT, cursor="hand2", padx=22, pady=10,
            command=self.add_note,
        )
        self.btn_add.grid(row=1, column=1, rowspan=3, sticky="se")
        self._bind_hover(self.btn_add, "add_btn_bg", "add_btn_hover")

        # — Character counter (body)
        self.var_counter = tk.StringVar(value=f"0 / {MAX_BODY_LEN}")
        self.lbl_counter = tk.Label(
            self.frm_input, textvariable=self.var_counter,
            font=self.f_small, bg=t["bg"], fg=t["counter_fg"], anchor="w",
        )
        self.lbl_counter.grid(row=4, column=0, sticky="w", pady=(3, 0))

        # ── Row 4: Separator ─────────────────────────────────────────────── #
        self.sep2 = tk.Frame(self, bg=t["separator"], height=1)
        self.sep2.grid(row=4, column=0, sticky="ew")

        # ── Row 5: Scrollable notes list ─────────────────────────────────── #
        self.frm_list_outer = tk.Frame(self, bg=t["list_bg"])
        self.frm_list_outer.grid(row=5, column=0, sticky="nsew")
        self.frm_list_outer.rowconfigure(0, weight=1)
        self.frm_list_outer.columnconfigure(0, weight=1)

        self.canvas = tk.Canvas(
            self.frm_list_outer, bg=t["list_bg"],
            highlightthickness=0, bd=0,
        )
        self.vsb = tk.Scrollbar(
            self.frm_list_outer, orient="vertical", command=self.canvas.yview
        )
        self.canvas.configure(yscrollcommand=self.vsb.set)
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.vsb.grid(row=0, column=1, sticky="ns")

        self.frm_notes = tk.Frame(self.canvas, bg=t["list_bg"])
        self._cwin = self.canvas.create_window(
            (0, 0), window=self.frm_notes, anchor="nw"
        )
        self.frm_notes.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        self.canvas.bind(
            "<Configure>",
            lambda e: self.canvas.itemconfig(self._cwin, width=e.width)
        )
        self.bind_all("<MouseWheel>", self._mousewheel)

        # ── Row 6: Separator ─────────────────────────────────────────────── #
        self.sep3 = tk.Frame(self, bg=t["separator"], height=1)
        self.sep3.grid(row=6, column=0, sticky="ew")

        # ── Row 7: Status bar ─────────────────────────────────────────────── #
        self.frm_status = tk.Frame(self, bg=t["status_bg"])
        self.frm_status.grid(row=7, column=0, sticky="ew")
        self.frm_status.columnconfigure(0, weight=1)

        self.var_status = tk.StringVar(
            value="Ready \u2014 fill in a title and content, then click Add Note."
        )
        self.lbl_status = tk.Label(
            self.frm_status, textvariable=self.var_status,
            font=self.f_status, bg=t["status_bg"], fg=t["status_idle_fg"],
            anchor="w", padx=16, pady=5,
        )
        self.lbl_status.grid(row=0, column=0, sticky="ew")

        # ── Keyboard shortcuts (Ctrl+Z / Ctrl+Y / Ctrl+Shift+Z) ──────────── #
        # Check focus so Text widgets keep their native per-widget undo intact.
        self.bind("<Control-z>", lambda e: self.undo()
                  if not isinstance(self.focus_get(), tk.Text) else None)
        self.bind("<Control-y>", lambda e: self.redo()
                  if not isinstance(self.focus_get(), tk.Text) else None)
        self.bind("<Control-Z>", lambda e: self.redo()
                  if not isinstance(self.focus_get(), tk.Text) else None)

        self.refresh_notes_list()

    # ── Notification banner ───────────────────────────────────────────────── #

    def _show_notification(self, message, notif_type):
        """
        Slide in the top notification banner with the given message.
        notif_type: 'add'  → green background
                    'delete' → red background
        The banner auto-hides after 2 seconds.
        HCI — Visibility of System Status: immediate, prominent, color-coded.
        """
        # Cancel any pending hide so the timer resets on rapid actions
        if self._notif_job is not None:
            self.after_cancel(self._notif_job)
            self._notif_job = None

        t      = self.theme
        bg_key = {"add": "notif_add_bg", "delete": "notif_del_bg", "undo": "notif_undo_bg"}.get(
            notif_type, "notif_add_bg"
        )
        bg     = t[bg_key]
        fg     = t["notif_fg"]

        self.frm_notif.config(bg=bg)
        self.lbl_notif.config(text=f"  {message}  ", bg=bg, fg=fg)

        # Show the banner (insert it into row 1)
        self.frm_notif.grid(row=1, column=0, sticky="ew")

        # Schedule auto-hide after 2 000 ms
        self._notif_job = self.after(2000, self._hide_notification)

    def _hide_notification(self):
        """Remove the notification banner from the layout."""
        self.frm_notif.grid_remove()
        self._notif_job = None

    # ── Placeholder: Title ───────────────────────────────────────────────── #

    def _title_focus_in(self, event):
        """Clear the title placeholder as soon as the field gains focus."""
        if self._title_ph_on:
            self.ent_title.delete(0, tk.END)
            self.ent_title.config(fg=self.theme["input_fg"])
            self._title_ph_on = False

    def _title_focus_out(self, *_):
        """Restore title placeholder if the field was left empty."""
        if not self.ent_title.get().strip():
            self._title_ph_on = True
            self.ent_title.delete(0, tk.END)
            self.ent_title.insert(0, self._title_ph_text)
            self.ent_title.config(fg=self.theme["placeholder_fg"])

    # ── Placeholder: Body ────────────────────────────────────────────────── #

    def _body_focus_in(self, event):
        """Clear the body placeholder the moment the textarea gains focus."""
        if self._body_ph_on:
            self.txt_body.delete("1.0", tk.END)
            self.txt_body.config(fg=self.theme["input_fg"])
            self._body_ph_on = False

    def _body_focus_out(self, event):
        """Restore body placeholder if the textarea was left empty."""
        if not self.txt_body.get("1.0", "end-1c").strip():
            self._body_ph_on = True
            self.txt_body.delete("1.0", tk.END)
            self.txt_body.insert("1.0", self._body_ph_text)
            self.txt_body.config(fg=self.theme["placeholder_fg"])
            self.var_counter.set(f"0 / {MAX_BODY_LEN}")

    def _on_body_key(self, event):
        """Update the live character counter on every keystroke."""
        if self._body_ph_on:
            return
        n = len(self.txt_body.get("1.0", "end-1c"))
        self.var_counter.set(f"{n} / {MAX_BODY_LEN}")
        t = self.theme
        if n > MAX_BODY_LEN:
            self.lbl_counter.config(fg=t["counter_err_fg"])
        elif n > int(MAX_BODY_LEN * 0.85):
            self.lbl_counter.config(fg=t["counter_warn_fg"])
        else:
            self.lbl_counter.config(fg=t["counter_fg"])

    # ── Scroll ───────────────────────────────────────────────────────────── #

    def _mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    # ── Undo / Redo ───────────────────────────────────────────────────────── #

    def _push_undo(self, label):
        """
        Snapshot the current notes list onto the undo stack before any mutating
        action, then clear the redo stack (a new action invalidates undone future).
        HCI — User Control and Freedom: every destructive/mutating action is reversible.
        """
        self._undo_stack.append({"notes": copy.deepcopy(self.notes), "label": label})
        self._redo_stack.clear()
        self._update_undo_redo_buttons()

    def undo(self):
        """
        Restore the most recently saved snapshot.
        HCI — User Control and Freedom: Ctrl+Z reverses the last action.
        HCI — Visibility of System Status: blue banner announces what was undone.
        """
        if not self._undo_stack:
            return
        entry = self._undo_stack.pop()
        # Push current state onto redo stack so the action can be reapplied
        self._redo_stack.append({"notes": copy.deepcopy(self.notes), "label": entry["label"]})
        self.notes = entry["notes"]
        self.refresh_notes_list()
        msg = f'\u21a9  Undone: {entry["label"]}'
        self.update_status(msg, "idle")
        self._show_notification(msg, "undo")
        self._update_undo_redo_buttons()

    def redo(self):
        """
        Reapply the most recently undone action.
        HCI — User Control and Freedom: Ctrl+Y / Ctrl+Shift+Z re-applies undone work.
        """
        if not self._redo_stack:
            return
        entry = self._redo_stack.pop()
        self._undo_stack.append({"notes": copy.deepcopy(self.notes), "label": entry["label"]})
        self.notes = entry["notes"]
        self.refresh_notes_list()
        msg = f'\u21aa  Redone: {entry["label"]}'
        self.update_status(msg, "idle")
        self._show_notification(msg, "undo")
        self._update_undo_redo_buttons()

    def _update_undo_redo_buttons(self):
        """
        Enable or disable undo/redo buttons to reflect available history.
        HCI — Affordance: a greyed-out button communicates an unavailable action
        without requiring the user to try it and fail.
        """
        if self._undo_stack:
            top = self._undo_stack[-1]["label"]
            self.btn_undo.config(state=tk.NORMAL, cursor="hand2")
            self.btn_undo.config(text=f" \u21a9  Undo: {top[:22]}" if len(top) <= 22
                                 else f" \u21a9  Undo: {top[:22]}\u2026")
        else:
            self.btn_undo.config(state=tk.DISABLED, cursor="", text=" \u21a9  Undo")

        if self._redo_stack:
            top = self._redo_stack[-1]["label"]
            self.btn_redo.config(state=tk.NORMAL, cursor="hand2")
            self.btn_redo.config(text=f" \u21aa  Redo: {top[:22]}" if len(top) <= 22
                                 else f" \u21aa  Redo: {top[:22]}\u2026")
        else:
            self.btn_redo.config(state=tk.DISABLED, cursor="", text=" \u21aa  Redo")

    # ── Core actions ─────────────────────────────────────────────────────── #

    def add_note(self):
        """
        Validate both fields and append the new note to self.notes.
        HCI — Error Prevention: checks every constraint before committing.
        HCI — Feedback: green notification banner appears for 2 seconds.
        """
        raw_title = "" if self._title_ph_on else self.ent_title.get()
        raw_body  = "" if self._body_ph_on  else self.txt_body.get("1.0", "end-1c")
        title = raw_title.strip()
        body  = raw_body.strip()

        if not title:
            self.update_status("Please enter a title for your note.", "error")
            self.ent_title.focus_set()
            return
        if len(title) > MAX_TITLE_LEN:
            self.update_status(
                f"Title exceeds {MAX_TITLE_LEN} characters — please shorten it.", "error"
            )
            return
        if not body:
            self.update_status("Please enter some content for your note.", "error")
            self.txt_body.focus_set()
            return
        if len(body) > MAX_BODY_LEN:
            self.update_status(
                f"Content exceeds {MAX_BODY_LEN} characters — please shorten it.", "error"
            )
            return

        # Commit — snapshot state first so the add can be undone
        self._push_undo(f'Added "{title}"')
        self.notes.append({"title": title, "body": body})
        self.refresh_notes_list()

        # Reset title
        self._title_ph_on = True
        self.ent_title.delete(0, tk.END)
        self.ent_title.insert(0, self._title_ph_text)
        self.ent_title.config(fg=self.theme["placeholder_fg"])

        # Reset body
        self._body_ph_on = True
        self.txt_body.delete("1.0", tk.END)
        self.txt_body.insert("1.0", self._body_ph_text)
        self.txt_body.config(fg=self.theme["placeholder_fg"])

        self.var_counter.set(f"0 / {MAX_BODY_LEN}")
        self.lbl_counter.config(fg=self.theme["counter_fg"])
        self.ent_title.focus_set()

        msg = f'Note "{title}" added successfully.'
        self.update_status(msg, "success")
        self._show_notification(msg, "add")           # green banner for 2 s

    def delete_note(self, index):
        """
        Show a Yes / No confirmation dialog before deleting.
        HCI — Error Prevention: destructive action requires explicit confirmation.
        HCI — User Control and Freedom: user can always cancel.
        """
        if not (0 <= index < len(self.notes)):
            return

        note_title = self.notes[index]["title"]
        t          = self.theme

        # ── Confirmation dialog ───────────────────────────────────────────── #
        dlg = tk.Toplevel(self)
        dlg.title("Confirm Delete")
        dlg.resizable(False, False)
        dlg.configure(bg=t["dialog_bg"])
        dlg.grab_set()
        dlg.focus_set()

        # Center relative to main window
        dlg.update_idletasks()
        mw, mh = self.winfo_width(),  self.winfo_height()
        mx, my = self.winfo_rootx(),  self.winfo_rooty()
        dw, dh = 480, 260
        dlg.geometry(f"{dw}x{dh}+{mx+(mw-dw)//2}+{my+(mh-dh)//2}")
        dlg.columnconfigure(0, weight=1)

        # Warning icon + heading
        tk.Label(
            dlg, text="  Delete Note?",
            font=self.f_title, bg=t["dialog_bg"], fg=t["dlg_yes_bg"],
            anchor="w", pady=14,
        ).grid(row=0, column=0, sticky="ew", padx=20)

        tk.Frame(dlg, bg=t["separator"], height=1).grid(
            row=1, column=0, sticky="ew"
        )

        # Message body
        # Truncate note title in message if very long
        display = (note_title[:40] + "...") if len(note_title) > 40 else note_title
        tk.Label(
            dlg,
            text=f'Are you sure you want to delete\n"{display}"?\n\nYou can undo this with Ctrl+Z.',
            font=self.f_label, bg=t["dialog_bg"], fg=t["note_fg"],
            anchor="center", justify="center",
        ).grid(row=2, column=0, sticky="ew", padx=24, pady=(14, 10))

        tk.Frame(dlg, bg=t["separator"], height=1).grid(
            row=3, column=0, sticky="ew"
        )

        # Buttons
        frm_btns = tk.Frame(dlg, bg=t["dialog_bg"], padx=20, pady=12)
        frm_btns.grid(row=4, column=0, sticky="ew")
        frm_btns.columnconfigure(0, weight=1)

        confirmed = {"value": False}   # mutable cell so inner funcs can write it

        def on_no():
            dlg.destroy()
            self.update_status("Deletion cancelled.", "idle")

        def on_yes():
            confirmed["value"] = True
            dlg.destroy()

        btn_no = tk.Button(
            frm_btns, text="  No, Keep It  ",
            font=self.f_label, bg=t["dlg_no_bg"], fg=t["dlg_no_fg"],
            activebackground=t["dlg_no_hover"], relief=tk.FLAT,
            cursor="hand2", padx=14, pady=7, command=on_no,
        )
        btn_no.grid(row=0, column=0, sticky="w")
        btn_no.bind("<Enter>", lambda _: btn_no.config(bg=t["dlg_no_hover"]))
        btn_no.bind("<Leave>", lambda _: btn_no.config(bg=t["dlg_no_bg"]))

        btn_yes = tk.Button(
            frm_btns, text="  Yes, Delete  ",
            font=self.f_btn, bg=t["dlg_yes_bg"], fg=t["dlg_yes_fg"],
            activebackground=t["dlg_yes_hover"], relief=tk.FLAT,
            cursor="hand2", padx=14, pady=7, command=on_yes,
        )
        btn_yes.grid(row=0, column=1, sticky="e")
        btn_yes.bind("<Enter>", lambda _: btn_yes.config(bg=t["dlg_yes_hover"]))
        btn_yes.bind("<Leave>", lambda _: btn_yes.config(bg=t["dlg_yes_bg"]))

        dlg.bind("<Return>", lambda _: on_yes())
        dlg.bind("<Escape>", lambda _: on_no())

        btn_no.focus_set()              # default focus on safe option
        dlg.wait_window()               # block until dialog closed

        # Act on the answer after dialog is gone
        if confirmed["value"] and 0 <= index < len(self.notes):
            removed = self.notes[index]["title"]
            self._push_undo(f'Deleted "{removed}"')
            self.notes.pop(index)
            self.refresh_notes_list()
            msg = f'Note "{removed}" deleted.'
            self.update_status(msg, "success")
            self._show_notification(msg, "delete")    # red banner for 2 s

    def edit_note(self, index):
        """
        Open a modal Toplevel dialog pre-filled with the note's current data.
        Saving commits the changes; Cancel discards them.
        HCI — User Control and Freedom: the user can always revise a note.
        """
        if not (0 <= index < len(self.notes)):
            return

        note = self.notes[index]
        t    = self.theme

        dlg = tk.Toplevel(self)
        dlg.title("Edit Note")
        dlg.resizable(False, False)
        dlg.configure(bg=t["dialog_bg"])
        dlg.grab_set()
        dlg.focus_set()

        dlg.update_idletasks()
        mw, mh = self.winfo_width(), self.winfo_height()
        mx, my = self.winfo_rootx(), self.winfo_rooty()
        dw, dh = 560, 420
        dlg.geometry(f"{dw}x{dh}+{mx+(mw-dw)//2}+{my+(mh-dh)//2}")

        dlg.columnconfigure(0, weight=1)
        dlg.rowconfigure(2, weight=1)

        # Header
        tk.Label(
            dlg, text="  Edit Note",
            font=self.f_title, bg=t["dialog_bg"], fg=t["title_fg"],
            anchor="w", pady=12,
        ).grid(row=0, column=0, sticky="ew", padx=20)

        tk.Frame(dlg, bg=t["separator"], height=1).grid(row=1, column=0, sticky="ew")

        # Fields frame
        frm_fields = tk.Frame(dlg, bg=t["dialog_bg"], padx=20, pady=14)
        frm_fields.grid(row=2, column=0, sticky="nsew")
        frm_fields.columnconfigure(0, weight=1)
        frm_fields.rowconfigure(3, weight=1)

        # Title field
        tk.Label(
            frm_fields, text="Title",
            font=self.f_lbl_sm, bg=t["dialog_bg"], fg=t["note_fg"], anchor="w"
        ).grid(row=0, column=0, sticky="w", pady=(0, 3))

        frm_tb = tk.Frame(frm_fields, bg=t["input_border"], padx=1, pady=1)
        frm_tb.grid(row=1, column=0, sticky="ew")
        frm_tb.columnconfigure(0, weight=1)

        dlg_ent_title = tk.Entry(
            frm_tb, font=self.f_label,
            bg=t["input_bg"], fg=t["input_fg"],
            insertbackground=t["input_fg"], relief=tk.FLAT, bd=0,
        )
        dlg_ent_title.grid(row=0, column=0, sticky="ew", ipady=8, padx=8)
        dlg_ent_title.insert(0, note["title"])

        # Body field
        tk.Label(
            frm_fields, text="Content",
            font=self.f_lbl_sm, bg=t["dialog_bg"], fg=t["note_fg"], anchor="w"
        ).grid(row=2, column=0, sticky="w", pady=(12, 3))

        frm_bb = tk.Frame(frm_fields, bg=t["input_border"], padx=1, pady=1)
        frm_bb.grid(row=3, column=0, sticky="nsew")
        frm_bb.columnconfigure(0, weight=1)

        dlg_txt_body = tk.Text(
            frm_bb, font=self.f_label,
            bg=t["input_bg"], fg=t["input_fg"],
            insertbackground=t["input_fg"], relief=tk.FLAT, bd=0,
            height=7, wrap="word", undo=True,
        )
        dlg_txt_body.grid(row=0, column=0, sticky="nsew", padx=8, pady=6)
        dlg_txt_body.insert("1.0", note["body"])

        # Separator + buttons
        tk.Frame(dlg, bg=t["separator"], height=1).grid(row=3, column=0, sticky="ew")

        frm_btns = tk.Frame(dlg, bg=t["dialog_bg"], padx=20, pady=12)
        frm_btns.grid(row=4, column=0, sticky="ew")
        frm_btns.columnconfigure(0, weight=1)

        def save():
            new_title = dlg_ent_title.get().strip()
            new_body  = dlg_txt_body.get("1.0", "end-1c").strip()
            if not new_title:
                self.update_status("Title cannot be empty.", "error"); return
            if len(new_title) > MAX_TITLE_LEN:
                self.update_status(f"Title exceeds {MAX_TITLE_LEN} characters.", "error"); return
            if not new_body:
                self.update_status("Content cannot be empty.", "error"); return
            if len(new_body) > MAX_BODY_LEN:
                self.update_status(f"Content exceeds {MAX_BODY_LEN} characters.", "error"); return
            self._push_undo(f'Edited "{note["title"]}"')
            self.notes[index] = {"title": new_title, "body": new_body}
            self.refresh_notes_list()
            msg = f'Note "{new_title}" updated successfully.'
            self.update_status(msg, "success")
            self._show_notification(msg, "add")       # green banner for 2 s
            dlg.destroy()

        def cancel():
            dlg.destroy()
            self.update_status("Edit cancelled.", "idle")

        btn_cancel = tk.Button(
            frm_btns, text="  Cancel  ",
            font=self.f_label, bg=t["dlg_cancel_bg"], fg=t["dlg_cancel_fg"],
            activebackground=t["dlg_cancel_hover"], relief=tk.FLAT,
            cursor="hand2", padx=14, pady=7, command=cancel,
        )
        btn_cancel.grid(row=0, column=0, sticky="w")
        btn_cancel.bind("<Enter>", lambda _: btn_cancel.config(bg=t["dlg_cancel_hover"]))
        btn_cancel.bind("<Leave>", lambda _: btn_cancel.config(bg=t["dlg_cancel_bg"]))

        btn_save = tk.Button(
            frm_btns, text="  Save Changes  ",
            font=self.f_btn, bg=t["dlg_save_bg"], fg=t["dlg_save_fg"],
            activebackground=t["dlg_save_hover"], relief=tk.FLAT,
            cursor="hand2", padx=18, pady=7, command=save,
        )
        btn_save.grid(row=0, column=1, sticky="e")
        btn_save.bind("<Enter>", lambda _: btn_save.config(bg=t["dlg_save_hover"]))
        btn_save.bind("<Leave>", lambda _: btn_save.config(bg=t["dlg_save_bg"]))

        dlg.bind("<Return>", lambda _: save())
        dlg.bind("<Escape>", lambda _: cancel())

        dlg_ent_title.focus_set()
        dlg.wait_window()

    def toggle_dark_mode(self):
        self.dark_mode = not self.dark_mode
        self.theme     = DARK_THEME if self.dark_mode else LIGHT_THEME
        self.btn_toggle.config(
            text=" \u2600  Light Mode" if self.dark_mode else " \u263e  Dark Mode"
        )
        self._apply_theme()
        self.update_status(
            "Switched to Dark Mode." if self.dark_mode else "Switched to Light Mode.",
            "idle"
        )

    def update_status(self, message, msg_type="idle"):
        """
        Update status bar text and color.
        msg_type: 'idle' | 'success' | 'error'
        HCI — Visibility of System Status.
        """
        t = self.theme
        colors = {
            "idle":    t["status_idle_fg"],
            "success": t["status_ok_fg"],
            "error":   t["status_err_fg"],
        }
        self.var_status.set(message)
        self.lbl_status.config(fg=colors.get(msg_type, t["status_idle_fg"]))

    # ── Notes list rendering ──────────────────────────────────────────────── #

    def refresh_notes_list(self):
        """
        Destroy all note row widgets and rebuild from self.notes.
        Even-index rows → white / light-dark.  Odd-index rows → grey / darker-dark.
        """
        t = self.theme

        for child in self.frm_notes.winfo_children():
            child.destroy()

        if not self.notes:
            tk.Label(
                self.frm_notes,
                text="No notes yet.   Fill in the form above and click  + Add Note.",
                font=self.f_label, bg=t["list_bg"], fg=t["placeholder_msg_fg"],
                anchor="center",
            ).pack(pady=60)
            return

        for i, note in enumerate(self.notes):
            row_bg = t["note_even"] if i % 2 == 0 else t["note_odd"]
            self._make_note_row(i, note, row_bg)

    def _make_note_row(self, index, note, bg):
        """
        Build one note card row:
          col 0 — row number
          col 1 — title (bold) + body preview
          col 2 — Edit button
          col 3 — Delete (🗑) button
        """
        t = self.theme

        row = tk.Frame(self.frm_notes, bg=bg)
        row.pack(fill="x", side="top")
        row.columnconfigure(1, weight=1)

        # Index number
        lbl_idx = tk.Label(
            row, text=f"{index + 1}.",
            font=self.f_small, bg=bg, fg=t["note_index_fg"],
            width=3, anchor="e",
        )
        lbl_idx.grid(row=0, column=0, rowspan=2, sticky="ns", padx=(14, 0), pady=14)

        # Title (bold)
        lbl_note_title = tk.Label(
            row, text=note["title"],
            font=self.f_note_t, bg=bg, fg=t["note_title_fg"],
            anchor="w", justify="left",
        )
        lbl_note_title.grid(row=0, column=1, sticky="ew", padx=(12, 8), pady=(12, 1))

        # Body preview — first 120 chars
        preview = note["body"]
        if len(preview) > 120:
            preview = preview[:120].rstrip() + "..."
        lbl_note_body = tk.Label(
            row, text=preview,
            font=self.f_note_b, bg=bg, fg=t["note_body_fg"],
            anchor="w", justify="left", wraplength=620,
        )
        lbl_note_body.grid(row=1, column=1, sticky="ew", padx=(12, 8), pady=(0, 12))

        # Edit button
        btn_edit = tk.Button(
            row, text="  Edit  ",
            font=self.f_small, bg=t["edit_btn_bg"], fg=t["edit_btn_fg"],
            activebackground=t["edit_btn_hover"], activeforeground=t["edit_btn_fg"],
            relief=tk.FLAT, cursor="hand2",
            command=lambda idx=index: self.edit_note(idx),
        )
        btn_edit.grid(row=0, column=2, rowspan=2, sticky="e", padx=(0, 6), pady=10)

        # Delete button
        btn_del = tk.Button(
            row, text="  \U0001f5d1  ",
            font=self.f_btn, bg=bg, fg=t["delete_fg"],
            activebackground=bg, activeforeground=t["delete_hover_fg"],
            relief=tk.FLAT, cursor="hand2",
            command=lambda idx=index: self.delete_note(idx),
        )
        btn_del.grid(row=0, column=3, rowspan=2, sticky="e", padx=(0, 14), pady=10)

        # Row hover — all children change bg together
        all_w = [row, lbl_idx, lbl_note_title, lbl_note_body, btn_edit, btn_del]
        for w in all_w:
            w.bind("<Enter>", lambda _, ws=all_w:        self._row_enter(ws))
            w.bind("<Leave>", lambda _, ws=all_w, orig=bg: self._row_leave(ws, orig))

        # Edit button independent bg hover
        btn_edit.bind("<Enter>",
            lambda e, b=btn_edit: b.config(bg=self.theme["edit_btn_hover"]), add="+")
        btn_edit.bind("<Leave>",
            lambda e, b=btn_edit: b.config(bg=self.theme["edit_btn_bg"]), add="+")

        # Delete button fg hover
        btn_del.bind("<Enter>",
            lambda e, b=btn_del: b.config(fg=self.theme["delete_hover_fg"]), add="+")
        btn_del.bind("<Leave>",
            lambda e, b=btn_del: b.config(fg=self.theme["delete_fg"]), add="+")

    def _row_enter(self, widgets):
        hover = self.theme["note_hover"]
        for w in widgets:
            try:
                w.config(bg=hover)
            except tk.TclError:
                pass

    def _row_leave(self, widgets, orig_bg):
        for w in widgets:
            try:
                w.config(bg=orig_bg)
            except tk.TclError:
                pass

    # ── Theme application ─────────────────────────────────────────────────── #

    def _apply_theme(self):
        """Re-style every persistent widget with the current theme, then rebuild list."""
        t = self.theme

        self.configure(bg=t["bg"])
        self.sep1.config(bg=t["separator"])
        self.sep2.config(bg=t["separator"])
        self.sep3.config(bg=t["separator"])

        # Header
        self.frm_header.config(bg=t["header_bg"])
        self.lbl_title.config(bg=t["header_bg"], fg=t["title_fg"])
        self.btn_undo.config(
            bg=t["edit_btn_bg"], fg=t["edit_btn_fg"],
            disabledforeground=t["undo_disabled_fg"],
            activebackground=t["edit_btn_hover"],
        )
        self.btn_redo.config(
            bg=t["edit_btn_bg"], fg=t["edit_btn_fg"],
            disabledforeground=t["undo_disabled_fg"],
            activebackground=t["edit_btn_hover"],
        )
        self.btn_toggle.config(
            bg=t["toggle_bg"], fg=t["toggle_fg"],
            activebackground=t["toggle_hover"], activeforeground=t["toggle_fg"],
        )

        # Notification banner (if currently visible, re-apply fg only;
        # bg stays vivid red/green regardless of theme)
        if self.frm_notif.winfo_ismapped():
            self.lbl_notif.config(fg=t["notif_fg"])

        # Input section
        self.frm_input.config(bg=t["bg"])
        self.lbl_input_title.config(bg=t["bg"], fg=t["note_fg"])
        self.lbl_input_body.config(bg=t["bg"],  fg=t["note_fg"])
        self.frm_title_border.config(bg=t["input_border"])
        self.frm_body_border.config(bg=t["input_border"])
        self.ent_title.config(
            bg=t["input_bg"], insertbackground=t["input_fg"],
            fg=t["placeholder_fg"] if self._title_ph_on else t["input_fg"],
        )
        self.txt_body.config(
            bg=t["input_bg"], insertbackground=t["input_fg"],
            fg=t["placeholder_fg"] if self._body_ph_on else t["input_fg"],
        )
        self.lbl_counter.config(bg=t["bg"], fg=t["counter_fg"])
        self.btn_add.config(
            bg=t["add_btn_bg"], fg=t["add_btn_fg"],
            activebackground=t["add_btn_hover"],
        )

        # List area
        self.frm_list_outer.config(bg=t["list_bg"])
        self.canvas.config(bg=t["list_bg"])
        self.frm_notes.config(bg=t["list_bg"])

        # Status bar
        self.frm_status.config(bg=t["status_bg"])
        self.lbl_status.config(bg=t["status_bg"])

        # Rebuild note rows with new palette
        self.refresh_notes_list()


# ─────────────────────────────────────────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app = App()
    app.mainloop()
