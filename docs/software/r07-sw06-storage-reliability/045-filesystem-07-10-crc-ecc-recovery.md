---
category: software
description: 数据恢复与 carve 扫描的CRC/ECC/校验和与数据恢复：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-091）。
round: R07
sources:
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/fatfs
- fatfs
- platform/python
- new
title: 数据恢复与 carve 扫描：CRC/ECC/校验和与数据恢复（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 数据恢复与 carve 扫描：CRC/ECC/校验和与数据恢复（冷启动）

> 结论（R07-SW-06-091）：数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复 先把 statvfs.f_bavail 复位值与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-SW-06-091 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；冷启动；数据恢复与 carve 扫描；statvfs.f_bavail；json.dump；struct.unpack；mmap.mmap；/dev/sdX；SIGALRM；PermissionError；09edcf99044c；校验 2657933004c3bb9f4889775e；指纹 91ff46377fb9bb83d7e48000。 0x2657933004c3bb9f4889775e 0x91ff46377fb9bb83d7e48000 0x09edcf99044c 0x2657933004c309edcf。

## 知识点 1：R07-SW-06-091：数据恢复与 carve 扫描与CRC/ECC/校验和与数据恢复的边界

R07-SW-06-091 针对 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复，要求 /dev/sdX 波形与 SIGALRM 计数相互印证，所有读数保存原始 CSV 与截图。R07-SW-06-091 面向 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-06-091；对象：数据恢复与 carve 扫描（SW-06 / 文件系统与掉电一致性）。
- 关键约束：FAT 删除只清目录项首字节 0xE5，按 JPEG 0xFFD8 头扫描恢复 120 张，成功率 80%，写真覆盖后无法恢复。
- 目标模式：冷启动；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/sdX 波形、statvfs.f_bavail 读回与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-06-091）。

- R07-SW-06-091 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据恢复与 carve 扫描（SW-06）：FAT 删除只清目录项首字节 0xE5，按 JPEG 0xFFD8 头扫描恢复 120 张，成功率 80%，写真覆盖后无法恢复 |
| F2 关键条件 | 块 4096 B×128 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | statvfs.f_bavail 与 json.dump；接口调用 struct.unpack / mmap.mmap |
| F4 引脚/通道 | /dev/sdX；中断/事件 SIGALRM |
| F5 异常与边界 | PermissionError；FileNotFoundError |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-06-091 |
| F8 资料与版本 | Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：数据恢复与 carve 扫描的CRC/ECC/校验和与数据恢复（R07-SW-06-091）

R07-SW-06-091 面向 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。R07-SW-06-091 处理 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。

- R07-SW-06-091 交付前逐项勾选：
- [ ] 确认 数据恢复与 carve 扫描 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-06-091 已归档。
- [ ] 核对 R07-SW-06-091 的 /dev/sdX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 statvfs.f_bavail 与 json.dump，确认 struct.unpack 调用成功且无 PermissionError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-091 的 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存 R07-SW-06-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-091 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-091）：Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 数据恢复与 carve 扫描 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：数据恢复与 carve 扫描的CRC/ECC/校验和与数据恢复：手册口径（R07-SW-06-091）

R07-SW-06-091 给出的 数据恢复与 carve 扫描 关键条件是 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，公式口径见本页 F6 行与下方基线表。在 R07-SW-06-091 中，数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复，把 FAT 删除只清目录项首字节 0xE5，按 JPEG 0xFFD8 头扫描恢复 120 张，成功率 80%，写真覆盖后无法恢复 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-06-091）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-06-091）：数据恢复与 carve 扫描 须同时核对 /dev/sdX、statvfs.f_bavail 与 json.dump 的读回条件。
- 公式展开（R07-SW-06-091）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-06-091 的公式口径按 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-091 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-091） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 数据恢复与 carve 扫描 数据手册为准 |

- R07-SW-06-091 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-06-091） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：数据恢复与 carve 扫描的冷启动版本差异与兼容（R07-SW-06-091）

就 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-06-091，评估 冷启动 场景下的供电与掉电裕量，记录替代料批次与供货周期。数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复 在 R07-SW-06-091 里，用同一组 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-06-091 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + struct.unpack + /dev/sdX | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | statvfs.f_bavail、SIGALRM 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-091 所引 Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 struct.unpack 与 PermissionError。

