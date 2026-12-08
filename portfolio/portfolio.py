import wave, csv, subprocess
from datetime import timedelta
from pathlib import Path


class Folder:
    def __init__(self, path:str):
        self.path = Path(path)

    def make_list(self):
        file_list = list(self.path.glob("*.wav"))
        return file_list

class WavFile:
    def __init__(self, path:Path):
        self.path = path
        self.name = path.name

        with wave.open(str(self.path), mode="rb") as wf:
            self.channels = wf.getnchannels()
            self.framerate = wf.getframerate()
            frames = wf.getnframes()
            self.duration = frames / self.framerate
            sampwidth = wf.getsampwidth()
            self.bit_depth = sampwidth * 8


    def format_duration(self):
        return timedelta(seconds = int(self.duration))

class CsvExporter:
    def export_csv(self, wav_paths: list[Path], export_path:str):
        try:
            with open(f"{export_path}/export_list.csv", mode="w", newline="", encoding="utf-8-sig") as f:
                writer = csv.writer(f)
                writer.writerow(["ファイル名", "ビット深度", "フレームレート", "長さ"])
                for path in wav_paths:
                    try:
                        wavfile = WavFile(path)
                        writer.writerow([wavfile.name, wavfile.bit_depth, wavfile.framerate, wavfile.format_duration()])
                    except Exception as e:
                        print(f"{path.name}は読み込めなかったのでスキップしました（理由：{type(e).__name__}/{e}）")
        except PermissionError:
            print("CSVファイルを開いている場合は、閉じてからもう一度実行してください")




# -- ここから実行部分 --
 
def main():
    target_path = input("書き出したいフォルダのパスを入力") 
    if Path(target_path).is_dir() == False:
        print("指定されたフォルダが見つかりません")
        exit()
    target_folder = Folder(target_path)
    wav_path = target_folder.make_list()
    if len(wav_path) == 0:
            print("指定されたフォルダにwavファイルがありませんでした")
            exit()
    print(target_path)
    exporter = CsvExporter()
    exporter.export_csv(wav_path, target_path)

    subprocess.Popen(["start", "", f"{target_path}/export_list.csv"], shell=True)

main()