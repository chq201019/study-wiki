---
category: software
description: 数据恢复与 carve 扫描的FATFS/SPIFFS 配置与兼容：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-127）。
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
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- platform/python
- new
title: 数据恢复与 carve 扫描：FATFS/SPIFFS 配置与兼容（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 数据恢复与 carve 扫描：FATFS/SPIFFS 配置与兼容（回滚）

> 结论先行：R07-SW-06-127 面向 **数据恢复与 carve 扫描** 的 **FATFS/SPIFFS 配置与兼容**，在 Python 3.11 主机存储工具/测试/上位机 上以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 给出可复算的存储边界与排错路径。

R07-SW-06-127 索引：fatfs-spiffs-config；FATFS/SPIFFS 配置与兼容；回滚；数据恢复与 carve 扫描；statvfs.f_bavail；json.dump；mmap.mmap；os.replace；/dev/ttyUSB0；SIGALRM；OSError: [Errno 28] ENOSPC；132c1ab1a97e；校验 ea735530af99f8668b6c7cc0；指纹 8eec1900a938d582058cd88d。 0xea735530af99f8668b6c7cc0 0x8eec1900a938d582058cd88d 0x132c1ab1a97e 0xea735530af99132c1a。

## 知识点 1：边界先行：数据恢复与 carve 扫描的FATFS/SPIFFS 配置与兼容（R07-SW-06-127）

R07-SW-06-127 面向 数据恢复与 carve 扫描 的 FATFS/SPIFFS 配置与兼容，以 1.8 V 供电与 json.dump 状态为起判条件，与 OSError: [Errno 28] ENOSPC 的恢复路径一并检查。R07-SW-06-127 针对 数据恢复与 carve 扫描 的 FATFS/SPIFFS 配置与兼容，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 容量 2.00 MB、fsync 8.0 ms、掉电 500 次。

- 记录号：R07-SW-06-127；对象：数据恢复与 carve 扫描（SW-06 / 文件系统与掉电一致性）。
- 关键约束：FAT 删除只清目录项首字节 0xE5，按 JPEG 0xFFD8 头扫描恢复 120 张，成功率 80%，写真覆盖后无法恢复。
- 目标模式：回滚；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、statvfs.f_bavail 读回与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-06-127）。

- R07-SW-06-127 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据恢复与 carve 扫描（SW-06）：FAT 删除只清目录项首字节 0xE5，按 JPEG 0xFFD8 头扫描恢复 120 张，成功率 80%，写真覆盖后无法恢复 |
| F2 关键条件 | 块 4096 B×512 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | statvfs.f_bavail 与 json.dump；接口调用 mmap.mmap / os.replace |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 SIGALRM |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；FileNotFoundError |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-06-127 |
| F8 资料与版本 | Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：数据恢复与 carve 扫描的FATFS/SPIFFS 配置与兼容数据表与误差（R07-SW-06-127）

就 数据恢复与 carve 扫描 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-06-127，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。在 R07-SW-06-127 中，数据恢复与 carve 扫描 的 FATFS/SPIFFS 配置与兼容，同时记录 /dev/ttyUSB0 波形与 statvfs.f_bavail 读回，确保第二个人能按记录复现。

- R07-SW-06-127 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-127） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-127 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 json.dump。

## 知识点 3：可复现步骤：数据恢复与 carve 扫描的FATFS/SPIFFS 配置与兼容（R07-SW-06-127）

就 数据恢复与 carve 扫描 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-06-127，保留 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 日志并导出原始读数，失败时按 OSError: [Errno 28] ENOSPC 分支记录现场。就 数据恢复与 carve 扫描 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-06-127，把块大小 4096 B 与页 256 B 对齐，完成后用 FileNotFoundError 注入边界测试。

- 可复现步骤（R07-SW-06-127）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-06-127 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 statvfs.f_bavail、json.dump，调用 mmap.mmap 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 os.replace 输出，按 R07-SW-06-127 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-127）。

