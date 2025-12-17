from tkinter import *
from tkinter import filedialog
import threading
import time
from tkinter import messagebox



class gui:
    def __init__(self):
        self.hauptfenster = Tk()
        self.hauptfenster.title("Assembler")
        self.hauptfenster.geometry("880x690")
        #self.hauptfenster.state("zoomed")
        self.back = back(self)

        self.last_line = 1
        self.refresh = IntVar()
        self.dark_light = IntVar()
        self.aktuelle_datei = ""


        self.fehler_LBL = Label(self.hauptfenster, text="Beginne mit einem Befehl", font=("Helvetica", 15))
        self.fehler_LBL.place(x="510", y="40")

        self.green_LBL = Label(self.hauptfenster,bg = "green",width=13)
        self.green_LBL.place(x="299",y="31")

        self.cmd_LBL = Label(self.hauptfenster,font=("Helvetica", 15),text="Befehl  :")
        self.cmd_LBL.place(x="510",y="315")

        self.akku_LBL = Label(self.hauptfenster,font=("Helvetica", 15),text="Akku    :")
        self.akku_LBL.place(x="510",y="350")


        self.index_TXT = Text(self.hauptfenster, font=("Helvetica", 15), bd=0, cursor="xTerm",width = 20, height=27, insertofftime=450, insertontime=450, exportselection=1, wrap= NONE)
        self.index_TXT.place(x="30", y="30")
        self.index_TXT.insert("1.0", "0")
        self.index_TXT.config(state="disabled")

        self.editor_TXT = Text(self.hauptfenster,undo=True, font=("Helvetica", 15), bd=0, cursor="xTerm",width = 20, height=27, insertofftime=450, insertontime=450, exportselection=1, wrap=NONE)
        self.editor_TXT.place(x="60", y="30")



        self.submit_BTN = Button(self.hauptfenster, text="Start",font=("Helvetica", 15), command=self.start_thread)
        self.submit_BTN.place(x="510",y="95")

        self.step_by_step_BTN = Button(self.hauptfenster, text="Schritt",font=("Helvetica", 15),command=self.step_by_step, state="disabled")
        self.step_by_step_BTN.place(x="575",y="95")

        self.stop_BTN = Button(self.hauptfenster,text="Stopp",command=self.stop,font=("Helvetica", 15),state="disabled")
        self.stop_BTN.place(x="653",y="95")

        self.ende_BTN = Button(self.hauptfenster,font=("Helvetica", 15),text="Schließen",command=self.ende)
        self.ende_BTN.place(x="510",y="610")



        self.update_references_CBTN = Checkbutton(self.hauptfenster,text="Mitgehende Referenzen",font=("Helvetica", 15), variable=self.refresh)
        self.update_references_CBTN.place(x="510",y="490")



        self.normal_RBTN = Radiobutton(self.hauptfenster, text="Normal",font=("Helvetica", 15), variable=self.back.mode, value = 0)
        self.normal_RBTN.place(x="510",y="150")

        self.step_RBTN = Radiobutton(self.hauptfenster,text="Schritt für Schritt",font=("Helvetica", 15), variable=self.back.mode, value = 1)
        self.step_RBTN.place(x="510",y="180")

        self.slow_RBTN = Radiobutton(self.hauptfenster, text="Langsam", font=("Helvetica", 15),variable=self.back.mode, value = 2)
        self.slow_RBTN.place(x="510", y="210")

        self.dark_RBTN = Radiobutton(self.hauptfenster, text="Dunkelmodus",font=("Helvetica", 15),variable=self.dark_light, value = 1,command=self.dark)
        self.dark_RBTN.place(x="510", y="530")

        self.light_RBTN = Radiobutton(self.hauptfenster, text="Hellmodus", font=("Helvetica", 15),variable=self.dark_light, value=0,command=self.light)
        self.light_RBTN.place(x="510", y="560")



        self.menu_BAR = Menu(self.hauptfenster,fg = "lightblue")
        self.datei_menu_MEN = Menu(self.hauptfenster,tearoff=0)
        self.datei_menu_MEN.add_command(label="Rückgängig", command=lambda: self.editor_TXT.edit_undo(), accelerator="Ctrl+Z")
        self.datei_menu_MEN.add_command(label="Wiederholen", command=lambda: self.editor_TXT.edit_redo(), accelerator="Ctrl+Y")
        self.datei_menu_MEN.add_command(label="Speichern als",command=self.save_file_as)
        self.datei_menu_MEN.add_command(label="Speichern", command=lambda:self.save_file(Event), accelerator="Ctrl+S")
        self.datei_menu_MEN.add_command(label="Laden",command=self.open_file)
        self.datei_menu_MEN.add_command(label="Löschen",command=self.delete_content)
        self.datei_menu_MEN.add_separator()
        self.datei_menu_MEN.add_command(label="Schließen",command=self.ende)
        self.menu_BAR.add_cascade(label="Datei", menu=self.datei_menu_MEN)

        self.hilfe_menu_MEN = Menu(self.hauptfenster, tearoff=0)
        self.hilfe_menu_MEN.add_command(label = "Befehle",command=lambda:self.hilfe(0))
        self.hilfe_menu_MEN.add_command(label="Kommentieren", command=lambda: self.hilfe(1))
        self.menu_BAR.add_cascade(label="Hilfe", menu=self.hilfe_menu_MEN)

        self.menu_BAR.color = "SystemButtonFace"

        self.hauptfenster.config(menu=self.menu_BAR)



        self.time_ENT = Entry(self.hauptfenster, width=4, font=("Helvetica", 15))
        self.time_ENT.place(x="640",y="216")
        
        self.entry_list1 = []
        self.entry_list2 = []
        for i in range(31):
            a = Entry(self.hauptfenster,text=i,state="normal",width=3)
            a.insert(0,str(i))
            a.config(state="disabled")
            a.place(x="300",y=f"{32+20*i}")
            b = Entry(self.hauptfenster,state="normal",width=7)
            b.config(state="disabled")
            b.place(x="322",y=f"{32+20*i}")
            self.entry_list1.append(b)
            c = Entry(self.hauptfenster,state="normal",width=4)
            c.config(state="disabled")
            c.place(x="367",y=f"{32+20*i}")
            self.entry_list2.append(c)
        for i in range(31):
            a = Entry(self.hauptfenster, text=i+31, state="normal", width=3)
            a.insert(0, str(i+31))
            a.config(state="disabled")
            a.place(x="400", y=f"{32 + 20 * i}")
            b = Entry(self.hauptfenster, state="normal", width=7)
            b.config(state="disabled")
            b.place(x="422", y=f"{32 + 20 * i}")
            self.entry_list1.append(b)
            c = Entry(self.hauptfenster, state="normal", width=4)
            c.config(state="disabled")
            c.place(x="467", y=f"{32 + 20 * i}")
            self.entry_list2.append(c)
            

        self.editor_TXT.bind(sequence="<Return>", func=self.Return)
        self.editor_TXT.bind(sequence="<BackSpace>", func=self.BackSpace)
        self.editor_TXT.bind(sequence="<MouseWheel>", func=self.scroll)
        self.index_TXT.bind(sequence="<MouseWheel>", func=self.scroll)
        self.editor_TXT.bind(sequence="<B2-Motion>", func=self.scroll_break)
        self.index_TXT.bind(sequence="<B2-Motion>", func=self.scroll_break)
        self.editor_TXT.bind(sequence="<KeyPress>", func=self.key_pressed)
        self.editor_TXT.bind(sequence="<Control-s>", func=self.save_file)

        self.hauptfenster.mainloop()

    def ende(self):
        self.hauptfenster.destroy()

    def key_pressed(self,event):
        a = self.editor_TXT.index("insert").split(".")
        if event.keysym == "Down":
            return "break"
        elif event.keysym == "Up":
            return "break"
        elif event.keysym == "Right" and int(a[1]) < len(self.editor_TXT.get(f"{a[0]}.0",f"{a[0]}.end")):
            return
        elif event.keysym == "Left" and int(a[1]) > 0:
            return


    def stop(self):
        self.back.retuurn = True

    def scroll_break(self, event):
        return "break"

    def step_by_step(self):
        self.back.s = True

    def hilfe(self,type):
        if type:
            with open("hilfe0.txt","r") as file:
                content = file.read()
                messagebox.showinfo("Hilfe Befehl",content)
        else:
            with open("hilfe1.txt", "r") as file:
                content = file.read()
                messagebox.showinfo("Hilfe Kommentieren", content)

    def save_file_as(self):
        datei_pfad = filedialog.asksaveasfilename(title="Datei speichern",defaultextension=".txt",filetypes=[("Textdateien", "*.txt"), ("Alle Dateien", "*.*")])
        if datei_pfad:
            self.aktuelle_datei = datei_pfad
            with open(datei_pfad, "w") as file:
                a = self.editor_TXT.get("1.0","end-1c").split("\n")
                for i in range(len(a)):
                    a[i] = str(i) + " " + a[i]
                file.write("\n".join(a))
            self.hauptfenster.title("Assembler - "+ self.aktuelle_datei.split("/")[-1])

    def save_file(self,event):
        if self.aktuelle_datei != "":
            with open(self.aktuelle_datei,"w") as file:
                a = self.editor_TXT.get("1.0","end-1c").split("\n")
                for i in range(len(a)):
                    a[i] = str(i) + " " + a[i]
                file.write("\n".join(a))
        else:
            self.save_file_as()

    def open_file(self):
        datei_pfad = filedialog.askopenfilename(
            title="Datei auswählen",
            filetypes=(("Textdateien", "*.txt"),)
        )
        if datei_pfad:
            self.aktuelle_datei = datei_pfad
            name = datei_pfad.split("/")[-1]
            self.delete_content()
            with open(datei_pfad) as file:
                content = file.read()
                try:
                    if content:
                        if not content[0].isdigit():
                            self.editor_TXT.insert("1.0",content)
                        else:
                            c = content.split("\n")
                            nl = []
                            for a in c:
                                num = ""
                                if a != "":
                                    if a[0].isdigit():
                                        i = 0
                                        while a[i].isdigit():
                                            num = num + a[i]
                                            i += 1
                                        if not int(num) == len(nl):
                                            for i in range(len(nl),int(num)):
                                                nl.append("")
                                        line = a.split(" ")
                                        while "" in line:
                                            line.remove("")
                                        for i in range(len(line)):
                                            line[i] = line[i].upper()
                                        nl.append(" ".join(line[1:]))
                                    else:
                                        nl.append("")

                                else:
                                    pass
                            self.editor_TXT.insert("1.0","\n".join(nl))
                    else:
                        self.delete_content()
                    self.Return(Event)
                    self.hauptfenster.title(f"Assembler - " + name)
                    self.index_TXT.config(state="normal")
                    self.index_TXT.delete((str(len(self.index_TXT.get("1.0", "end-1c").split("\n"))-1))+"."+"end","end-1c")
                    self.index_TXT.config(state="disabled")
                except:
                    self.fehler_LBL.config(text= f"Falsches Format in Zeile {len(nl)}")


    def delete_content(self):
        self.editor_TXT.delete("1.0", "end-1c")
        self.index_TXT.config(state="normal")
        self.index_TXT.delete("2.0", "end-1c")
        self.index_TXT.config(state="disabled")

    def dark(self):
        self.hauptfenster.configure(bg="#1e1e1e")

        button_bg = "#2E2E2E"
        button_fg = "#ffffff"
        self.submit_BTN.config(bg=button_bg, fg=button_fg)
        self.step_by_step_BTN.config(bg=button_bg, fg=button_fg)
        self.stop_BTN.config(bg=button_bg,fg=button_fg)
        self.ende_BTN.config(bg=button_bg, fg=button_fg)

        radio_bg = "#1e1e1e"
        radio_fg = "#ffffff"
        self.slow_RBTN.config(bg=radio_bg, fg=radio_fg, selectcolor=radio_bg)
        self.normal_RBTN.config(bg=radio_bg, fg=radio_fg, selectcolor=radio_bg)
        self.step_RBTN.config(bg=radio_bg, fg=radio_fg, selectcolor=radio_bg)
        self.dark_RBTN.config(bg=radio_bg, fg=radio_fg, selectcolor=radio_bg)
        self.light_RBTN.config(bg=radio_bg, fg=radio_fg, selectcolor=radio_bg)

        text_bg = "#2e2e2e"
        text_fg = "#ffffff"
        self.editor_TXT.config(bg=text_bg, fg=text_fg, insertbackground=text_fg)
        self.index_TXT.config(bg=text_bg, fg=text_fg, insertbackground=text_fg)

        label_bg = "#1e1e1e"
        label_fg = "#ffffff"
        self.akku_LBL.config(bg=label_bg, fg=label_fg)
        self.cmd_LBL.config(bg=label_bg, fg=label_fg)
        self.fehler_LBL.config(bg=label_bg, fg=label_fg)

        entry_bg = "#9E9E9E"
        entry_fg = "#ffffff"
        self.time_ENT.config(bg=entry_bg, fg=entry_fg, insertbackground=entry_fg)

        checkbox_bg = "#1e1e1e"
        checkbox_fg = "#ffffff"
        self.update_references_CBTN.config(bg=checkbox_bg, fg=checkbox_fg, selectcolor="#3a3a3a")




    def light(self):
        self.hauptfenster.configure(bg="SystemButtonFace")

        self.submit_BTN.config(bg="SystemButtonFace", fg="SystemWindowText")
        self.step_by_step_BTN.config(bg="SystemButtonFace", fg="SystemWindowText")
        self.stop_BTN.config(bg="SystemButtonFace", fg="SystemWindowText")
        self.ende_BTN.config(bg="SystemButtonFace", fg="SystemWindowText")

        self.slow_RBTN.config(bg="SystemButtonFace", fg="SystemWindowText", selectcolor="#F0F0F0")
        self.normal_RBTN.config(bg="SystemButtonFace", fg="SystemWindowText", selectcolor="#F0F0F0")
        self.step_RBTN.config(bg="SystemButtonFace", fg="SystemWindowText", selectcolor="#F0F0F0")
        self.dark_RBTN.config(bg="SystemButtonFace", fg="SystemWindowText", selectcolor="#F0F0F0")
        self.light_RBTN.config(bg="SystemButtonFace", fg="SystemWindowText", selectcolor="#F0F0F0")

        self.editor_TXT.config(bg="SystemWindow", fg="SystemWindowText", insertbackground="SystemWindowText")
        self.index_TXT.config(bg="SystemWindow", fg="SystemWindowText", insertbackground="SystemWindowText")

        self.akku_LBL.config(bg="SystemButtonFace", fg="SystemWindowText")
        self.cmd_LBL.config(bg="SystemButtonFace", fg="SystemWindowText")
        self.fehler_LBL.config(bg="SystemButtonFace", fg="SystemWindowText")

        self.time_ENT.config(bg="SystemWindow", fg="SystemWindowText", insertbackground="SystemWindowText")

        self.update_references_CBTN.config(bg="SystemButtonFace", fg="SystemWindowText", selectcolor="#F0F0F0")

    def show(self,k,v,t,p,akku):
        for i in range(len(k)):
            if i < 62:
                a = self.entry_list1[i]
                a.config(state="normal")
                a.delete(0,END)
                a.insert(0,k[i])
                a.config(state="disabled")
                b = self.entry_list2[i]
                b.config(state="normal")
                b.delete(0,END)
                b.insert(0,v[i])
                if t[i] == "D":
                    b.insert(0,"# ")
                elif t[i] == "I":
                    b.insert(0,"(")
                    b.insert(END,")")
                b.config(state="disable")
        for i in range(len(k),62):
            if i < 62:
                a = self.entry_list1[i]
                b = self.entry_list2[i]
                a.config(state="normal")
                b.config(state="normal")
                a.delete(0, END)
                b.delete(0, END)
                a.config(state="disabled")
                b.config(state="disabled")
        if p < 31:
            self.green_LBL.place(x="299",y=str(31+20*p))
        elif p < 62:
            self.green_LBL.place(x="399", y=str(31+20*(p-31)))
        self.akku_LBL.config(text=f"Akku    :    {akku}")
        if t[p] == "D":
            self.cmd_LBL.config(text=f"Befehl  : {p} {k[p]} #{v[p]}")
        elif t[p] == "I":
            self.cmd_LBL.config(text=f"Befehl  : {p} {k[p]} ({v[p]})")
        else:
            self.cmd_LBL.config(text=f"Befehl  : {p} {k[p]} {v[p]}")

    def Return(self, event):
        self.index_TXT.config(state="normal")
        self.index_TXT.delete("1.0", "end-1c")
        a = len(self.editor_TXT.get("1.0", "end-1c").split("\n"))
        self.index_TXT.insert("1.0", "0")
        for i in range(1, a + 1):
            self.index_TXT.insert(f"{i + 1}.0", f"\n{i}")
        b = int(self.editor_TXT.index("insert").split(".")[0])
        self.index_TXT.yview(MOVETO, (b / a) + 13/a)
        self.editor_TXT.yview(MOVETO, (b / a) + 13 / a)
        self.index_TXT.mark_set("insert",f"{b+1}.0")
        self.index_TXT.see("insert")
        self.refresh_references(1,self.editor_TXT.index("insert").split(".")[0])
        self.index_TXT.config(state="disabled")


    def BackSpace(self,event):
        if "0" == self.editor_TXT.index("insert").split(".")[1]:
            self.index_TXT.config(state="normal")
            self.index_TXT.delete("1.0", "end-1c")
            a = len(self.editor_TXT.get("1.0", "end-1c").split("\n"))
            self.index_TXT.insert("1.0", "0")
            for i in range(1, a-1):
                self.index_TXT.insert(f"{i + 1}.0", f"\n{i}")
            b = int(self.editor_TXT.index("insert").split(".")[0])
            c = len(self.index_TXT.get("1.0", "end-1c").split("\n"))
            self.index_TXT.yview(MOVETO, (b / a) + 13 / a)
            self.editor_TXT.yview(MOVETO, (b / a) + 13 / a)
            self.index_TXT.mark_set("insert", f"{b-1}.0")
            self.index_TXT.see("insert")
            self.refresh_references(0, self.editor_TXT.index("insert").split(".")[0])
            self.index_TXT.config(state="disabled")


    def scroll(self, event):
        self.editor_TXT.yview_scroll(-1 * (event.delta // 120), "units")
        self.index_TXT.yview_scroll(-1 * (event.delta // 120), "units")
        return "break"

    def refresh_references(self,a,l):
        n = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9","10"]
        if self.refresh.get():
            c = self.editor_TXT.get("1.0", "end-1c").split("\n")
            for i in range(len(c)):
                cl = c[i].split(" ")
                if len(cl) > 1:
                    if cl[0].upper() in self.back.cmd and cl[0].upper() != "STP":
                        if all(str(cl[1][i]) in n for i in range(len(cl[1]))):
                            if a:
                                if int(cl[1]) > int(l)-1:
                                    cl[1] = str(int(cl[1]) + 1)
                            else:
                                if int(cl[1]) > int(l)-1:
                                    cl[1] = str(int(cl[1]) - 1)
                            self.editor_TXT.delete(f"{i+1}.0",f"{i+1}.end")
                            self.editor_TXT.insert(f"{i+1}.0", " ".join(cl).upper())
                        elif "(" in cl[1]:
                            cl[1] = cl[1][1:-1]
                            con = self.editor_TXT.get(str(int(cl[1])+1)+".0",str(int(cl[1])+1)+".end").split(" ")
                            if con[0].isdigit():
                                if int(con[0]) > int(l)-1:
                                    if a:
                                        con[0] = str(int(con[0])+1)
                                    else:
                                        con[0] = str(int(con[0])-1)
                                    self.editor_TXT.delete(str(int(cl[1])+1)+".0",str(int(cl[1])+1)+".end")
                                    self.editor_TXT.insert(str(int(cl[1])+1)+".0", " ".join(con).upper())
                            else:
                                pass
                            if a:
                                if int(cl[1]) > int(l)-1:
                                    cl[1] = str(int(cl[1]) + 1)
                            else:
                                if int(cl[1]) > int(l)-1:
                                    cl[1] = str(int(cl[1]) - 1)
                            cl[1] = "("+cl[1]+")"
                            self.editor_TXT.delete(f"{i+1}.0",f"{i+1}.end")
                            self.editor_TXT.insert(f"{i+1}.0", " ".join(cl).upper())
                        

    def start_thread(self):
        self.stop_BTN.config(state="normal")
        self.step_by_step_BTN.config(state="normal")
        self.fehler_LBL.config(text= "Programm läuft")
        a = threading.Thread(daemon=False,target=self.start)
        a.start()

        
    def start(self):
        a = self.process()
        self.back.lines_K = []
        self.back.lines_V = []
        self.back.lines_T = []
        self.back.akku = 0
        self.back.s = False
        if type(a) == str:
            self.fehler_LBL.config(text=a)
            self.stop_BTN.config(state="disabled")
            self.step_by_step_BTN.config(state="disabled")
            return a
        k = a[0]
        v = a[1]
        t = a[2]
        output = self.back.main(k, v, t)
        self.stop_BTN.config(state="disabled")
        self.step_by_step_BTN.config(state="disabled")
        self.show(self.back.lines_K, self.back.lines_V, self.back.lines_T, self.back.pointer, self.back.akku)
        if type(output) == str:
            self.fehler_LBL.config(text=output)
            return
        self.fehler_LBL.config(text="Programm beenden")
        return

    def process(self):
        output = ""
        n = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
        k = []
        v = []
        t = []
        file = self.editor_TXT.get("1.0", "end-1c").split("\n")
        if file[0].split(" ")[0].upper() not in self.back.cmd:
            if all(self.back.cmd[i] not in file[0] for i in range(len(self.back.cmd))):
                return "Beginne mit einem Befehl"
            return "Falsche Syntax in Zeile 0"
        for line in file:
            a = line.split(" ")
            if "" in a and len(a) == 0:
                a.remove("")
            if a[0].upper() in self.back.cmd:
                k.append(a[0].upper())
                if a[0].upper() == "STP":
                    v.append(0)
                    t.append("N")
                else:
                    if len(a)>1:
                        if "#" in a[1]:
                            v.append(int(a[1][-1:]))
                            t.append("D")
                        elif "(" in a[1] and ")" in a[1]:
                            v.append(int(a[1][1:-1]))
                            t.append("I")
                        elif all(str(a[1][i]) in n for i in range(len(a[1]))):
                            v.append(int(a[1]))
                            t.append("N")
                        else:
                            return f"Kein nutzbarer Wert in Zeile {len(k)-1}"
                    else:
                        return f"Fehlender Wert in Zeile {len(k)-1}"
            elif all(a[0][i] in n for i in range(len(a[0]))) and a[0] != "":
                k.append("V")
                v.append(int(a[0]))
                t.append("N")
            elif not all(self.back.cmd[i] not in a[0].upper() for i in range(len(self.back.cmd))):
                return f"Falsche Syntax in Zeile {len(k)}"
            else:
                k.append("V")
                v.append(0)
                t.append("N")
        if "STP" in self.editor_TXT.get("1.0", "end-1c").upper():
            self.show(k,v,t,0,"Akku: ")
            return k, v, t
        else:
            return "STP fehlt"


class back:
    def __init__(self,a):
        self.front = a
        self.akku = 0
        self.mode = IntVar()
        self.retuurn = False
        self.pointer = 0
        self.s = False
        self.lines_K = []
        self.lines_V = []
        self.lines_T = []
        self.cmd = ["LDA", "STA", "ADD", "SUB", "MUL", "DIV", "JMP", "JNZ", "JZE", "JLE", "STP"]
        self.fehler = {}

    def main(self, k, v, t):
        self.front.stop_BTN.config(state="normal")
        self.front.step_by_step_BTN.config(state="normal")
        counter = 0
        self.pointer = 0
        self.lines_K = k
        self.lines_V = v
        self.lines_T = t
        done = False
        while not done:
            counter += 1
            if counter>100000:
                return "Programm hat zu lange Laufzeit"
            if self.retuurn:
                self.retuurn = False
                return "Programm gestoppt"
            if self.lines_K[self.pointer] in self.cmd:
                if self.lines_K[self.pointer] == "STP":
                    return self.lines_V
                else:
                    if self.lines_T[self.pointer] == "N":
                        a = getattr(self, self.lines_K[self.pointer])(self.lines_V[self.pointer])
                        if not type(a) == bool:
                            return a
                    elif self.lines_T[self.pointer] == "I":
                        b = self.indirect(self.lines_V[self.pointer])
                        if type(b) == str:
                            return b
                        elif type(a) == str:
                            return a
                        a = getattr(self, self.lines_K[self.pointer])(self.indirect(self.lines_V[self.pointer]))
                    else:
                        if self.lines_K[self.pointer] == "LDA":
                            self.akku = self.lines_V[self.pointer]
                            self.pointer += 1
                        else:
                            return f"Falsches # in Zeile {self.pointer}. Nur mit LDA benutzen"
            else:
                return f"Zeile {self.pointer} ist kein Befehl"
            if self.mode.get() == 1:
                while True:
                    if self.s:
                        self.s = False
                        self.front.show(self.lines_K, self.lines_V, t, self.pointer, self.akku)
                        break
                    time.sleep(0.1)
            elif self.mode.get() == 2:
                try:
                    time.sleep(float(self.front.time_ENT.get()))
                except:
                    time.sleep(1)
                self.front.show(self.lines_K, self.lines_V, t, self.pointer, self.akku)
        print("Ich sollte niemals hier sein")

    def indirect(self, l):
        if len(self.lines_K) >= l:
            if self.lines_K[l] == "V":
                return self.lines_V[l]
            else:
                return f"Zeile {l} ist kein Wert"
        else:
            return "Index größer als Speicherbereich"

    def LDA(self, l):
        if len(self.lines_K) >= l:
            if self.lines_K[l] == "V":
                self.akku = self.lines_V[l]
                self.pointer += 1
                return True
            else:
                return f"Zeile {l} ist kein Wert"
        else:
            return "Index größer als Speicherbereich"

    def STA(self, l):
        if len(self.lines_K) >= l:
            if self.lines_K[l] == "V":
                self.lines_V[l] = self.akku
                self.pointer += 1
                return True
            else:
                return f"Zeile {l} ist kein Wert"
        else:
            return "Index größer als Speicherbereich"

    def ADD(self, l):
        if len(self.lines_K) >= l:
            if self.lines_K[l] == "V":
                self.akku += self.lines_V[l]
                self.pointer += 1
                return True
            else:
                return f"Zeile {l} ist kein Wert"
        else:
            return "Index größer als Speicherbereich"

    def SUB(self, l):
        if len(self.lines_K) >= l:
            if self.lines_K[l] == "V":
                self.akku -= self.lines_V[l]
                self.pointer += 1
                return True
            else:
                return f"Zeile {l} ist kein Wert"
        else:
            return "Index größer als Speicherbereich"

    def MUL(self, l):
        if len(self.lines_K) >= l:
            if self.lines_K[l] == "V":
                self.akku *= self.lines_V[l]
                self.pointer += 1
                return True
            else:
                return f"Zeile {l} ist kein Wert"
        else:
            return "Index größer als Speicherbereich"

    def DIV(self, l):
        if len(self.lines_K) >= l:
            if self.lines_K[l] == "V":
                self.akku /= self.lines_V[l]
                self.pointer += 1
                return True
            else:
                return f"Zeile {l} ist kein Wert"
        else:
            return "Index größer als Speicherbereich"

    def JMP(self, l):
        if len(self.lines_K) >= l:
            if not self.lines_K[l] == "V":
                self.pointer = l
                return True
            else:
                return f"Zeile {l} ist kein Befehl"
        else:
            return "Jumpindex größer als Speicherbereich"

    def JNZ(self, l):
        if not self.akku == 0:
            if len(self.lines_K) >= l:
                if not self.lines_K == "V":
                    self.pointer = l
                    return True
                else:
                    return f"Zeile {l} ist kein Befehl"
            else:
                return "Jumpindex größer als Speicherbereich"
        else:
            self.pointer += 1
            return True

    def JZE(self, l):
        if self.akku == 0:
            if len(self.lines_K) >= l:
                if not self.lines_K == "V":
                    self.pointer = l
                    return True
                else:
                    return f"Zeile {l} ist kein Befehl"
            else:
                return "Jumpindex größer als Speicherbereich"
        else:
            self.pointer += 1
            return True

    def JLE(self, l):
        if self.akku <= 0:
            if len(self.lines_K) >= l:
                if not self.lines_K == "V":
                    self.pointer = l
                    return True
                else:
                    return f"Zeile {l} ist kein Befehl"
            else:
                return "Jumpindex größer als Speicherbereich"
        else:
            self.pointer += 1
            return True


G = gui()

