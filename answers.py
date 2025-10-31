import tkinter as tk
from tkinter import scrolledtext, messagebox
from google import genai
import pyperclip
import threading

class GeminiPopup:
    def __init__(self):
        self.api_key = "your_actual_gemini_api_key_here"
        self.client = genai.Client(api_key=self.api_key)
        self.api_working = True
        self.setup_gui()
    
    def setup_gui(self):
        """Setup the popup window"""
        self.root = tk.Tk()
        self.root.title("Gemini Api_abrar")
        self.root.geometry("900x900")
        self.root.configure(bg="#2b2b2b")
        
        # Main frame
        main_frame = tk.Frame(self.root, bg="#2b2b2b")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Title
        title_label = tk.Label(
            main_frame, 
            text="Gemini Api_abrar", 
            font=("Arial", 16, "bold"),
            fg="#8ab4f8",
            bg="#2b2b2b"
        )
        title_label.pack(pady=10)
        
        # Status label
        self.status_label = tk.Label(
            main_frame,
            text="✅ Ready! Edit text below and click Process",
            font=("Arial", 10),
            fg="#34a853",
            bg="#2b2b2b"
        )
        self.status_label.pack(pady=5)
        
        # Input frame
        input_frame = tk.LabelFrame(
            main_frame,
            text=" 📋 Edit Your Text (Read from Clipboard)",
            font=("Arial", 11, "bold"),
            fg="white",
            bg="#2b2b2b",
            padx=10,
            pady=10
        )
        input_frame.pack(fill=tk.X, pady=10)
        
        # Input text area - EDITABLE!
        self.input_text = scrolledtext.ScrolledText(
            input_frame,
            height=5,
            font=("Arial", 10),
            bg="#1e1e1e",
            fg="white",
            insertbackground="white",
            wrap=tk.WORD
        )
        self.input_text.pack(fill=tk.X)
        
        # Response frame
        response_frame = tk.LabelFrame(
            main_frame,
            text=" 🤖 Gemini Response",
            font=("Arial", 11, "bold"),
            fg="white",
            bg="#2b2b2b",
            padx=10,
            pady=10
        )
        response_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Response text area
        self.response_text = scrolledtext.ScrolledText(
            response_frame,
            font=("Arial", 10),
            bg="#1e1e1e",
            fg="white",
            insertbackground="white",
            wrap=tk.WORD
        )
        self.response_text.pack(fill=tk.BOTH, expand=True)
        
        # Button frame
        button_frame = tk.Frame(main_frame, bg="#2b2b2b")
        button_frame.pack(fill=tk.X, pady=15)
        
        # Process button
        self.process_btn = tk.Button(
            button_frame,
            text="🚀 Process Edited Text",
            command=self.process_editable_text,
            font=("Arial", 12, "bold"),
            bg="#4285f4",
            fg="white",
            padx=25,
            pady=10
        )
        self.process_btn.pack(side=tk.LEFT, padx=5)
        
        # Copy response button
        self.copy_btn = tk.Button(
            button_frame,
            text="📋 Copy Response",
            command=self.copy_response,
            font=("Arial", 11),
            bg="#34a853",
            fg="white",
            padx=20,
            pady=8
        )
        self.copy_btn.pack(side=tk.LEFT, padx=5)
        
        # API Key button
        api_key_btn = tk.Button(
            button_frame,
            text="🔑 Change API Key",
            command=self.change_api_key,
            font=("Arial", 11),
            bg="#8ab4f8",
            fg="black",
            padx=15,
            pady=8
        )
        api_key_btn.pack(side=tk.RIGHT, padx=5)
        
        # Load from clipboard button
        load_clipboard_btn = tk.Button(
            button_frame,
            text="📥 Load from Clipboard",
            command=self.load_clipboard_content,
            font=("Arial", 11),
            bg="#fbbc05",
            fg="black",
            padx=15,
            pady=8
        )
        load_clipboard_btn.pack(side=tk.RIGHT, padx=5)
        
        # Save to clipboard button
        save_input_btn = tk.Button(
            button_frame,
            text="💾 Save Input to Clipboard",
            command=self.save_input_to_clipboard,
            font=("Arial", 11),
            bg="#ea4335",
            fg="white",
            padx=15,
            pady=8
        )
        save_input_btn.pack(side=tk.RIGHT, padx=5)
        
        # Clear input button
        clear_input_btn = tk.Button(
            button_frame,
            text="🗑️ Clear Input",
            command=self.clear_input,
            font=("Arial", 11),
            bg="#666666",
            fg="white",
            padx=15,
            pady=8
        )
        clear_input_btn.pack(side=tk.RIGHT, padx=5)
        
        # Load initial clipboard content
        self.load_clipboard_content()
    
    def change_api_key(self):
        """Open dialog to change API key"""
        # Create popup window for API key input
        key_window = tk.Toplevel(self.root)
        key_window.title("Change Gemini API Key")
        key_window.geometry("500x300")
        key_window.configure(bg="#2b2b2b")
        key_window.resizable(False, False)
        
        # Center the window
        key_window.transient(self.root)
        key_window.grab_set()
        
        # Instructions
        instructions = tk.Label(
            key_window,
            text="Enter your new Gemini API Key:",
            font=("Arial", 12, "bold"),
            fg="white",
            bg="#2b2b2b",
            pady=10
        )
        instructions.pack()
        
        # API key input field
        key_entry = scrolledtext.ScrolledText(
            key_window,
            height=3,
            font=("Arial", 10),
            bg="#1e1e1e",
            fg="white",
            insertbackground="white",
            wrap=tk.WORD
        )
        key_entry.pack(fill=tk.X, padx=20, pady=10)
        key_entry.insert(1.0, self.api_key)  # Show current key
        
        # Button frame
        button_frame = tk.Frame(key_window, bg="#2b2b2b")
        button_frame.pack(pady=10)
        
        def save_new_key():
            """Save the new API key"""
            new_key = key_entry.get(1.0, tk.END).strip()
            if new_key:
                self.api_key = new_key
                try:
                    # Reinitialize client with new key
                    self.client = genai.Client(api_key=self.api_key)
                    self.api_working = True
                    self.status_label.config(text="✅ API Key Updated Successfully!", fg="green")
                    key_window.destroy()
                except Exception as e:
                    messagebox.showerror("Error", f"Invalid API Key: {str(e)}")
            else:
                messagebox.showwarning("Warning", "Please enter an API key")
        
        # Save button
        save_btn = tk.Button(
            button_frame,
            text="💾 Save API Key",
            command=save_new_key,
            font=("Arial", 11, "bold"),
            bg="#34a853",
            fg="white",
            padx=20,
            pady=8
        )
        save_btn.pack(side=tk.LEFT, padx=5)
        
        # Cancel button
        cancel_btn = tk.Button(
            button_frame,
            text="❌ Cancel",
            command=key_window.destroy,
            font=("Arial", 11),
            bg="#ea4335",
            fg="white",
            padx=20,
            pady=8
        )
        cancel_btn.pack(side=tk.LEFT, padx=5)
        
        # Help button
        help_btn = tk.Button(
            button_frame,
            text="❓ Get API Key",
            command=self.show_api_help,
            font=("Arial", 11),
            bg="#fbbc05",
            fg="black",
            padx=15,
            pady=8
        )
        help_btn.pack(side=tk.LEFT, padx=5)
    
    def show_api_help(self):
        """Show instructions for getting API key"""
        messagebox.showinfo(
            "Get Gemini API Key",
            "1. Go to: https://aistudio.google.com/\n"
            "2. Sign in with Google account\n"
            "3. Click 'Create API Key'\n"
            "4. Copy the key (starts with AIza...)\n"
            "5. Paste it in the field above"
        )
    
    def load_clipboard_content(self):
        """Load current clipboard content into editable area"""
        try:
            clipboard_content = pyperclip.paste().strip()
            self.input_text.delete(1.0, tk.END)
            
            if clipboard_content:
                self.input_text.insert(1.0, clipboard_content)
                self.status_label.config(text="✅ Clipboard content loaded! You can edit it.", fg="#34a853")
            else:
                self.input_text.insert(1.0, "Clipboard is empty. Type your text here or copy some text and click 'Load from Clipboard'.")
                self.status_label.config(text="⚠️ Clipboard empty - type your text above", fg="#fbbc05")
                
        except Exception as e:
            print(f"Clipboard error: {e}")
            self.status_label.config(text="❌ Error reading clipboard", fg="red")
    
    def save_input_to_clipboard(self):
        """Save the edited input text back to clipboard"""
        try:
            edited_text = self.input_text.get(1.0, tk.END).strip()
            if edited_text and edited_text != "Clipboard is empty. Type your text here or copy some text and click 'Load from Clipboard'.":
                pyperclip.copy(edited_text)
                self.status_label.config(text="✅ Edited text saved to clipboard!", fg="#34a853")
            else:
                messagebox.showwarning("Warning", "No text to save!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save to clipboard: {str(e)}")
    
    def clear_input(self):
        """Clear the input text area"""
        self.input_text.delete(1.0, tk.END)
        self.status_label.config(text="✅ Input cleared - type or load new text", fg="#34a853")
    
    def process_editable_text(self):
        """Process the EDITABLE text content with Gemini API"""
        try:
            # Get text from EDITABLE input area
            user_input = self.input_text.get(1.0, tk.END).strip()
            
            # Validate input
            if not user_input or user_input == "Clipboard is empty. Type your text here or copy some text and click 'Load from Clipboard'.":
                messagebox.showwarning("Warning", "Please enter some text in the input area first!")
                return
            
            self.status_label.config(text="🔄 Processing with Gemini...", fg="#fbbc05")
            self.process_btn.config(state=tk.DISABLED, text="⏳ Processing...")
            self.response_text.delete(1.0, tk.END)
            self.response_text.insert(1.0, "Processing...")
            
            # Run in background thread
            thread = threading.Thread(target=self.call_gemini_api, args=(user_input,))
            thread.daemon = True
            thread.start()
            
        except Exception as e:
            self.status_label.config(text=f"❌ Error: {str(e)}", fg="red")
            self.process_btn.config(state=tk.NORMAL, text="🚀 Process Edited Text")
    
    def call_gemini_api(self, user_input):
        """Call Gemini API"""
        try:
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=user_input
            )
            
            if response and response.text:
                self.root.after(0, self.display_response, response.text)
            else:
                self.root.after(0, self.display_error, "Empty response from Gemini")
                
        except Exception as e:
            error_msg = f"API Error: {str(e)}"
            print(f"Gemini API error: {e}")
            self.root.after(0, self.display_error, error_msg)
    
    def display_response(self, response):
        """Display successful response"""
        self.response_text.delete(1.0, tk.END)
        self.response_text.insert(1.0, response)
        self.status_label.config(text="✅ Response received successfully!", fg="#34a853")
        self.process_btn.config(state=tk.NORMAL, text="🚀 Process Edited Text")
    
    def display_error(self, error_msg):
        """Display error message"""
        self.response_text.delete(1.0, tk.END)
        self.response_text.insert(1.0, f"❌ ERROR:\n{error_msg}")
        self.status_label.config(text="❌ Error occurred", fg="red")
        self.process_btn.config(state=tk.NORMAL, text="🚀 Process Edited Text")
    
    def copy_response(self):
        """Copy response to clipboard"""
        try:
            response_content = self.response_text.get(1.0, tk.END).strip()
            if response_content and not response_content.startswith("❌ ERROR:"):
                pyperclip.copy(response_content)
                self.status_label.config(text="✅ Response copied to clipboard!", fg="#34a853")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to copy: {str(e)}")
    
    def run(self):
        """Start the application"""
        self.root.mainloop()

def main():
    app = GeminiPopup()
    app.run()

if __name__ == "__main__":
    main()