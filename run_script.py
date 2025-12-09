import sublime
import sublime_plugin

import subprocess
import time
class RunScriptCommand(sublime_plugin.WindowCommand):
    def run(self):
        window = self.window
        active_view = window.active_view()
        views = window.views()
        
        if active_view is None or len(views) <= 1:
            return

        try:
            # subprocess.Popen("start cmd /k cd /d \"" + "\\".join(active_view.file_name().split("\\")[0:-1]) + "\" && python \"" + active_view.file_name() + "\"", shell=True)

            # bat_path = os.path.join(file_dir, "run_in_cmd.bat")

            with open("\\".join(active_view.file_name().split("\\")[0:-1]) + "\\run_in_cmd.bat", "w") as f:
                f.write('cd /d "' + "\\".join(active_view.file_name().split("\\")[0:-1]) + '"\n')
                f.write('python "' + active_view.file_name() + '"\n')


            subprocess.Popen('start cmd /k "' + "\\".join(active_view.file_name().split("\\")[0:-1]) + '\\run_in_cmd.bat"', shell=True)


            # p = subprocess.Popen(
            #     ["cmd"], 
            #     stdin=subprocess.PIPE,
            #     stdout=subprocess.PIPE,
            #     stderr=subprocess.PIPE,
            #     text=True,
            #     shell=True
            # )


            # p.stdin.write("cd /d \"" + "\\".join(active_view.file_name().split("\\")[0:-1]) + "\" && python \"" + active_view.file_name() + "\"")
            # p.stdin.flush()


            print(active_view.file_name())
        except ValueError:
            pass
        except Exception as e:
            pass