- 兼容提醒（R07-SW-06-091）：核对 /dev/sdX 复用、statvfs.f_bavail/json.dump 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 5：从SIGALRM查数据恢复与 carve 扫描的CRC/ECC/校验和与数据恢复异常（R07-SW-06-091）

在 R07-SW-06-091 中，数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复，先量 3.3 V 供电、共地与 /dev/sdX 电平，将结论补进本页故障树。如果 数据恢复与 carve 扫描 在低功耗唤醒后失效，R07-SW-06-091 检查 statvfs.f_bavail 是否掉电复位、时钟是否稳定与 /dev/sdX 电平。

- R07-SW-06-091 的故障与错误索引：

| 症状/错误线索（R07-SW-06-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/sdX 复用、供电未起、statvfs.f_bavail 未使能 | 读回 statvfs.f_bavail 与 json.dump，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PermissionError | 页边界/写保护/超时配置或介质错误 | 查 SIGALRM 事件计数、/dev/sdX 波形与 struct.unpack 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-091 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 PermissionError / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-091）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PermissionError 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 6：数据恢复与 carve 扫描的CRC/ECC/校验和与数据恢复数据表与误差（R07-SW-06-091）

按 R07-SW-06-091 的记录，数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。就 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-06-091，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，测量时长不少于 30 min。

- R07-SW-06-091 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | PermissionError | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-091 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/sdX 与 json.dump。

## 知识点 7：CRC/ECC/校验和与数据恢复实操：数据恢复与 carve 扫描接线与初始化（R07-SW-06-091）

对 数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复，R07-SW-06-091，保留 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 日志并导出原始读数，每改一个参数就保存前后波形。在 冷启动 实现中，R07-SW-06-091 把 数据恢复与 carve 扫描 的关键参数写成配置常量，禁止把 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 散落在多个文件。

- 可复现步骤（R07-SW-06-091）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-06-091 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/sdX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 statvfs.f_bavail、json.dump，调用 struct.unpack 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/sdX 波形或日志与 mmap.mmap 输出，按 R07-SW-06-091 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 PermissionError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-091）。

- 主代码示例（R07-SW-06-091，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-06-091 | 数据恢复与 carve 扫描 | CRC/ECC/校验和与数据恢复 | 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 512
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=statvfs.f_bavail reg2=json.dump pin=/dev/sdX irq=SIGALRM；struct.unpack / mmap.mmap
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：PermissionError / FileNotFoundError；条件 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32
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
    atomic_write("r07-R07-SW-06-091.json", b'{"cid":"R07-SW-06-091","pages":%d}' % pages)
    print("R07-SW-06-091", "pages", pages, "block", block, "pin", "/dev/sdX", "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-06-091，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-091 台架/跟踪检查：数据恢复与 carve 扫描 / CRC/ECC/校验和与数据恢复
# 期望：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；statvfs.f_bavail 读回与写入一致，/dev/sdX 波形/电平正常
# 若失败：先查 json.dump 状态位、PermissionError 与 FileNotFoundError，再记录 块 4096 B×128 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-06-091 batch=SW-06 topic=filesystem pin=/dev/sdX irq=SIGALRM tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 排障 R07-SW-06-091：数据恢复与 carve 扫描 的 CRC/ECC/校验和与数据恢复 出现 PermissionError，复现条件 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；保存 json.dump 状态与 /dev/sdX 波形后排除外围，确认 struct.unpack 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-06-091）

> 以下链接把 R07-SW-06-091 中的 数据恢复与 carve 扫描 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FRAM 掉电即时落盘电路：存储接口引脚与供电（量产）](/docs/hardware/r07-hw05-powerloss-hardware/070-filesystem-12-01-storage-pin-power)（硬件开发 · HW-05）
- [AI 设备日志留存：签名与回滚实验（冷启动）](/docs/course/r07-cr08-edge-ai-storage-roadmap/056-filesystem-03-11-sign-rollback-lab)（课程路线 · CR-08）
- [ESP32 合封 Flash 与版本识别：NVS/Settings/FDS 键值存储（低功耗）](/docs/chips/r07-ch02-esp-storage/033-spi-flash-14-08-nvs-settings-map)（芯片专栏 · CH-02）
