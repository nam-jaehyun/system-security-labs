"""이미지의 레이어마다 들어 있는 파일을 찾는다. usage: python3 layers.py 이미지 파일이름"""
import io, json, subprocess, sys, tarfile
img, want = sys.argv[1:]
t = tarfile.open(fileobj=io.BytesIO(subprocess.run(['docker', 'save', img], capture_output=True, check=True).stdout))
man = json.load(t.extractfile('manifest.json'))[0]; found = 0
for i, name in enumerate(man['Layers'], 1):
    for m in tarfile.open(fileobj=t.extractfile(name)):
        base = m.name.split('/')[-1]
        if base == want:
            found += 1
            print(f'layer {i}: {m.name}  = {tarfile.open(fileobj=t.extractfile(name)).extractfile(m).read().decode().strip()}')
        elif base == '.wh.' + want:
            print(f'layer {i}: {m.name}  (삭제 표시)')
print(f'{img}: 레이어 {len(man["Layers"])}개, {want} {found}개')
