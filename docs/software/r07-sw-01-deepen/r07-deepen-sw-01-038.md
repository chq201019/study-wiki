---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/038-shenhua-obj06-asp17.md
deepened_in: 第2层R07
description: Python 文件/CSV/JSON 落盘的上位机/串口/USB DFU 升级工具：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-038）。
round: R07
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（filesystem/fstream/span）、cppreference.com 与 Qt 6 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- platform/python
- extra_deepen
title: 深化：Python 文件/CSV/JSON 落盘：上位机/串口/USB DFU 升级工具（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Python 文件/CSV/JSON 落盘：上位机/串口/USB DFU 升级工具（双分区）

> 结论先行：R07-SW-01-038 面向 **Python 文件/CSV/JSON 落盘** 的 **上位机/串口/USB DFU 升级工具**，在 Python 3.11 主机存储工具/测试/上位机 上以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-SW-01-038 索引：host-dfu-tool；上位机/串口/USB DFU 升级工具；双分区；Python 文件/CSV/JSON 落盘；os.fsync；statvfs.f_bavail；os.fsync；mmap.mmap；/dev/mtd0；SIGALRM；OSError: [Errno 28] ENOSPC；8a9840215ebd；校验 76afa1dfaca8849853c2d4c6；指纹 858ebd9d6280fb82f9bed93d。 0x76afa1dfaca8849853c2d4c6 0x858ebd9d6280fb82f9bed93d 0x8a9840215ebd 0x76afa1dfaca88a9840。

## 知识点 1：R07-SW-01-038：Python 文件/CSV/JSON 落盘与上位机/串口/USB DFU 升级工具的边界

把 Python 文件/CSV/JSON 落盘 用于 双分区 场景前，R07-SW-01-038 先界定边界：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32，且 open('w', newline='') csv.writer，json.dump ensure_ascii=False，临时文件 os.replace 原子替换，fsync+dir fsync。在 R07-SW-01-038 中，Python 文件/CSV/JSON 落盘 的 上位机/串口/USB DFU 升级工具 被量化为 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32，并按 calculated 口径分开记录。

- 记录号：R07-SW-01-038；对象：Python 文件/CSV/JSON 落盘（SW-01 / 文件系统与掉电一致性）。
- 关键约束：open('w', newline='') csv.writer，json.dump ensure_ascii=False，临时文件 os.replace 原子替换，fsync+dir fsync。
- 目标模式：双分区；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/mtd0 波形、os.fsync 读回与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-01-038）。

- R07-SW-01-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 文件/CSV/JSON 落盘（SW-01）：open('w', newline='') csv.writer，json.dump ensure_ascii=False，临时文件 os.replace 原子替换，fsync+dir fsync |
| F2 关键条件 | 块 4096 B×256 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | os.fsync 与 statvfs.f_bavail；接口调用 os.fsync / mmap.mmap |
| F4 引脚/通道 | /dev/mtd0；中断/事件 SIGALRM |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；PermissionError |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-01-038 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Python 文件/CSV/JSON 落盘的上位机/串口/USB DFU 升级工具数据表与误差（R07-SW-01-038）

验收 Python 文件/CSV/JSON 落盘 的 上位机/串口/USB DFU 升级工具 时，R07-SW-01-038 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 Python 文件/CSV/JSON 落盘 的 上位机/串口/USB DFU 升级工具，R07-SW-01-038，对 Python 文件/CSV/JSON 落盘 做空载与带载 A/B 对照，结果对着 statvfs.f_bavail 与 SIGALRM 计数解释。

- R07-SW-01-038 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-038 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/mtd0 与 statvfs.f_bavail。

## 知识点 3：Python 文件/CSV/JSON 落盘的上位机/串口/USB DFU 升级工具边界与恢复（R07-SW-01-038）

按 R07-SW-01-038 的记录，Python 文件/CSV/JSON 落盘 的 上位机/串口/USB DFU 升级工具，确认时钟、写保护与空间余量，恢复后按同一组用例回归。就 Python 文件/CSV/JSON 落盘 的 上位机/串口/USB DFU 升级工具 而言，R07-SW-01-038，对比正常与失败现场的 os.fsync 读回，记录恢复时间与损失数据范围。

- R07-SW-01-038 的故障与错误索引：

| 症状/错误线索（R07-SW-01-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、os.fsync 未使能 | 读回 os.fsync 与 statvfs.f_bavail，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 SIGALRM 事件计数、/dev/mtd0 波形与 os.fsync 返回值 | 修正配置、擦除对齐或超时 |
| PermissionError | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-038 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 OSError: [Errno 28] ENOSPC / PermissionError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-038）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 PermissionError；修复前后写回复盘表。

## 知识点 4：移植视角：上位机/串口/USB DFU 升级工具的另一种实现（R07-SW-01-038）

R07-SW-01-038 面向 Python 文件/CSV/JSON 落盘 的 上位机/串口/USB DFU 升级工具，用同一组 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。就 Python 文件/CSV/JSON 落盘 的 上位机/串口/USB DFU 升级工具 而言，R07-SW-01-038，评估 双分区 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-SW-01-038 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.fsync + /dev/mtd0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.fsync、SIGALRM 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-038 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 os.fsync 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-01-038）：核对 /dev/mtd0 复用、os.fsync/statvfs.f_bavail 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 5：Python 文件/CSV/JSON 落盘原理与上位机/串口/USB DFU 升级工具机制（R07-SW-01-038）

