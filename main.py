#bagian 1,pembuka
#versi 1.0.0
#perbaikan pada command kucing dan tulis
#membuat beberapa bug mangkrak,seperti presiden ke delapan RI saat perbaikan jalan
import json, os, time
#DISINILAH aku berperan!
REG = {
   "l" : [],
    "Shortcut" : [],
    "directory" : [
        {
            "position" : "/home/etc/User",
            "file" : []
        },
        {
            "position" : "/home/etc/App",
            "file" : []
        },
        {
            "position" : "/system/config/User",
            "file" : [
                {
                    "name" : "system.config.password.ini",
                    "data" : None
               },
               {
                "name" : "system.config.directory.default.ini",
                "data" : "/home/etc/User"
               }
            ]
        }
    ]
    }
try:
    with open("Disk.VhdskJ", "r") as f:
        REG = json.load(f)
except:
    pass #LOH YO GAK TAU
def ovwr(Name, NewValue):
    for VAR in REG["directory"]:
        if VAR["position"] == position:
            for VARS in VAR["file"]:
                if VARS["name"] == Name:
                    VARS["data"] = NewValue
                    return True
                else:
                    pass#peess,kempess
def regeditD(Name, NewValue):
    FOUND = False
    for VAR in REG:
        if VAR == Name:
            REG[VAR] = NewValue
            FOUND = True
        else:
            pass
    if FOUND == False:
        for VAR in REG["directory"]:
            A = VAR["file"]
            B = VAR["position"]
            if Name == A:
                VAR["file"] = NewValue
            elif Name == B:
                VAR["position"] = NewValue
            else:
                for VARS in VAR["file"]:
                    if VARS["name"] == Name:
                        VARS["name"] = NewValue
                        FOUND = True
                    elif VARS["data"] == Name:
                        VARS["data"] = NewValue
                    
def password():
    for i in REG["directory"]:
        if i["position"] == "/system/config/User":
            for I in i["file"]:
                if I["name"] == "system.config.password.ini":
                    return I["data"]
                else:
                    pass
        else:
            pass
def Apassword(renya):
    for i in REG["directory"]:
        if i["position"] == "/system/config/User":
            for I in i["file"]:
                if I["name"] == "system.config.password.ini":
                    I["data"] = renya
                else:
                    pass
        else:
            pass
position = REG["directory"][2]["file"][1]["data"]
try:
    import kernel
    tess = kernel.kernel()
    os.system('cls')
    time.sleep(2)
    print(tess["BootLogo"])
    time.sleep(3)
except:
    print("""
A KERNEL FAILURE HAS OCCURRED; THE OPERATING SYSTEM FAILED TO BOOT
ERROR CODE:0x000000
NULL conditions
READING FAILED""")
    input("")
    exit()
try:
    if tess["SystemC"] == "0x000007":
        pass
    else:
        raise AttributeError
except:
    print("""
BOOT SECTOR READ ERROR
UNABLE TO BOOT
""")
    input("")
    exit()
passwor = input("password:")
Truepass = password()
if passwor == Truepass or Truepass == None:
    pass
else:
    exit()
#bagian 2,sistem
while True:
    try:
        while True:
            pel = {
                "name" : "",
                "data" : None
            }
            trysi = {
                "position" : "",
                "file" : []
            }#kamu tau kan klo trysi dibaca cepet jadi trasi atau terasi?
            found = False
            template = {
                "file" : "",
                "shortcut" : ""
            }
            if passwor == Truepass or Truepass == None:
                code = input(f"#{position}$ROOT#CLASS0$ ")
                #shortcut
                for IY in REG["Shortcut"]:
                    if IY["shortcut"] == code:
                        found = True
                        for III in REG["directory"]:
                            if III["position"] == "/home/etc/App":
                                for AW in III["file"]:
                                    if IY["file"] == AW["name"]:
                                        exec(AW["data"])
                                    else:
                                        pass
                            else:
                                pass
                    else:
                        pass
                        #teknik TIMPA BRO!
        #HELP@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
                if code == "help":
                    print("""
        help
        write <TEXT> <FILENAME>
        cat <FILENAME>
        mkdir <FOLDERNAME>
        cd <FULL_PATH>
        clear
        passwd <NEW_PASSWORD>
        install <fileName.json>
        <shortcutName>
        exit
                """)
        #WRITEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE
                elif code.startswith("write "):#WAKTUNYA TUNJUkIN SKILL KU!
                    pemisah = code[6:].rsplit(" ", 1)
                    if len(pemisah) == 2:
                        filename = pemisah[1]
                        dataF = pemisah[0]
                        APA = ovwr(filename, dataF)
                        if APA == True:
                            pass
                        elif APA != True:
                            for A in REG["directory"]:
                                if A["position"] == position:
                                
                                    pel["name"] = filename
                                    pel["data"] = dataF
                                    A["file"].append(pel)
                                else:
                                    pass#HANYA UNTUK PROYEK INI else ku berstatus dapat diraih
                        else:
                            pass
                    else:
                        print("ERROR")
        #CAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAT
                elif code.startswith("cat "):
                    fileN = code[4:]
                    for Ayia in REG["directory"]:
                        if Ayia["position"] == position:
                            for Ak in Ayia["file"]:
                                if fileN == Ak["name"]:
                                    print(Ak["data"])
                                    break
                                else:
                                    pass
                            break
                        else:
                            pass
                elif code == "exit":
                    exit()
                elif code.startswith("install "):
                    with open(code[8:], "r") as f:
                        exe = json.load(f)
                    with open(exe["MainApp"]) as f:
                        exe2 = f.read()
                    REG["l"].append(code[8:])
                    short = input("shortcut name for command:")
                    template["file"] = exe["MainApp"]
                    template["shortcut"] = short
                    REG["Shortcut"].append(template)#AGAR KESIMPEN DAN KE REFRESH
                    #PRAT 2 ya ges ya
                    for NGISING in REG["directory"]:
                        Aku = NGISING
                        if Aku["position"] == "/home/etc/App":
                            pel["name"] = exe["MainApp"]
                            pel["data"] = exe2
                            Aku["file"].append(pel)
                        else:
                            pass
                elif code.startswith("clear"):
                    try:
                       os.system('cls')
                    except:
                        pass
                elif code.startswith("mkdir "):
                    trysi["position"] = f"{position}/{code[6:]}"
                    REG["directory"].append(trysi)
                elif code.startswith("cd "):
                    for II in REG["directory"]:
                        if code[3:] == II["position"]:
                            position = II["position"]
                            break
                        else:
                            pass
                elif code.startswith("passwd "):
                    AA = code[7:]
                    Apassword(AA)
                elif code == "regedit":
                    print(REG)#agak chaos
                    REGED = input("""
        run command:
        [1]set <system registry> <True/False>
        [2]set <systemRegistry> <value>
        >""")
                    #commmand,BAHAYA LOH!
                    per = REGED.split(" ", 2)
                    if len(per) == 3 and per[0] == "set":
                        A = per[1]
                        B = per[2]
                        regeditD(A, B)
                else:
                    if found == False:
                        print(f"UNABLE to locate command:{code}")
                    elif found == True:
                        pass    
                with open("Disk.VhdskJ", "w") as f:
                    json.dump(REG, f)  
            else:
                break
    except Exception as e:
        print(f"""
    BlackScreenOfDeath
    Your or system is editing registry in regedit!
    {e}
    Formating......""")
    REG = kernel.backup()
    time.sleep(4)
    with open("Disk.VhdskJ", "w") as f:
        json.dump(REG, f)
    position = REG["directory"][2]["file"][1]["data"]
