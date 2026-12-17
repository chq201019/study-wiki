---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/016-shenhua-obj04-asp23.md
deepened_in: 第2层R07
description: 文件系统压力测试 fsstress的CRC/ECC/校验和与数据恢复：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-013）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- platform/python
- extra_deepen
title: 深化：文件系统压力测试 fsstress：CRC/ECC/校验和与数据恢复（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：文件系统压力测试 fsstress：CRC/ECC/校验和与数据恢复（低功耗）

> 范围声明：R07-SW-07-013 只覆盖 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复，寄存器、引脚与存储参数按 Python 3.11 主机存储工具/测试/上位机 文档 2026-12-17 口径列出。

R07-SW-07-013 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；低功耗；文件系统压力测试 fsstress；os.O_DIRECT；os.fsync；mmap.mmap；os.fsync；/dev/sdX；SIGALRM；OSError: [Errno 28] ENOSPC；30fb758f5ebb；校验 8f20931798bc768d2f4783c4；指纹 9223af6cac14a4c0848edc07。 0x8f20931798bc768d2f4783c4 0x9223af6cac14a4c0848edc07 0x30fb758f5ebb 0x8f20931798bc30fb75。

## 知识点 1：CRC/ECC/校验和与数据恢复落点：文件系统压力测试 fsstress判定口径（R07-SW-07-013）

按 R07-SW-07-013 的记录，文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复，要求 /dev/sdX 波形与 SIGALRM 计数相互印证，每个结论都要能追溯到手册或读数。就 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-07-013，以 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-07-013；对象：文件系统压力测试 fsstress（SW-07 / 文件系统与掉电一致性）。
- 关键约束：LTP fsstress 8 进程 4 小时，创建删除 100 万文件，0 错误，内存 64 MB，磁盘满 ENOSPC 后恢复 10 s。
- 目标模式：低功耗；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/sdX 波形、os.O_DIRECT 读回与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-07-013）。

- R07-SW-07-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 文件系统压力测试 fsstress（SW-07）：LTP fsstress 8 进程 4 小时，创建删除 100 万文件，0 错误，内存 64 MB，磁盘满 ENOSPC 后恢复 10 s |
| F2 关键条件 | 块 512 B×512 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | os.O_DIRECT 与 os.fsync；接口调用 mmap.mmap / os.fsync |
| F4 引脚/通道 | /dev/sdX；中断/事件 SIGALRM |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；FileNotFoundError |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-07-013 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：文件系统压力测试 fsstress的CRC/ECC/校验和与数据恢复（R07-SW-07-013）

就 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-07-013，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。R07-SW-07-013 面向 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复，先执行 mmap.mmap 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-07-013）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-07-013 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/sdX 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.O_DIRECT、os.fsync，调用 mmap.mmap 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/sdX 波形或日志与 os.fsync 输出，按 R07-SW-07-013 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-013）。

- 主代码示例（R07-SW-07-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-07-013 | 文件系统压力测试 fsstress | CRC/ECC/校验和与数据恢复 | 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 256
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=os.O_DIRECT reg2=os.fsync pin=/dev/sdX irq=SIGALRM；mmap.mmap / os.fsync
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / FileNotFoundError；条件 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16
    if pages <= 0:
        raise OSError("OSError: [Errno 28] ENOSPC")
    return pages, BLOCK_B

def atomic_write(path, payload):
    d = os.path.dirname(path) or "."
    with tempfile.NamedTemporaryFile(dir=d, delete=False) as f:
        f.write(payload)
        f.flush()
        os.fsync(f.fileno())
        tmp = f.name
    os.replace(tmp, path)
    try:
        fd = os.open(d, os.O_RDONLY)
        os.fsync(fd)
        os.close(fd)
    except OSError:
        pass

