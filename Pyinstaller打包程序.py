import tkinter as tk
import tkinter.filedialog
import os

txt = 'pyinstaller'
paa = 'C:/Users/Administrator/Desktop'

#界面
window = tk.Tk()
window.title('Python程序打包')
window.geometry("550x350")

path = tk.StringVar()
path_to = tk.StringVar()
path_i = tk.StringVar()
path_to.set(paa)

def lx():
     global path,pa
     pa = tk.filedialog.askopenfilename(filetypes=(("python文件", "*.py"),))
     path.set(pa)
def lxx():
     global path_to,paa
     paa = tk.filedialog.askdirectory()
     path_to.set(paa)
def li():
     global path_i,pi
     pi = tk.filedialog.askopenfilename(filetypes=(("图标文件", "*.ico"),))
     path_i.set(pi)
     
def click():
     global txt,t1
     txt = 'pyinstaller'
     t1.delete('0.0','end')
     if chk_f.get():
          txt = txt + ' -F'
     else:
          txt.replace(' -F','')
     if chk_w.get():
          txt = txt + ' -w'
     else:
          txt.replace(' -w','')
     if chk_p.get():
          txt = txt + ' --clean'
     else:
          txt.replace(' --clean','')
     if chk_i.get():
          txt = txt + ' -i'
     else:
          txt.replace(' -i','')
     txt = txt + ' ' + t4.get() + ' ' + t2.get()
     t1.insert('0.0', txt)
               
def command():
     global t1
     click()
     os.system(txt + ' --workpath ' + t3.get())
     
def i():
     global t4,b4
     if chk_i.get():
          t4.config(state=tk.NORMAL)
          b4.config(state=tk.NORMAL)
     else:
          t4.config(state=tk.DISABLED)
          b4.config(state=tk.DISABLED)

def f():
     if chk_f.get():
          chk_d.set(False)
     else:
          chk_d.set(True)
def w():
     if chk_w.get():
          chk_c.set(False)
     else:
          chk_c.set(True)

def d():
     if chk_d.get():
          chk_f.set(False)
     else:
          chk_f.set(True)

def c():
     if chk_c.get():
          chk_w.set(False)
     else:
          chk_w.set(True)


tk.Label(window,text = '       输入指令:', font=("微软雅黑",11)).grid(row = 0, column = 0)
t1 = tk.Text(window, height = 1, width = 40, font=(11))
t1.grid(row = 0, column = 1)
t1.insert('0.0', txt)
tk.Button(window, text = '执行', fg= 'blue', font=("微软雅黑",10), command = command).grid(row = 0, column = 2, ipadx = 17)

tk.Label(window,text = '       目标路径:', font=("微软雅黑",11)).grid(row = 1, column = 0)
t2 = tk.Entry(window, textvariable = path, width=40, font=(11))
t2.grid(row = 1, column = 1)
tk.Button(window, text = ' 选择路径 ', font=("微软雅黑",10), command = lx).grid(row = 1, column = 2)

tk.Label(window,text = '        打包至:', font=("微软雅黑",11)).grid(row = 2, column = 0)
t3 = tk.Entry(window, textvariable = path_to, width=40, font=(11))
t3.grid(row = 2, column = 1)
tk.Button(window, text = ' 选择路径 ', font=("微软雅黑",10), command = lxx).grid(row = 2, column = 2)

tk.Label(window,text = '     图标路径:', font=("微软雅黑",11)).grid(row = 3, column = 0)
t4 = tk.Entry(window, textvariable = path_i, width=40, font=(11))
t4.grid(row = 3, column = 1)
b4 = tk.Button(window, text = ' 选择路径 ', font=("微软雅黑",10), command = li)
b4.grid(row = 3, column = 2)
t4.config(state=tk.DISABLED)
b4.config(state=tk.DISABLED)

chk_i = tk.BooleanVar()
chk_f = tk.BooleanVar()
chk_w = tk.BooleanVar()
chk_d = tk.BooleanVar()
chk_c = tk.BooleanVar()
chk_p = tk.BooleanVar()

chk_f.set(True)
chk_w.set(True)
chk_p.set(True)
#常用
tk.Checkbutton(window, text="-i", font=('',13), variable=chk_i, command = i).grid(column=0, row=4)
tk.Checkbutton(window, text="-F", font=('',13), variable=chk_f, command = f).grid(column=0, row=5)
tk.Checkbutton(window, text="-D", font=('',13), variable=chk_d, command = d).grid(column=0, row=6)
tk.Checkbutton(window, text="-w", font=('',13), variable=chk_w, command = w).grid(column=0, row=7)
tk.Checkbutton(window, text="-c", font=('',13), variable=chk_c, command = c).grid(column=0, row=8)
tk.Checkbutton(window, text="--clean", font=('',10), variable=chk_p).grid(column=0, row=9)
#说明
tk.Label(window,text = '|给应用程序添加图标\t\t\t', font=('',10)).grid(row = 4, column = 1)
tk.Label(window,text = '|指定打包后只生成一个exe格式文件\t\t', font=('',10)).grid(row = 5, column = 1)
tk.Label(window,text = '|创建一个目录,包含exe文件,但依赖多个文件\t', font=('',10)).grid(row = 6, column = 1)
tk.Label(window,text = '|使用控制台,无界面\t\t\t', font=('',10)).grid(row = 7, column = 1)
tk.Label(window,text = '|使用窗口,无控制台\t\t\t', font=('',10)).grid(row = 8, column = 1)
tk.Label(window,text = '|清理打包过程中的临时文件\t\t\t', font=('',10)).grid(row = 9, column = 1)

tk.Button(window, text = ' 确定 ', font=("微软雅黑",11), command = click).grid(row = 9, column = 2, ipadx = 17)
window.mainloop()
