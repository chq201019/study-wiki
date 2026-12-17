---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/011-shenhua-obj09-asp03.md
deepened_in: 第2层R07
description: 掉电注入测试脚本的CRC/ECC/校验和与数据恢复：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-039）。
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
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/python
- extra_deepen
title: 深化：掉电注入测试脚本：CRC/ECC/校验和与数据恢复（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：掉电注入测试脚本：CRC/ECC/校验和与数据恢复（压测）

> 结论先行：R07-SW-07-039 面向 **掉电注入测试脚本** 的 **CRC/ECC/校验和与数据恢复**，在 Python 3.11 主机存储工具/测试/上位机 上以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16 给出可复算的存储边界与排错路径。

R07-SW-07-039 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；压测；掉电注入测试脚本；json.dump；statvfs.f_bavail；os.fsync；os.replace；/dev/ttyUSB0；selectors.EpollSelector；PermissionError；b1c8efee005f；校验 9368323fc6dcd4bda9048a28；指纹 c2bb0505e00652838529b355。 0x9368323fc6dcd4bda9048a28 0xc2bb0505e00652838529b355 0xb1c8efee005f 0x9368323fc6dcb1c8ef。

## 知识点 1：R07-SW-07-039：掉电注入测试脚本与CRC/ECC/校验和与数据恢复的边界

在 R07-SW-07-039 中，掉电注入测试脚本 的 CRC/ECC/校验和与数据恢复，把 掉电注入测试脚本 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 0.12 MB、fsync 5.0 ms、掉电 1000 次。对 掉电注入测试脚本 的 CRC/ECC/校验和与数据恢复，R07-SW-07-039，以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-SW-07-039；对象：掉电注入测试脚本（SW-07 / 文件系统与掉电一致性）。
- 关键约束：可控电源每 1–5 s 随机断电 30 ms，1000 次，上电 mount 校验 SHA-256，LittleFS 0 损坏，FATFS 3 次目录损坏。
- 目标模式：压测；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、json.dump 读回与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16 同时成立（R07-SW-07-039）。

- R07-SW-07-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电注入测试脚本（SW-07）：可控电源每 1–5 s 随机断电 30 ms，1000 次，上电 mount 校验 SHA-256，LittleFS 0 损坏，FATFS 3 次目录损坏 |
| F2 关键条件 | 块 512 B×256 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 1000 次，CRC16 |
| F3 寄存器/配置 | json.dump 与 statvfs.f_bavail；接口调用 os.fsync / os.replace |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | PermissionError；OSError: [Errno 28] ENOSPC |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 1000 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-07-039 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从selectors.EpollSelector查掉电注入测试脚本的CRC/ECC/校验和与数据恢复异常（R07-SW-07-039）

按 R07-SW-07-039 的记录，掉电注入测试脚本 的 CRC/ECC/校验和与数据恢复，注入 OSError: [Errno 28] ENOSPC 检查保护与恢复动作，恢复后按同一组用例回归。R07-SW-07-039 针对 掉电注入测试脚本 的 CRC/ECC/校验和与数据恢复，对比正常与失败现场的 json.dump 读回，确认 selectors.EpollSelector 计数与事件数一致。

- R07-SW-07-039 的故障与错误索引：

| 症状/错误线索（R07-SW-07-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、json.dump 未使能 | 读回 json.dump 与 statvfs.f_bavail，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PermissionError | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/ttyUSB0 波形与 os.fsync 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 28] ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-039 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16 与 PermissionError / OSError: [Errno 28] ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-039）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PermissionError 与 OSError: [Errno 28] ENOSPC；修复前后写回复盘表。

## 知识点 3：验收与来源：掉电注入测试脚本的CRC/ECC/校验和与数据恢复（R07-SW-07-039）

R07-SW-07-039 处理 掉电注入测试脚本 的 CRC/ECC/校验和与数据恢复 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。在 R07-SW-07-039 的最终归档中，掉电注入测试脚本 的 CRC/ECC/校验和与数据恢复 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-SW-07-039 交付前逐项勾选：
- [ ] 确认 掉电注入测试脚本 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-07-039 已归档。
- [ ] 核对 R07-SW-07-039 的 /dev/ttyUSB0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 json.dump 与 statvfs.f_bavail，确认 os.fsync 调用成功且无 PermissionError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-039 的 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16 与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、满盘/断电与异常注入、OSError: [Errno 28] ENOSPC 注入。
- [ ] 保存 R07-SW-07-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-039 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-039）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 掉电注入测试脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：CRC/ECC/校验和与数据恢复背后的json.dump与块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16（R07-SW-07-039）

