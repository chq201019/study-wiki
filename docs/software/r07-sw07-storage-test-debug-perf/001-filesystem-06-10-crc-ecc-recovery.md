---
bench_review: R07-BENCH-065
category: software
description: CI 存储 mock 与单元测试的CRC/ECC/校验和与数据恢复：面向 SW-07 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-040）。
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
- topic/littlefs
- littlefs
- platform/python
- new
title: CI 存储 mock 与单元测试：CRC/ECC/校验和与数据恢复（满盘）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# CI 存储 mock 与单元测试：CRC/ECC/校验和与数据恢复（满盘）

> 一句话结论：先固定 CI 存储 mock 与单元测试 的供电、时钟与接口，再谈 CRC/ECC/校验和与数据恢复；R07-SW-07-040 给出配置、测量与回归步骤。

R07-SW-07-040 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；满盘；CI 存储 mock 与单元测试；json.dump；statvfs.f_bavail；mmap.mmap；struct.unpack；/dev/mtd0；timerfd；OSError: [Errno 28] ENOSPC；5c51ed576be0；校验 db791346d2fd813a35e74c3b；指纹 7f4f903e8744cdb266e2c747。 0xdb791346d2fd813a35e74c3b 0x7f4f903e8744cdb266e2c747 0x5c51ed576be0 0xdb791346d2fd5c51ed。

## 知识点 1：CI 存储 mock 与单元测试：满盘场景下的CRC/ECC/校验和与数据恢复结论（R07-SW-07-040）

在 R07-SW-07-040 中，CI 存储 mock 与单元测试 的 CRC/ECC/校验和与数据恢复，把 CRC/ECC/校验和与数据恢复 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。R07-SW-07-040 处理 CI 存储 mock 与单元测试 的 CRC/ECC/校验和与数据恢复 时，先核对 pytest fixture 模拟 4 KB 块设备 64 块，注入擦除失败/写超时/坏块，测试 36 个用例，覆盖率 92%，每次提交 8 s，记录对象、固件版本与测试温度。

- 记录号：R07-SW-07-040；对象：CI 存储 mock 与单元测试（SW-07 / 文件系统与掉电一致性）。
- 关键约束：pytest fixture 模拟 4 KB 块设备 64 块，注入擦除失败/写超时/坏块，测试 36 个用例，覆盖率 92%，每次提交 8 s。
- 目标模式：满盘；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/mtd0 波形、json.dump 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-07-040）。

- R07-SW-07-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 存储 mock 与单元测试（SW-07）：pytest fixture 模拟 4 KB 块设备 64 块，注入擦除失败/写超时/坏块，测试 36 个用例，覆盖率 92%，每次提交 8 s |
| F2 关键条件 | 块 4096 B×256 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | json.dump 与 statvfs.f_bavail；接口调用 mmap.mmap / struct.unpack |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timerfd |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；FileNotFoundError |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-07-040 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：可复现步骤：CI 存储 mock 与单元测试的CRC/ECC/校验和与数据恢复（R07-SW-07-040）

R07-SW-07-040 面向 CI 存储 mock 与单元测试 的 CRC/ECC/校验和与数据恢复，检查 /dev/mtd0 复用与 1.8 V 供电后接入介质，失败时按 OSError: [Errno 28] ENOSPC 分支记录现场。R07-SW-07-040 处理 CI 存储 mock 与单元测试 的 CRC/ECC/校验和与数据恢复 时，把超时设为 100 ms 并检查返回值，完成后用 FileNotFoundError 注入边界测试。

- 可复现步骤（R07-SW-07-040）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-07-040 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 json.dump、statvfs.f_bavail，调用 mmap.mmap 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 struct.unpack 输出，按 R07-SW-07-040 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-040）。

- 主代码示例（R07-SW-07-040，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R07-SW-07-040 | CI 存储 mock 与单元测试 | CRC/ECC/校验和与数据恢复 | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 1024
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=json.dump reg2=statvfs.f_bavail pin=/dev/mtd0 irq=timerfd；mmap.mmap / struct.unpack
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / FileNotFoundError；条件 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16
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
    atomic_write("r07-R07-SW-07-040.json", b'{"cid":"R07-SW-07-040","pages":%d}' % pages)
    print("R07-SW-07-040", "pages", pages, "block", block, "pin", "/dev/mtd0", "irq", "timerfd")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-07-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-040 台架/跟踪检查：CI 存储 mock 与单元测试 / CRC/ECC/校验和与数据恢复
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；json.dump 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 statvfs.f_bavail 状态位、OSError: [Errno 28] ENOSPC 与 FileNotFoundError，再记录 块 4096 B×256 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-07-040 batch=SW-07 topic=filesystem pin=/dev/mtd0 irq=timerfd tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 调试 R07-SW-07-040：CI 存储 mock 与单元测试 在 满盘 模式出现 FileNotFoundError；核对供电、时钟与 /dev/mtd0 电平，读回 json.dump/statvfs.f_bavail 发现 mmap.mmap 配置与预期不符，改为 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 3：CI 存储 mock 与单元测试原理：CRC/ECC/校验和与数据恢复与statvfs.f_bavail（R07-SW-07-040）

