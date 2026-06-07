import tkinter as tk
from tkinter import ttk


class IPv4ConverterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Conversor IPv4")
        self.geometry("560x430")
        self.minsize(500, 390)

        self.mode = tk.StringVar(value="decimal_to_binary")
        self.input_value = tk.StringVar()
        self.status_message = tk.StringVar(value="Ingresa una direccion IPv4 para convertir.")

        self._configure_style()
        self._build_ui()
        self._update_mode_help()

    def _configure_style(self):
        self.configure(bg="#f4f7fb")

        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure("TFrame", background="#f4f7fb")
        style.configure("Card.TFrame", background="#ffffff", relief="flat")
        style.configure("TLabel", background="#f4f7fb", foreground="#1f2937", font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI Semibold", 20), foreground="#111827")
        style.configure("Subtitle.TLabel", foreground="#6b7280", font=("Segoe UI", 10))
        style.configure("Card.TLabel", background="#ffffff")
        style.configure("Status.TLabel", background="#ffffff", foreground="#b91c1c", font=("Segoe UI", 10))
        style.configure("Success.TLabel", background="#ffffff", foreground="#047857", font=("Segoe UI", 10))
        style.configure("TRadiobutton", background="#ffffff", foreground="#1f2937", font=("Segoe UI", 10))
        style.configure(
            "TButton",
            font=("Segoe UI Semibold", 10),
            padding=(14, 8),
            background="#2563eb",
            foreground="#ffffff",
            borderwidth=0,
        )
        style.map(
            "TButton",
            background=[("active", "#1d4ed8"), ("pressed", "#1e40af")],
            foreground=[("disabled", "#d1d5db")],
        )
        style.configure(
            "TEntry",
            fieldbackground="#ffffff",
            bordercolor="#d1d5db",
            lightcolor="#2563eb",
            darkcolor="#d1d5db",
            padding=8,
        )

    def _build_ui(self):
        root = ttk.Frame(self, padding=24)
        root.pack(fill=tk.BOTH, expand=True)

        ttk.Label(root, text="Conversor de direcciones IPv4", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            root,
            text="Convierte octetos entre decimal y binario con validacion por formato.",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(4, 18))

        card = ttk.Frame(root, style="Card.TFrame", padding=20)
        card.pack(fill=tk.BOTH, expand=True)

        ttk.Label(card, text="Modo de conversion", style="Card.TLabel").pack(anchor="w")

        mode_frame = ttk.Frame(card, style="Card.TFrame")
        mode_frame.pack(fill=tk.X, pady=(8, 18))

        decimal_radio = ttk.Radiobutton(
            mode_frame,
            text="Decimal -> Binario",
            value="decimal_to_binary",
            variable=self.mode,
            command=self._update_mode_help,
        )
        decimal_radio.pack(side=tk.LEFT, padx=(0, 18))

        binary_radio = ttk.Radiobutton(
            mode_frame,
            text="Binario -> Decimal",
            value="binary_to_decimal",
            variable=self.mode,
            command=self._update_mode_help,
        )
        binary_radio.pack(side=tk.LEFT)

        self.help_label = ttk.Label(card, text="", style="Card.TLabel", foreground="#4b5563")
        self.help_label.pack(anchor="w", pady=(0, 8))

        input_row = ttk.Frame(card, style="Card.TFrame")
        input_row.pack(fill=tk.X)

        self.input_entry = ttk.Entry(input_row, textvariable=self.input_value, font=("Consolas", 12))
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.input_entry.bind("<Return>", lambda _event: self.convert())

        ttk.Button(input_row, text="Convertir", command=self.convert).pack(side=tk.LEFT, padx=(10, 0))

        self.status_label = ttk.Label(card, textvariable=self.status_message, style="Status.TLabel")
        self.status_label.pack(anchor="w", pady=(10, 14))

        ttk.Label(card, text="Resultado", style="Card.TLabel").pack(anchor="w")

        result_frame = ttk.Frame(card, style="Card.TFrame")
        result_frame.pack(fill=tk.BOTH, expand=True, pady=(8, 0))

        self.result_text = tk.Text(
            result_frame,
            height=5,
            wrap="word",
            font=("Consolas", 13),
            bg="#f9fafb",
            fg="#111827",
            relief="flat",
            padx=12,
            pady=12,
            state="disabled",
        )
        self.result_text.pack(fill=tk.BOTH, expand=True)

        self.input_entry.focus()

    def _update_mode_help(self):
        self.input_value.set("")
        self._set_result("")
        self.status_label.configure(style="Status.TLabel")

        if self.mode.get() == "decimal_to_binary":
            self.help_label.configure(text="Ejemplo: 192.168.1.10")
            self.status_message.set("Cada octeto decimal debe estar entre 0 y 255.")
        else:
            self.help_label.configure(text="Ejemplo: 11000000.10101000.00000001.00001010")
            self.status_message.set("Cada octeto binario debe tener exactamente 8 bits.")

    def convert(self):
        raw_value = self.input_value.get().strip()
        if not raw_value:
            self._show_error("Ingresa una direccion IPv4 antes de convertir.")
            return

        octets = raw_value.split(".")
        if len(octets) != 4:
            self._show_error("La direccion debe tener 4 octetos separados por puntos.")
            return

        if self.mode.get() == "decimal_to_binary":
            result = self._decimal_to_binary(octets)
        else:
            result = self._binary_to_decimal(octets)

        if result is not None:
            self._show_success("Conversion realizada correctamente.")
            self._set_result(result)

    def _decimal_to_binary(self, octets):
        converted = []

        for index, octet in enumerate(octets, start=1):
            if not octet.isdigit():
                self._show_error(f"El octeto {index} debe contener solo numeros decimales.")
                return None

            value = int(octet)
            if value < 0 or value > 255:
                self._show_error(f"El octeto {index} debe estar entre 0 y 255.")
                return None

            converted.append(format(value, "08b"))

        return ".".join(converted)

    def _binary_to_decimal(self, octets):
        converted = []

        for index, octet in enumerate(octets, start=1):
            if len(octet) != 8:
                self._show_error(f"El octeto {index} debe tener exactamente 8 bits.")
                return None

            if any(bit not in "01" for bit in octet):
                self._show_error(f"El octeto {index} solo puede contener 0 y 1.")
                return None

            converted.append(str(int(octet, 2)))

        return ".".join(converted)

    def _show_error(self, message):
        self.status_label.configure(style="Status.TLabel")
        self.status_message.set(message)
        self._set_result("")

    def _show_success(self, message):
        self.status_label.configure(style="Success.TLabel")
        self.status_message.set(message)

    def _set_result(self, value):
        self.result_text.configure(state="normal")
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert("1.0", value)
        self.result_text.configure(state="disabled")


if __name__ == "__main__":
    app = IPv4ConverterApp()
    app.mainloop()