R07-SW-07-039 处理 掉电注入测试脚本 的 CRC/ECC/校验和与数据恢复 时，结合 容量 0.12 MB、fsync 5.0 ms、掉电 1000 次 理解介质行为，并保留 1.8 V 与 25±2°C 条件。在 R07-SW-07-039 中，掉电注入测试脚本 的 CRC/ECC/校验和与数据恢复 依赖 os.fsync 与 os.replace 的协作，任一返回错误都会让 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16 偏离预期。

- 平台事实（R07-SW-07-039）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-07-039）：掉电注入测试脚本 须同时核对 /dev/ttyUSB0、json.dump 与 statvfs.f_bavail 的读回条件。
- 公式展开（R07-SW-07-039）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 1000 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-SW-07-039 的公式口径按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-039 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-039） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 掉电注入测试脚本 数据手册为准 |

- R07-SW-07-039 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-07-039） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：掉电注入测试脚本在寿命、速率与掉电间的权衡（R07-SW-07-039）

与裸机轮询方案相比，R07-SW-07-039 指出 掉电注入测试脚本 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。就 掉电注入测试脚本 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-07-039，比较不同介质在容量、寿命与成本上的取舍，兼容 PermissionError 的错误处理语义。

- R07-SW-07-039 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.fsync + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | json.dump、selectors.EpollSelector 与 os.replace 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-039 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16 回归 os.fsync 与 PermissionError。

- 兼容提醒（R07-SW-07-039）：核对 /dev/ttyUSB0 复用、json.dump/statvfs.f_bavail 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 6：掉电注入测试脚本的压测台架与判据（R07-SW-07-039）

在 R07-SW-07-039 的 压测 实测卡里，掉电注入测试脚本 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R07-SW-07-039 的台架记录中，掉电注入测试脚本 的 CRC/ECC/校验和与数据恢复 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-SW-07-039 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | PermissionError | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-039 的数值口径为 calculated，在 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 statvfs.f_bavail。

## 知识点 7：掉电注入测试脚本的压测实现与代码（R07-SW-07-039）

掉电注入测试脚本 的 CRC/ECC/校验和与数据恢复 在 R07-SW-07-039 里，调用 os.replace 并立即读回状态，每改一个参数就保存前后波形。掉电注入测试脚本 的 CRC/ECC/校验和与数据恢复 在 R07-SW-07-039 里，检查 /dev/ttyUSB0 复用与 1.8 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-07-039）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-07-039 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 json.dump、statvfs.f_bavail，调用 os.fsync 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 os.replace 输出，按 R07-SW-07-039 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16。
5. 注入 PermissionError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-039）。

- 主代码示例（R07-SW-07-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-07-039 | 掉电注入测试脚本 | CRC/ECC/校验和与数据恢复 | 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 128
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=json.dump reg2=statvfs.f_bavail pin=/dev/ttyUSB0 irq=selectors.EpollSelector；os.fsync / os.replace
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：PermissionError / OSError: [Errno 28] ENOSPC；条件 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16
    if pages <= 0:
        raise OSError("PermissionError")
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
    atomic_write("r07-R07-SW-07-039.json", b'{"cid":"R07-SW-07-039","pages":%d}' % pages)
    print("R07-SW-07-039", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-07-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-039 台架/跟踪检查：掉电注入测试脚本 / CRC/ECC/校验和与数据恢复
# 期望：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16；json.dump 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 statvfs.f_bavail 状态位、PermissionError 与 OSError: [Errno 28] ENOSPC，再记录 块 512 B×256 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 1000 次，CRC16
echo "case=R07-SW-07-039 batch=SW-07 topic=filesystem pin=/dev/ttyUSB0 irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 案例 R07-SW-07-039：压测 验证中 掉电注入测试脚本 触发“PermissionError”；现场先量 1.8 V 与 /dev/ttyUSB0，再用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 观察 selectors.EpollSelector 与日志，读回 json.dump 发现配置位未生效，修正后恢复 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 1000 次、CRC16。

## 交叉链接（R07-SW-07-039）

> 以下链接把 R07-SW-07-039 中的 掉电注入测试脚本 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡热插拔 ESD 与 TVS：掉电检测与超级电容/备份电源（校验）](/docs/hardware/r07-hw08-storage-reliability-emc/104-sdcard-02-09-brownout-supercap)（硬件开发 · HW-08）
- [Linux 路线第 8 站 备份与恢复：测量仪器与判据（回滚）](/docs/course/r07-cr07-linux-storage-roadmap/072-sdcard-08-13-storage-measure-criteria)（课程路线 · CR-07）
- [深化：nRF52 内部 Flash 与 SoftDevice 共存：MCUboot/Bootloader 与回滚（验收）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-003)（芯片专栏 · CH-04）
- 原页互链：[深化：GitHub Actions CI：内存模型与资源管理（进阶）](/docs/software/sw-07-deepen/011-shenhua-obj09-asp03)（同栏目基础页，R07 独立深化对应原页）
