---
category: software
description: pyserial 读取设备日志到文件的二进制格式与序列化落盘：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-108）。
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
- platform/python
- new
title: pyserial 读取设备日志到文件：二进制格式与序列化落盘（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# pyserial 读取设备日志到文件：二进制格式与序列化落盘（长稳）

> 本页要点（R07-SW-01-108）：pyserial 读取设备日志到文件 在 长稳 场景下执行 二进制格式与序列化落盘，核心判据是 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32，读数绑定 calculated 口径。

R07-SW-01-108 索引：binary-format-persist；二进制格式与序列化落盘；长稳；pyserial 读取设备日志到文件；json.dump；os.fsync；os.fsync；os.replace；/dev/ttyUSB0；SIGALRM；FileNotFoundError；82add539ed79；校验 1f401feca393d1c60e20ce6b；指纹 90d081f2b1d2772e50d00065。 0x1f401feca393d1c60e20ce6b 0x90d081f2b1d2772e50d00065 0x82add539ed79 0x1f401feca39382add5。

## 知识点 1：pyserial 读取设备日志到文件 · 二进制格式与序列化落盘：长稳结论与边界（R07-SW-01-108）

就 pyserial 读取设备日志到文件 的 二进制格式与序列化落盘 而言，R07-SW-01-108，把 pyserial 读取设备日志到文件 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。R07-SW-01-108 面向 pyserial 读取设备日志到文件 的 二进制格式与序列化落盘，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-01-108；对象：pyserial 读取设备日志到文件（SW-01 / 文件系统与掉电一致性）。
- 关键约束：serial.Serial 115200 8N1 超时 0.1 s，按行解码 UTF-8，写入带时间戳日志，断线重连 2 s，单文件滚动 10 MB。
- 目标模式：长稳；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、json.dump 读回与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-01-108）。

- R07-SW-01-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | pyserial 读取设备日志到文件（SW-01）：serial.Serial 115200 8N1 超时 0.1 s，按行解码 UTF-8，写入带时间戳日志，断线重连 2 s，单文件滚动 10 MB |
| F2 关键条件 | 块 4096 B×256 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | json.dump 与 os.fsync；接口调用 os.fsync / os.replace |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 SIGALRM |
| F5 异常与边界 | FileNotFoundError；PermissionError |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-01-108 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：pyserial 读取设备日志到文件跨平台对照与选型（R07-SW-01-108）

就 pyserial 读取设备日志到文件 的 二进制格式与序列化落盘 而言，R07-SW-01-108，评估 长稳 场景下的供电与掉电裕量，避免只凭典型值做选型结论。R07-SW-01-108 针对 pyserial 读取设备日志到文件 的 二进制格式与序列化落盘，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-SW-01-108 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.fsync + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | json.dump、SIGALRM 与 os.replace 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-108 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 os.fsync 与 FileNotFoundError。

- 兼容提醒（R07-SW-01-108）：核对 /dev/ttyUSB0 复用、json.dump/os.fsync 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：pyserial 读取设备日志到文件的二进制格式与序列化落盘（R07-SW-01-108）

pyserial 读取设备日志到文件 的 二进制格式与序列化落盘 在 R07-SW-01-108 里，把超时设为 100 ms 并检查返回值，确认 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与预期一致。按 R07-SW-01-108 的记录，pyserial 读取设备日志到文件 的 二进制格式与序列化落盘，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-01-108）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-01-108 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 json.dump、os.fsync，调用 os.fsync 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 os.replace 输出，按 R07-SW-01-108 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 FileNotFoundError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-108）。

