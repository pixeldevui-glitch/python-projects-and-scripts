"""Desktop UI on top of the same artwork and export function shown in the film."""
from lights import wallpaper,normalize,export
import tkinter as tk
from tkinter import filedialog,messagebox
from PIL import ImageTk,Image

def run():
    root=tk.Tk()
    root.title('PixelDev UI | Name in Lights')
    root.configure(bg='#0A1233')
    card=tk.Label(root,bg='#0A1233')
    card.pack(padx=15,pady=6)
    entry=tk.Entry(root,font=('Arial',15),justify='center')
    entry.insert(0,'JOHN')
    entry.pack(pady=4)
    def preview(*args):
        try:name=normalize(entry.get())
        except ValueError as e:
            messagebox.showerror('Name',str(e));return
        photo=ImageTk.PhotoImage(wallpaper(name).resize((252,448),Image.Resampling.LANCZOS))
        card.config(image=photo)
        card.photo=photo
        return name
    def save():
        name=preview()
        if not name:return
        path=filedialog.asksaveasfilename(initialfile=name.replace(' ','-')+'-2027.png',defaultextension='.png',filetypes=[('PNG image','*.png')])
        if path:
            try:export(name,path)
            except FileExistsError:messagebox.showinfo('File exists','Use a fresh filename.')
            except OSError as e:messagebox.showerror('Save error',str(e))
            else:messagebox.showinfo('Saved',path)
    entry.bind('<Return>',preview)
    buttons=tk.Frame(root,bg='#0A1233')
    buttons.pack(pady=9)
    for title,cmd in [('Preview',preview),('Save PNG',save)]:
        tk.Button(buttons,text=title,command=cmd,bg='#63EDD1',fg='#0A1233',font=('Arial',12,'bold')).pack(side='left',padx=5)
    preview()
    root.mainloop()
if __name__=='__main__':run()
