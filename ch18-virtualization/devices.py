"""이 VM에 연결된 PCI 장치를 나열하고, 서버에 꼭 필요한 것과 확인할 것으로 나눈다(읽기만 한다)"""
import pathlib
CLASS = {'01': '저장 장치', '02': '네트워크', '03': '화면', '05': '메모리', '06': '브리지(칩셋)', '07': '통신', '08': '시스템', '0c': '직렬 버스(USB 등)', '00': '분류 없음'}
NEED = {'virtio-pci/net', 'virtio-pci/blk'}
VIRTIO = {'0001': 'net', '0002': 'blk', '0003': 'console', '0005': 'balloon', '0004': 'rng', '0008': 'scsi', '0013': 'vsock'}
n = ask = 0
for d in sorted(pathlib.Path('/sys/bus/pci/devices').iterdir()):
    cls = (d / 'class').read_text()[2:4]
    drv = (d / 'driver').resolve().name if (d / 'driver').exists() else '-'
    vt = next((VIRTIO.get((v / 'device').read_text().strip()[2:], '?') for v in d.glob('virtio*')), '')
    name = drv + ('/' + vt if vt else '')
    need = name in NEED or cls == '06'
    n += 1; ask += not need
    print(f'{d.name[5:]}  {name:<22}{"필요" if need else "확인"}  {CLASS.get(cls, cls)}')
print(f'장치 {n}개: 필요 {n - ask}개, 확인 {ask}개')
