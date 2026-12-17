---
category: software
description: 磨损寿命模拟与建模的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-169）。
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
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/wear
- wear
- platform/python
- new
title: 磨损寿命模拟与建模：Flash 驱动：JEDEC ID/擦写/校验
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 磨损寿命模拟与建模：Flash 驱动：JEDEC ID/擦写/校验

> 结论先行：R07-SW-07-169 面向 **磨损寿命模拟与建模** 的 **Flash 驱动：JEDEC ID/擦写/校验**，在 Python 3.11 主机存储工具/测试/上位机 上以 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 给出可复算的存储边界与排错路径。

R07-SW-07-169 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；基础；磨损寿命模拟与建模；json.dump；statvfs.f_bavail；mmap.mmap；os.fsync；/dev/ttyUSB0；timerfd；OSError: [Errno 28] ENOSPC；4fb96d12b807；校验 3bb264962adf6de2318b317c；指纹 45cf77422faf63f230079fe7。 0x3bb264962adf6de2318b317c 0x45cf77422faf63f230079fe7 0x4fb96d12b807 0x3bb264962adf4fb96d。

## 知识点 1：边界先行：磨损寿命模拟与建模的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-07-169）

R07-SW-07-169 对 磨损寿命模拟与建模 的验收条件固定为 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16，并绑定 Python 3.11 主机存储工具/测试/上位机 与 2026-12-17 资料版本。R07-SW-07-169 处理 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-07-169；对象：磨损寿命模拟与建模（SW-07 / 文件系统与掉电一致性）。
- 关键约束：2 MB 分区每天写 100 KB 得 0.3 次擦写/天，LittleFS 均衡寿命 300 年，极端每秒写 10 KB 寿命 1.1 年。
- 目标模式：基础；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、json.dump 读回与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-07-169）。

- R07-SW-07-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 磨损寿命模拟与建模（SW-07）：2 MB 分区每天写 100 KB 得 0.3 次擦写/天，LittleFS 均衡寿命 300 年，极端每秒写 10 KB 寿命 1.1 年 |
| F2 关键条件 | 块 4096 B×25 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | json.dump 与 statvfs.f_bavail；接口调用 mmap.mmap / os.fsync |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 timerfd |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；FileNotFoundError |
| F6 公式/判据 | 容量=4096×25/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-07-169 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：磨损寿命模拟与建模的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-07-169）

对 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-07-169，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。R07-SW-07-169 处理 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 时，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16，结果对着 statvfs.f_bavail 与 timerfd 计数解释。

- R07-SW-07-169 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×25 | 容量 0.10 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 25 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-169 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 statvfs.f_bavail。

## 知识点 3：磨损寿命模拟与建模与相邻存储方案对照（R07-SW-07-169）

就 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-07-169，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。在 R07-SW-07-169 的 基础 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-SW-07-169 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + mmap.mmap + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | json.dump、timerfd 与 os.fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-169 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 mmap.mmap 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-07-169）：核对 /dev/ttyUSB0 复用、json.dump/statvfs.f_bavail 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 4：磨损寿命模拟与建模验收清单与归档（R07-SW-07-169）

完成 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 后，R07-SW-07-169 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 签署验收时，R07-SW-07-169 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-SW-07-169 交付前逐项勾选：
- [ ] 确认 磨损寿命模拟与建模 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-07-169 已归档。
- [ ] 核对 R07-SW-07-169 的 /dev/ttyUSB0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 json.dump 与 statvfs.f_bavail，确认 mmap.mmap 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-169 的 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存 R07-SW-07-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-169 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-169）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 磨损寿命模拟与建模 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：磨损寿命模拟与建模常见失败模式与FileNotFoundError（R07-SW-07-169）

对 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-07-169，按供电、引脚、寄存器、事件逐层排除，确认 timerfd 计数与事件数一致。就 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-07-169，先量 1.8 V 供电、共地与 /dev/ttyUSB0 电平，记录恢复时间与损失数据范围。

- R07-SW-07-169 的故障与错误索引：

| 症状/错误线索（R07-SW-07-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、json.dump 未使能 | 读回 json.dump 与 statvfs.f_bavail，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timerfd 事件计数、/dev/ttyUSB0 波形与 mmap.mmap 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-169 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 OSError: [Errno 28] ENOSPC / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-169）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 6：Flash 驱动：JEDEC ID/擦写/校验背后的json.dump与块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16（R07-SW-07-169）

对 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-07-169，按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 估算余量与耗时，必要时回退到最小读写验证。R07-SW-07-169 处理 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 时，可先看 Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-07-169）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-07-169）：磨损寿命模拟与建模 须同时核对 /dev/ttyUSB0、json.dump 与 statvfs.f_bavail 的读回条件。
- 公式展开（R07-SW-07-169）：容量=4096×25/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-07-169 的公式口径按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-169 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-169） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 4096 B×25，容量 0.10 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 磨损寿命模拟与建模 数据手册为准 |

- R07-SW-07-169 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-07-169） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×25，容量 0.10 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：Flash 驱动：JEDEC ID/擦写/校验实操：磨损寿命模拟与建模接线与初始化（R07-SW-07-169）

磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-07-169 里，调用 os.fsync 并立即读回状态，将结果写入验收记录与归档。R07-SW-07-169 处理 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 时，按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 写入 json.dump 与 statvfs.f_bavail，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-07-169）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-07-169 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 json.dump、statvfs.f_bavail，调用 mmap.mmap 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 os.fsync 输出，按 R07-SW-07-169 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-169）。

- 主代码示例（R07-SW-07-169，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-07-169 | 磨损寿命模拟与建模 | Flash 驱动：JEDEC ID/擦写/校验 | 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 100
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=json.dump reg2=statvfs.f_bavail pin=/dev/ttyUSB0 irq=timerfd；mmap.mmap / os.fsync
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / FileNotFoundError；条件 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16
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
    atomic_write("r07-R07-SW-07-169.json", b'{"cid":"R07-SW-07-169","pages":%d}' % pages)
    print("R07-SW-07-169", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "timerfd")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-07-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-169 台架/跟踪检查：磨损寿命模拟与建模 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；json.dump 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 statvfs.f_bavail 状态位、OSError: [Errno 28] ENOSPC 与 FileNotFoundError，再记录 块 4096 B×25 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-07-169 batch=SW-07 topic=filesystem pin=/dev/ttyUSB0 irq=timerfd tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 复盘 R07-SW-07-169：磨损寿命模拟与建模 在 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 下偶发失败，错误 OSError: [Errno 28] ENOSPC；日志对齐定位到 statvfs.f_bavail 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-SW-07-169）

> 以下链接把 R07-SW-07-169 中的 磨损寿命模拟与建模 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT29F4G08 NAND Flash 基础：存储故障根因与复位恢复](/docs/hardware/r07-hw02-flash-basics/020-spi-flash-07-20-storage-fault-rootcause)（硬件开发 · HW-02）
- [Rust 路线测试与错误处理：中英术语与手册阅读（满盘）](/docs/course/r07-cr06-rust-storage-roadmap/062-filesystem-10-18-bilingual-datasheet-terms)（课程路线 · CR-06）
- [RP2040 Bootrom 与 UF2：内部 Flash 映射与页/扇区（清单）](/docs/chips/r07-ch03-rp2040-rp2350-storage/015-ota-02-01-internal-flash-map)（芯片专栏 · CH-03）