- 主代码示例（R07-SW-01-108，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-01-108 | pyserial 读取设备日志到文件 | 二进制格式与序列化落盘 | 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 1024
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=json.dump reg2=os.fsync pin=/dev/ttyUSB0 irq=SIGALRM；os.fsync / os.replace
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：FileNotFoundError / PermissionError；条件 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32
    if pages <= 0:
        raise OSError("FileNotFoundError")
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
    atomic_write("r07-R07-SW-01-108.json", b'{"cid":"R07-SW-01-108","pages":%d}' % pages)
    print("R07-SW-01-108", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-01-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-108 台架/跟踪检查：pyserial 读取设备日志到文件 / 二进制格式与序列化落盘
# 期望：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；json.dump 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 os.fsync 状态位、FileNotFoundError 与 PermissionError，再记录 块 4096 B×256 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-01-108 batch=SW-01 topic=filesystem pin=/dev/ttyUSB0 irq=SIGALRM tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 案例 R07-SW-01-108：长稳 验证中 pyserial 读取设备日志到文件 触发“FileNotFoundError”；现场先量 3.3 V 与 /dev/ttyUSB0，再用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 观察 SIGALRM 与日志，读回 json.dump 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。

## 知识点 4：排错路径：二进制格式与序列化落盘与os.fsync（R07-SW-01-108）

对 pyserial 读取设备日志到文件 的偶发失败，R07-SW-01-108 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。处理 pyserial 读取设备日志到文件 的 二进制格式与序列化落盘 故障时，R07-SW-01-108 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-SW-01-108 的故障与错误索引：

| 症状/错误线索（R07-SW-01-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、json.dump 未使能 | 读回 json.dump 与 os.fsync，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FileNotFoundError | 页边界/写保护/超时配置或介质错误 | 查 SIGALRM 事件计数、/dev/ttyUSB0 波形与 os.fsync 返回值 | 修正配置、擦除对齐或超时 |
| PermissionError | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-108 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 FileNotFoundError / PermissionError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-108）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FileNotFoundError 与 PermissionError；修复前后写回复盘表。

## 知识点 5：验收与来源：pyserial 读取设备日志到文件的二进制格式与序列化落盘（R07-SW-01-108）

R07-SW-01-108 处理 pyserial 读取设备日志到文件 的 二进制格式与序列化落盘 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。维护建议（R07-SW-01-108）：为 pyserial 读取设备日志到文件 的 二进制格式与序列化落盘 建立月度回归，覆盖 FileNotFoundError、PermissionError 与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 三类回归项。

- R07-SW-01-108 交付前逐项勾选：
- [ ] 确认 pyserial 读取设备日志到文件 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-01-108 已归档。
- [ ] 核对 R07-SW-01-108 的 /dev/ttyUSB0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 json.dump 与 os.fsync，确认 os.fsync 调用成功且无 FileNotFoundError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-108 的 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PermissionError 注入。
- [ ] 保存 R07-SW-01-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-108 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-108）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 pyserial 读取设备日志到文件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：二进制格式与序列化落盘如何作用于pyserial 读取设备日志到文件（R07-SW-01-108）

就 pyserial 读取设备日志到文件 的 二进制格式与序列化落盘 而言，R07-SW-01-108，把 os.fsync 与 os.replace 的调用顺序画成时序，再谈上层文件系统或升级策略。就 pyserial 读取设备日志到文件 的 二进制格式与序列化落盘 而言，R07-SW-01-108，可先看 pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-SW-01-108）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-01-108）：pyserial 读取设备日志到文件 须同时核对 /dev/ttyUSB0、json.dump 与 os.fsync 的读回条件。
- 公式展开（R07-SW-01-108）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-01-108 的公式口径按 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-108 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-108） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 pyserial 读取设备日志到文件 数据手册为准 |

- R07-SW-01-108 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-01-108） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：pyserial 读取设备日志到文件的长稳台架与判据（R07-SW-01-108）

R07-SW-01-108 处理 pyserial 读取设备日志到文件 的 二进制格式与序列化落盘 时，对 pyserial 读取设备日志到文件 做空载与带载 A/B 对照，所有文件名包含记录号与日期。在 R07-SW-01-108 中，pyserial 读取设备日志到文件 的 二进制格式与序列化落盘 读数同时导出 CSV 与截图，文件名包含记录号、日期与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。

- R07-SW-01-108 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FileNotFoundError | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-108 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 os.fsync。

## 交叉链接（R07-SW-01-108）

> 以下链接把 R07-SW-01-108 中的 pyserial 读取设备日志到文件 与 二进制格式与序列化落盘 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：双 Bank 启动 BOOT 引脚冲突：双分区/双 Bank 启动引脚与 BOOT（低功耗）](/docs/hardware/r07-hw-10-deepen/r07-deepen-hw-10-006)（硬件开发 · HW-10）
- [深化：l1 硬件级存储专题：项目里程碑与作品（满盘）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-102)（课程路线 · CR-01）
- [STM32H5 Flash 与 OBK 安全：安全启动/eFuse/签名校验（对照）](/docs/chips/r07-ch01-stm32-storage/010-ota-06-10-secureboot-efuse-map)（芯片专栏 · CH-01）