按 R07-SW-01-038 的记录，Python 文件/CSV/JSON 落盘 的 上位机/串口/USB DFU 升级工具，把 open('w', newline='') csv.writer，json.dump ensure_ascii=False，临时文件 os.replace 原子替换，fsync+dir fsync 映射到块设备接口，必要时回退到最小读写验证。R07-SW-01-038 面向 Python 文件/CSV/JSON 落盘 的 上位机/串口/USB DFU 升级工具，把 os.fsync 与 mmap.mmap 的调用顺序画成时序，确认 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-01-038）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-01-038）：Python 文件/CSV/JSON 落盘 须同时核对 /dev/mtd0、os.fsync 与 statvfs.f_bavail 的读回条件。
- 公式展开（R07-SW-01-038）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-01-038 的公式口径按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-038 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-038） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Python 文件/CSV/JSON 落盘 数据手册为准 |

- R07-SW-01-038 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-01-038） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：Python 文件/CSV/JSON 落盘验收清单与归档（R07-SW-01-038）

R07-SW-01-038 针对 Python 文件/CSV/JSON 落盘 的 上位机/串口/USB DFU 升级工具，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。在 R07-SW-01-038 中，Python 文件/CSV/JSON 落盘 的 上位机/串口/USB DFU 升级工具，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-SW-01-038 交付前逐项勾选：
- [ ] 确认 Python 文件/CSV/JSON 落盘 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-01-038 已归档。
- [ ] 核对 R07-SW-01-038 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 os.fsync 与 statvfs.f_bavail，确认 os.fsync 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-038 的 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PermissionError 注入。
- [ ] 保存 R07-SW-01-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-038）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 Python 文件/CSV/JSON 落盘 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从os.fsync到os.fsync：Python 文件/CSV/JSON 落盘配置（R07-SW-01-038）

在 R07-SW-01-038 中，Python 文件/CSV/JSON 落盘 的 上位机/串口/USB DFU 升级工具，先执行 os.fsync 完成最小初始化，失败时按 OSError: [Errno 28] ENOSPC 分支记录现场。Python 文件/CSV/JSON 落盘 的 上位机/串口/USB DFU 升级工具 在 R07-SW-01-038 里，把超时设为 100 ms 并检查返回值，确认 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与预期一致。

- 可复现步骤（R07-SW-01-038）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-01-038 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.fsync、statvfs.f_bavail，调用 os.fsync 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mmap.mmap 输出，按 R07-SW-01-038 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-038）。

- 主代码示例（R07-SW-01-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-01-038 | Python 文件/CSV/JSON 落盘 | 上位机/串口/USB DFU 升级工具 | 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 1024
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=os.fsync reg2=statvfs.f_bavail pin=/dev/mtd0 irq=SIGALRM；os.fsync / mmap.mmap
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / PermissionError；条件 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32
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
    atomic_write("r07-R07-SW-01-038.json", b'{"cid":"R07-SW-01-038","pages":%d}' % pages)
    print("R07-SW-01-038", "pages", pages, "block", block, "pin", "/dev/mtd0", "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-01-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-038 台架/跟踪检查：Python 文件/CSV/JSON 落盘 / 上位机/串口/USB DFU 升级工具
# 期望：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32；os.fsync 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 statvfs.f_bavail 状态位、OSError: [Errno 28] ENOSPC 与 PermissionError，再记录 块 4096 B×256 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-01-038 batch=SW-01 topic=filesystem pin=/dev/mtd0 irq=SIGALRM tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 排障 R07-SW-01-038：Python 文件/CSV/JSON 落盘 的 上位机/串口/USB DFU 升级工具 出现 OSError: [Errno 28] ENOSPC，复现条件 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32；保存 statvfs.f_bavail 状态与 /dev/mtd0 波形后排除外围，确认 os.fsync 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-01-038）

> 以下链接把 R07-SW-01-038 中的 Python 文件/CSV/JSON 落盘 与 上位机/串口/USB DFU 升级工具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 FDS/Settings 硬件：存储测试点与仪器探头（量产）](/docs/hardware/r07-hw03-eeprom-fram/108-eeprom-13-16-storage-testpoint-probe)（硬件开发 · HW-03）
- [深化：l2 编程模型阶段：项目衔接与作品产出（复盘）](/docs/course/cr-01-deepen/135-shenhua-obj03-asp11)（课程路线 · CR-01）
- [nRF52 外部 Flash LittleFS 性能：勘误与存储限制（低功耗）](/docs/chips/r07-ch04-nrf-storage/009-filesystem-12-16-errata-storage-limit)（芯片专栏 · CH-04）
- 原页互链：[深化：字符串与缓冲区：架构分层与解耦（实战）](/docs/software/sw-01-deepen/038-shenhua-obj06-asp17)（同栏目基础页，R07 独立深化对应原页）