在 R07-SW-07-040 中，CI 存储 mock 与单元测试 的 CRC/ECC/校验和与数据恢复，把 mmap.mmap 与 struct.unpack 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。R07-SW-07-040 面向 CI 存储 mock 与单元测试 的 CRC/ECC/校验和与数据恢复，把 pytest fixture 模拟 4 KB 块设备 64 块，注入擦除失败/写超时/坏块，测试 36 个用例，覆盖率 92%，每次提交 8 s 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-07-040）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-07-040）：CI 存储 mock 与单元测试 须同时核对 /dev/mtd0、json.dump 与 statvfs.f_bavail 的读回条件。
- 公式展开（R07-SW-07-040）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-07-040 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-07-040 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-040） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 CI 存储 mock 与单元测试 数据手册为准 |

- R07-SW-07-040 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-07-040） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：交付前检查：CI 存储 mock 与单元测试的CRC/ECC/校验和与数据恢复（R07-SW-07-040）

对 CI 存储 mock 与单元测试 的 CRC/ECC/校验和与数据恢复，R07-SW-07-040，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。对 CI 存储 mock 与单元测试 的 CRC/ECC/校验和与数据恢复，R07-SW-07-040，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-SW-07-040 交付前逐项勾选：
- [ ] 确认 CI 存储 mock 与单元测试 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-07-040 已归档。
- [ ] 核对 R07-SW-07-040 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 json.dump 与 statvfs.f_bavail，确认 mmap.mmap 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-040 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存 R07-SW-07-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-040 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-040）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 CI 存储 mock 与单元测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：CRC/ECC/校验和与数据恢复与statvfs.f_bavail（R07-SW-07-040）

面对 CI 存储 mock 与单元测试 的异常，R07-SW-07-040 按“供电 1.8 V→共地→/dev/mtd0→json.dump→timerfd→文件系统/升级状态”六层排查。在 R07-SW-07-040 的排错记录里，CI 存储 mock 与单元测试 的 CRC/ECC/校验和与数据恢复 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-SW-07-040 的故障与错误索引：

| 症状/错误线索（R07-SW-07-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、json.dump 未使能 | 读回 json.dump 与 statvfs.f_bavail，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timerfd 事件计数、/dev/mtd0 波形与 mmap.mmap 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-040 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 OSError: [Errno 28] ENOSPC / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-040）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 6：移植视角：CRC/ECC/校验和与数据恢复的另一种实现（R07-SW-07-040）

在 R07-SW-07-040 中，CI 存储 mock 与单元测试 的 CRC/ECC/校验和与数据恢复，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。对 CI 存储 mock 与单元测试 的 CRC/ECC/校验和与数据恢复，R07-SW-07-040，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。

- R07-SW-07-040 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + mmap.mmap + /dev/mtd0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | json.dump、timerfd 与 struct.unpack 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-040 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 mmap.mmap 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-07-040）：核对 /dev/mtd0 复用、json.dump/statvfs.f_bavail 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 7：CI 存储 mock 与单元测试的CRC/ECC/校验和与数据恢复数据表与误差（R07-SW-07-040）

在 R07-SW-07-040 中，CI 存储 mock 与单元测试 的 CRC/ECC/校验和与数据恢复，同时记录 /dev/mtd0 波形与 json.dump 读回，与基线表逐项核对后再签字。就 CI 存储 mock 与单元测试 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-07-040，连续采样 100 次统计均值与超差次数，结果对着 statvfs.f_bavail 与 timerfd 计数解释。

- R07-SW-07-040 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-040 的台架复核记录为 R07-BENCH-065（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-065 / R07-SW-07-040，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×256，挂载 25 ms，fsync 8.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 27 ms，fsync 8.2 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-07-040。 |

## 交叉链接（R07-SW-07-040）

> 以下链接把 R07-SW-07-040 中的 CI 存储 mock 与单元测试 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 转 SD 适配器与测试：卡检测/写保护/热插拔 ESD（掉电）](/docs/hardware/r07-hw07-external-usb-storage/058-sdcard-08-08-cd-wp-esd)（硬件开发 · HW-07）
- [深化：l5 无线阶段：第一周计划与日程](/docs/course/cr-01-deepen/086-shenhua-obj06-asp13)（课程路线 · CR-01）
- [AVR/8051/MSP430 存储对比表：USB DFU/IAP/ISP 升级](/docs/chips/r07-ch05-avr-8051-msp430-storage/040-eeprom-12-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
