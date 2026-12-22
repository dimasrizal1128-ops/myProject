def kernel():
    ker = {
        "OS" : True,
        "BootLogo" : r"""
                      ▄▄░▀▀▄                             
                      █  ▓█                              
  ▀▄▄▄▄▄▄▄▀▄▄▄▄▄▄▀    █░░▀█    ▀▄▄▄▄▄▄▄▀     ▄▀▀█▀▀█▀▄▄  
 ██▓██▀██▓██▒███▓██    ▀▀▀    ██▓██▀██▓██   █ ░▒█  ▒█▓█░ 
█▓▒▓ ▌ ▐ ▓▒▓█▌▐ ▓▒▓█ ▀█▒▓▒█▀ █▓▒▓     ▓▒▓█ █▒░▒░░  ▀░▀▀▀ 
█▒░▒▓   ▓▒░▒█  ▓▒░▒█  █▓█▓░  █▒░▒▓   ▓▒░▒█   ▀▀▀▀▀▄▄▄▄▄  
█░ ░▓   ▓░ ░█  ▓░ ░█  █ ░ ▒  █░ ░▓   ▓░ ░█  ▄▄▄▄▄  ▐░▓█▓█
██ ░░   ░░ ██  ░░ ██  █░▒░▓   █ ░▒ ▄ ▒░ █  ▐▓▒░░▒▄ ▄▒░ █▀
▄▄▀▄▄   ▄▄▀▄▄  ▄▄▀▄▄ ▄█■▀▀ ▄   ▀▄▄▄■▄▄▄▀     ▀▀▀▀▄▄▄▄▀   
""",
        "SystemC" : "0x000007"
    }
    return ker
def backup():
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
    return REG
