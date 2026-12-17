---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/stl-algorithms-03.mdx
deepened_in: 第2层R07
description: 文件系统空间与 ENOSPC 处理的FATFS/SPIFFS 配置与兼容：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-031）。
round: R07
sources:
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- platform/python
- extra_deepen
title: 深化：文件系统空间与 ENOSPC 处理：FATFS/SPIFFS 配置与兼容（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：文件系统空间与 ENOSPC 处理：FATFS/SPIFFS 配置与兼容（低功耗）

> 工程提醒：R07-SW-04-031 要求同时留存固件/SDK 版本、块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 设置与 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 的测量证据。

R07-SW-04-031 索引：fatfs-spiffs-config；FATFS/SPIFFS 配置与兼容；低功耗；文件系统空间与 ENOSPC 处理；os.O_DIRECT；statvfs.f_bavail；struct.unpack；os.fsync；/dev/sdX；selectors.EpollSelector；PermissionError；b66d95af4965；校验 478299f552be17f1f84ee455；指纹 9fed2417a8c22a15ac8ca08f。 0x478299f552be17f1f84ee455 0x9fed2417a8c22a15ac8ca08f 0xb66d95af4965 0x478299f552beb66d95。

## 知识点 1：FATFS/SPIFFS 配置与兼容落点：文件系统空间与 ENOSPC 处理判定口径（R07-SW-04-031）

R07-SW-04-031 面向 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容，要求 /dev/sdX 波形与 selectors.EpollSelector 计数相互印证，任一层不吻合就回到故障树。在 R07-SW-04-031 中，文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容 被量化为 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16，并按 calculated 口径分开记录。

- 记录号：R07-SW-04-031；对象：文件系统空间与 ENOSPC 处理（SW-04 / 文件系统与掉电一致性）。
- 关键约束：statvfs 查 f_bavail 块数，预留 10% 给系统，写前估算 1.2 倍，返回 ENOSPC 前删最旧日志，避免目录项写一半。
- 目标模式：低功耗；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/sdX 波形、os.O_DIRECT 读回与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-04-031）。

- R07-SW-04-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 文件系统空间与 ENOSPC 处理（SW-04）：statvfs 查 f_bavail 块数，预留 10% 给系统，写前估算 1.2 倍，返回 ENOSPC 前删最旧日志，避免目录项写一半 |
| F2 关键条件 | 块 4096 B×512 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | os.O_DIRECT 与 statvfs.f_bavail；接口调用 struct.unpack / os.fsync |
| F4 引脚/通道 | /dev/sdX；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | PermissionError；OSError: [Errno 28] ENOSPC |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-04-031 |
| F8 资料与版本 | Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：FATFS/SPIFFS 配置与兼容与statvfs.f_bavail（R07-SW-04-031）

文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容 在 R07-SW-04-031 里，注入 OSError: [Errno 28] ENOSPC 检查保护与恢复动作，恢复后按同一组用例回归。就 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-04-031，用 struct.unpack 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-SW-04-031 的故障与错误索引：

| 症状/错误线索（R07-SW-04-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/sdX 复用、供电未起、os.O_DIRECT 未使能 | 读回 os.O_DIRECT 与 statvfs.f_bavail，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PermissionError | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/sdX 波形与 struct.unpack 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 28] ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-031 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 PermissionError / OSError: [Errno 28] ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-031）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PermissionError 与 OSError: [Errno 28] ENOSPC；修复前后写回复盘表。

## 知识点 3：文件系统空间与 ENOSPC 处理与相邻存储方案对照（R07-SW-04-031）

在 R07-SW-04-031 中比较 文件系统空间与 ENOSPC 处理 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。R07-SW-04-031 处理 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容 时，对齐两端的块大小、擦除粒度与启动模式，兼容 PermissionError 的错误处理语义。

- R07-SW-04-031 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + struct.unpack + /dev/sdX | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.O_DIRECT、selectors.EpollSelector 与 os.fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-031 所引 Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 struct.unpack 与 PermissionError。

- 兼容提醒（R07-SW-04-031）：核对 /dev/sdX 复用、os.O_DIRECT/statvfs.f_bavail 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 4：文件系统空间与 ENOSPC 处理的FATFS/SPIFFS 配置与兼容归档与下一步（R07-SW-04-031）