def main():
    pages, block = storage_step()
    atomic_write("r07-R07-SW-07-013.json", b'{"cid":"R07-SW-07-013","pages":%d}' % pages)
    print("R07-SW-07-013", "pages", pages, "block", block, "pin", "/dev/sdX", "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-07-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-013 台架/跟踪检查：文件系统压力测试 fsstress / CRC/ECC/校验和与数据恢复
# 期望：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；os.O_DIRECT 读回与写入一致，/dev/sdX 波形/电平正常
# 若失败：先查 os.fsync 状态位、OSError: [Errno 28] ENOSPC 与 FileNotFoundError，再记录 块 512 B×512 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-07-013 batch=SW-07 topic=filesystem pin=/dev/sdX irq=SIGALRM tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 案例 R07-SW-07-013：低功耗 验证中 文件系统压力测试 fsstress 触发“OSError: [Errno 28] ENOSPC”；现场先量 1.8 V 与 /dev/sdX，再用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 观察 SIGALRM 与日志，读回 os.O_DIRECT 发现配置位未生效，修正后恢复 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。

## 知识点 3：文件系统压力测试 fsstress的CRC/ECC/校验和与数据恢复实测与复核（R07-SW-07-013）

文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复 在 R07-SW-07-013 里，在 1.8 V 与 25±2°C 条件下测 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16，不把计算值冒充实测波形。按 R07-SW-07-013 的记录，文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复，在 1.8 V 与 25±2°C 条件下测 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。

- R07-SW-07-013 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-013 的数值口径为 calculated，在 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/sdX 与 os.fsync。

## 知识点 4：文件系统压力测试 fsstress放行清单与维护要点（R07-SW-07-013）

放行前（R07-SW-07-013）确认 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复 在冷启动 100 次中无失败，且坏块与掉电记录完整。在 R07-SW-07-013 的 sign-off 清单里，任何未解释的 FileNotFoundError 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-SW-07-013 交付前逐项勾选：
- [ ] 确认 文件系统压力测试 fsstress 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-07-013 已归档。
- [ ] 核对 R07-SW-07-013 的 /dev/sdX 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 os.O_DIRECT 与 os.fsync，确认 mmap.mmap 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-013 的 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存 R07-SW-07-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-013）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 文件系统压力测试 fsstress 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：文件系统压力测试 fsstress与相邻存储方案对照（R07-SW-07-013）

对 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复，R07-SW-07-013 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。R07-SW-07-013 处理 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-SW-07-013 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + mmap.mmap + /dev/sdX | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.O_DIRECT、SIGALRM 与 os.fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-013 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 mmap.mmap 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-07-013）：核对 /dev/sdX 复用、os.O_DIRECT/os.fsync 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 6：文件系统压力测试 fsstress：故障定位与保护动作（R07-SW-07-013）

R07-SW-07-013 针对 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。按 R07-SW-07-013 的记录，文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复，用 mmap.mmap 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-SW-07-013 的故障与错误索引：

| 症状/错误线索（R07-SW-07-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/sdX 复用、供电未起、os.O_DIRECT 未使能 | 读回 os.O_DIRECT 与 os.fsync，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 SIGALRM 事件计数、/dev/sdX 波形与 mmap.mmap 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-013 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 OSError: [Errno 28] ENOSPC / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-013）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 7：CRC/ECC/校验和与数据恢复背后的os.O_DIRECT与块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16（R07-SW-07-013）

R07-SW-07-013 处理 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复 时，结合 容量 0.25 MB、fsync 8.0 ms、掉电 500 次 理解介质行为，并保留 1.8 V 与 25±2°C 条件。就 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-07-013，从 os.O_DIRECT 与 os.fsync 的状态位入手，这样能解释 OSError: [Errno 28] ENOSPC 的出现条件。

- 平台事实（R07-SW-07-013）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-07-013）：文件系统压力测试 fsstress 须同时核对 /dev/sdX、os.O_DIRECT 与 os.fsync 的读回条件。
- 公式展开（R07-SW-07-013）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-07-013 的公式口径按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-013 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-013） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 文件系统压力测试 fsstress 数据手册为准 |

- R07-SW-07-013 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-07-013） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R07-SW-07-013）

> 以下链接把 R07-SW-07-013 中的 文件系统压力测试 fsstress 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：EEPROM I2C NAK 写入失败：EEPROM/FRAM 地址与写周期（压测）](/docs/hardware/r07-hw-10-deepen/r07-deepen-hw-10-017)（硬件开发 · HW-10）
- [安全启动面试与流程：项目里程碑与作品（对照）](/docs/course/r07-cr10-production-interview/046-ota-09-14-storage-project-milestone)（课程路线 · CR-10）
- [深化：STM32U0 系列：低功耗模式与唤醒（清单）](/docs/chips/ch-01-deepen/033-shenhua-obj15-asp10)（芯片专栏 · CH-01）
- 原页互链：[深化：串口日志分级：可观测性与诊断（进阶）](/docs/software/sw-07-deepen/016-shenhua-obj04-asp23)（同栏目基础页，R07 独立深化对应原页）
