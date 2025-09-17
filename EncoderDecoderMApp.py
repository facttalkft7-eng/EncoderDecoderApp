from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.clipboard import Clipboard  # Clipboard import

# --- Encoder / Decoder Logic ---
digit_to_letter = {
    "1": "a", "2": "b", "3": "c", "4": "d", "5": "e",
    "6": "f", "7": "g", "8": "h", "9": "i", "0": "0"
}
letter_to_digit = {v: k for k, v in digit_to_letter.items()}

def encode_number(num_str):
    return "".join(digit_to_letter.get(ch, ch) for ch in num_str)

def decode_number(code_str):
    return "".join(letter_to_digit.get(ch, ch) for ch in code_str)

# --- Kivy GUI ---
class EncoderDecoderApp(App):
    def build(self):
        self.root = BoxLayout(orientation="vertical", padding=20, spacing=20)
        
        self.input_box = TextInput(
            hint_text="Enter Number / Code",
            multiline=False,
            font_size=24
        )
        self.root.add_widget(self.input_box)
        
        btn_layout = BoxLayout(size_hint_y=None, height=50, spacing=20)
        encode_btn = Button(text="Encode", font_size=20)
        decode_btn = Button(text="Decode", font_size=20)
        encode_btn.bind(on_press=self.do_encode)
        decode_btn.bind(on_press=self.do_decode)
        btn_layout.add_widget(encode_btn)
        btn_layout.add_widget(decode_btn)
        self.root.add_widget(btn_layout)
        
        self.result_label = Label(text="Result: ", font_size=24)
        self.root.add_widget(self.result_label)
        
        # --- Copy Button ---
        copy_btn = Button(text="Copy Result", font_size=20, size_hint_y=None, height=50)
        copy_btn.bind(on_press=self.copy_result)
        self.root.add_widget(copy_btn)
        
        return self.root
    
    def do_encode(self, instance):
        text = self.input_box.text.strip()
        if not text.isdigit():
            self.result_label.text = "Error: Enter only digits!"
            return
        self.result_label.text = "Result: " + encode_number(text)
    
    def do_decode(self, instance):
        text = self.input_box.text.strip().lower()
        self.result_label.text = "Result: " + decode_number(text)
    
    def copy_result(self, instance):
        # Clipboard mein result copy karo (Result: part remove karke)
        result_text = self.result_label.text.replace("Result: ", "")
        if result_text:
            Clipboard.copy(result_text)
            self.result_label.text = "Result copied to clipboard!"

# --- Run App ---
if __name__ == "__main__":
    EncoderDecoderApp().run()