R07-SW-04-031 面向 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。R07-SW-04-031 面向 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-SW-04-031 交付前逐项勾选：
- [ ] 确认 文件系统空间与 ENOSPC 处理 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-04-031 已归档。
- [ ] 核对 R07-SW-04-031 的 /dev/sdX 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 os.O_DIRECT 与 statvfs.f_bavail，确认 struct.unpack 调用成功且无 PermissionError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-031 的 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、OSError: [Errno 28] ENOSPC 注入。
- [ ] 保存 R07-SW-04-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-031）：Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 文件系统空间与 ENOSPC 处理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：文件系统空间与 ENOSPC 处理的FATFS/SPIFFS 配置与兼容：手册口径（R07-SW-04-031）

理解 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容 可先画时序（R07-SW-04-031）：struct.unpack 触发→/dev/sdX 变化→selectors.EpollSelector 置位→os.fsync 处理并回读 os.O_DIRECT。就 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-04-031，可先看 Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-SW-04-031）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-04-031）：文件系统空间与 ENOSPC 处理 须同时核对 /dev/sdX、os.O_DIRECT 与 statvfs.f_bavail 的读回条件。
- 公式展开（R07-SW-04-031）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-04-031 的公式口径按 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-031 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-031） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 文件系统空间与 ENOSPC 处理 数据手册为准 |

- R07-SW-04-031 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-04-031） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：逻辑分析仪/示波器下的文件系统空间与 ENOSPC 处理（R07-SW-04-031）

R07-SW-04-031 针对 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容 在 R07-SW-04-031 里，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16，结果对着 statvfs.f_bavail 与 selectors.EpollSelector 计数解释。

- R07-SW-04-031 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | PermissionError | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-031 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/sdX 与 statvfs.f_bavail。

## 知识点 7：文件系统空间与 ENOSPC 处理的低功耗实现与代码（R07-SW-04-031）

R07-SW-04-031 针对 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容，按 低功耗 模式组织配置与校验步骤，完成后用 OSError: [Errno 28] ENOSPC 注入边界测试。R07-SW-04-031 面向 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容，检查 /dev/sdX 复用与 1.8 V 供电后接入介质，确认 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与预期一致。

- 可复现步骤（R07-SW-04-031）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-04-031 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/sdX 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.O_DIRECT、statvfs.f_bavail，调用 struct.unpack 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/sdX 波形或日志与 os.fsync 输出，按 R07-SW-04-031 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 PermissionError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-031）。

- 主代码示例（R07-SW-04-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-04-031 | 文件系统空间与 ENOSPC 处理 | FATFS/SPIFFS 配置与兼容 | 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 2048
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=os.O_DIRECT reg2=statvfs.f_bavail pin=/dev/sdX irq=selectors.EpollSelector；struct.unpack / os.fsync
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：PermissionError / OSError: [Errno 28] ENOSPC；条件 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16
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
    atomic_write("r07-R07-SW-04-031.json", b'{"cid":"R07-SW-04-031","pages":%d}' % pages)
    print("R07-SW-04-031", "pages", pages, "block", block, "pin", "/dev/sdX", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-04-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-031 台架/跟踪检查：文件系统空间与 ENOSPC 处理 / FATFS/SPIFFS 配置与兼容
# 期望：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；os.O_DIRECT 读回与写入一致，/dev/sdX 波形/电平正常
# 若失败：先查 statvfs.f_bavail 状态位、PermissionError 与 OSError: [Errno 28] ENOSPC，再记录 块 4096 B×512 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-04-031 batch=SW-04 topic=filesystem pin=/dev/sdX irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 案例 R07-SW-04-031：低功耗 验证中 文件系统空间与 ENOSPC 处理 触发“PermissionError”；现场先量 1.8 V 与 /dev/sdX，再用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 观察 selectors.EpollSelector 与日志，读回 os.O_DIRECT 发现配置位未生效，修正后恢复 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。

## 交叉链接（R07-SW-04-031）

> 以下链接把 R07-SW-04-031 中的 文件系统空间与 ENOSPC 处理 与 FATFS/SPIFFS 配置与兼容 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK QSPI 与外部存储：存储故障根因与复位恢复（加密）](/docs/hardware/r07-hw01-storage-board-intro/063-spi-flash-07-20-storage-fault-rootcause)（硬件开发 · HW-01）
- [Linux 路线调试与验收：原子写与掉电实验（长稳）](/docs/course/r07-cr07-linux-storage-roadmap/059-filesystem-12-08-atomic-powerloss-lab)（课程路线 · CR-07）
- [深化：STM32 存储实测基线与验收：QSPI 内存映射与 XIP（对照）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-025)（芯片专栏 · CH-01）
- 原页互链：[03 std::function：灵活但有代价](/docs/software/cpp/stl-algorithms-03)（同栏目基础页，R07 独立深化对应原页）