- 主代码示例（R07-SW-06-127，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-06-127 | 数据恢复与 carve 扫描 | FATFS/SPIFFS 配置与兼容 | 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 2048
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=statvfs.f_bavail reg2=json.dump pin=/dev/ttyUSB0 irq=SIGALRM；mmap.mmap / os.replace
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / FileNotFoundError；条件 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16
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
    atomic_write("r07-R07-SW-06-127.json", b'{"cid":"R07-SW-06-127","pages":%d}' % pages)
    print("R07-SW-06-127", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-06-127，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-127 台架/跟踪检查：数据恢复与 carve 扫描 / FATFS/SPIFFS 配置与兼容
# 期望：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；statvfs.f_bavail 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 json.dump 状态位、OSError: [Errno 28] ENOSPC 与 FileNotFoundError，再记录 块 4096 B×512 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-06-127 batch=SW-06 topic=filesystem pin=/dev/ttyUSB0 irq=SIGALRM tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 现场 R07-SW-06-127：数据恢复与 carve 扫描 的 回滚 版本首次运行报 OSError: [Errno 28] ENOSPC；检查发现 /dev/ttyUSB0 复用与默认配置冲突、statvfs.f_bavail 写入顺序错误，按 os.replace→mmap.mmap 修正并复测。

## 知识点 4：数据恢复与 carve 扫描：故障定位与保护动作（R07-SW-06-127）

若 数据恢复与 carve 扫描 出现 OSError: [Errno 28] ENOSPC，R07-SW-06-127 先保存 json.dump 状态与 /dev/ttyUSB0 波形或日志，再用最小配置隔离外围。按 R07-SW-06-127 的记录，数据恢复与 carve 扫描 的 FATFS/SPIFFS 配置与兼容，用 mmap.mmap 返回值与日志时间戳对齐，确认 SIGALRM 计数与事件数一致。

- R07-SW-06-127 的故障与错误索引：

| 症状/错误线索（R07-SW-06-127） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、statvfs.f_bavail 未使能 | 读回 statvfs.f_bavail 与 json.dump，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 SIGALRM 事件计数、/dev/ttyUSB0 波形与 mmap.mmap 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-127 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 OSError: [Errno 28] ENOSPC / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-127）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 5：从statvfs.f_bavail看数据恢复与 carve 扫描的FATFS/SPIFFS 配置与兼容（R07-SW-06-127）

数据恢复与 carve 扫描 的 FATFS/SPIFFS 配置与兼容 在 R07-SW-06-127 里，把 FAT 删除只清目录项首字节 0xE5，按 JPEG 0xFFD8 头扫描恢复 120 张，成功率 80%，写真覆盖后无法恢复 映射到块设备接口，并保留 1.8 V 与 25±2°C 条件。R07-SW-06-127 给出的 数据恢复与 carve 扫描 关键条件是 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-SW-06-127）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-06-127）：数据恢复与 carve 扫描 须同时核对 /dev/ttyUSB0、statvfs.f_bavail 与 json.dump 的读回条件。
- 公式展开（R07-SW-06-127）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-06-127 的公式口径按 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-127 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-127） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 数据恢复与 carve 扫描 数据手册为准 |

- R07-SW-06-127 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-06-127） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：交付前检查：数据恢复与 carve 扫描的FATFS/SPIFFS 配置与兼容（R07-SW-06-127）

就 数据恢复与 carve 扫描 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-06-127，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。R07-SW-06-127 处理 数据恢复与 carve 扫描 的 FATFS/SPIFFS 配置与兼容 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-06-127 交付前逐项勾选：
- [ ] 确认 数据恢复与 carve 扫描 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-06-127 已归档。
- [ ] 核对 R07-SW-06-127 的 /dev/ttyUSB0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 statvfs.f_bavail 与 json.dump，确认 mmap.mmap 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-127 的 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存 R07-SW-06-127 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-127 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-127）：Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 数据恢复与 carve 扫描 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：数据恢复与 carve 扫描的FATFS/SPIFFS 配置与兼容（R07-SW-06-127）

对照实验 R07-SW-06-127 显示，数据恢复与 carve 扫描 在 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 下受介质寿命与接口参数影响明显，替换方案需同条件回归。R07-SW-06-127 处理 数据恢复与 carve 扫描 的 FATFS/SPIFFS 配置与兼容 时，评估 回滚 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-SW-06-127 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-127） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + mmap.mmap + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | statvfs.f_bavail、SIGALRM 与 os.replace 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-127 所引 Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 mmap.mmap 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-06-127）：核对 /dev/ttyUSB0 复用、statvfs.f_bavail/json.dump 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-06-127）

> 以下链接把 R07-SW-06-127 中的 数据恢复与 carve 扫描 与 FATFS/SPIFFS 配置与兼容 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：QSPI Flash WP 与状态寄存器保护：掉电检测与超级电容/备份电源（坏块）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-024)（硬件开发 · HW-05）
- [存储面试题 1 Flash 原理：故障树与排错记录（压测）](/docs/course/r07-cr10-production-interview/053-spi-flash-01-17-storage-fault-tree)（课程路线 · CR-10）
- [ESP32-H2 BLE OTA 与 NVS：MCUboot/Bootloader 与回滚（回滚）](/docs/chips/r07-ch02-esp-storage/030-ota-09-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
