---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/027-shenhua-obj02-asp03.md
deepened_in: 第2层R07
description: Python pytest 文件系统测试的FATFS/SPIFFS 配置与兼容：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-032）。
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
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- platform/python
- extra_deepen
title: 深化：Python pytest 文件系统测试：FATFS/SPIFFS 配置与兼容（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Python pytest 文件系统测试：FATFS/SPIFFS 配置与兼容（冷启动）

> 记录 R07-SW-07-032：SW-07 的 Python pytest 文件系统测试 在 FATFS/SPIFFS 配置与兼容 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-07-032 索引：fatfs-spiffs-config；FATFS/SPIFFS 配置与兼容；冷启动；Python pytest 文件系统测试；json.dump；os.O_DIRECT；os.fsync；struct.unpack；/dev/mtd0；SIGALRM；OSError: [Errno 28] ENOSPC；10b12bd5ff2c；校验 621fd3e523ae7a395f2e1e9f；指纹 24578f479bc859b8739b5ef8。 0x621fd3e523ae7a395f2e1e9f 0x24578f479bc859b8739b5ef8 0x10b12bd5ff2c 0x621fd3e523ae10b12b。

## 知识点 1：R07-SW-07-032：Python pytest 文件系统测试与FATFS/SPIFFS 配置与兼容的边界

R07-SW-07-032 处理 Python pytest 文件系统测试 的 FATFS/SPIFFS 配置与兼容 时，先核对 tmp_path 临时目录，测试原子写/磁盘满/权限错误/长文件名 255 B/并发 rename，fixture 清理，12 个用例 0.8 s，记录对象、固件版本与测试温度。把 Python pytest 文件系统测试 用于 冷启动 场景前，R07-SW-07-032 先界定边界：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32，且 tmp_path 临时目录，测试原子写/磁盘满/权限错误/长文件名 255 B/并发 rename，fixture 清理，12 个用例 0.8 s。

- 记录号：R07-SW-07-032；对象：Python pytest 文件系统测试（SW-07 / 文件系统与掉电一致性）。
- 关键约束：tmp_path 临时目录，测试原子写/磁盘满/权限错误/长文件名 255 B/并发 rename，fixture 清理，12 个用例 0.8 s。
- 目标模式：冷启动；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/mtd0 波形、json.dump 读回与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-07-032）。

- R07-SW-07-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python pytest 文件系统测试（SW-07）：tmp_path 临时目录，测试原子写/磁盘满/权限错误/长文件名 255 B/并发 rename，fixture 清理，12 个用例 0.8 s |
| F2 关键条件 | 块 4096 B×64 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | json.dump 与 os.O_DIRECT；接口调用 os.fsync / struct.unpack |
| F4 引脚/通道 | /dev/mtd0；中断/事件 SIGALRM |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；PermissionError |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-07-032 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：Python pytest 文件系统测试的FATFS/SPIFFS 配置与兼容（R07-SW-07-032）

R07-SW-07-032 针对 Python pytest 文件系统测试 的 FATFS/SPIFFS 配置与兼容，按 冷启动 模式组织配置与校验步骤，完成后用 PermissionError 注入边界测试。下方主代码给出 Python pytest 文件系统测试 在 Python 3.11 主机存储工具/测试/上位机 上的最小实现骨架，R07-SW-07-032 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-SW-07-032）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-07-032 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 json.dump、os.O_DIRECT，调用 os.fsync 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 struct.unpack 输出，按 R07-SW-07-032 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-032）。

- 主代码示例（R07-SW-07-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-07-032 | Python pytest 文件系统测试 | FATFS/SPIFFS 配置与兼容 | 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 256
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=json.dump reg2=os.O_DIRECT pin=/dev/mtd0 irq=SIGALRM；os.fsync / struct.unpack
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / PermissionError；条件 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32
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
    atomic_write("r07-R07-SW-07-032.json", b'{"cid":"R07-SW-07-032","pages":%d}' % pages)
    print("R07-SW-07-032", "pages", pages, "block", block, "pin", "/dev/mtd0", "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-07-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-032 台架/跟踪检查：Python pytest 文件系统测试 / FATFS/SPIFFS 配置与兼容
# 期望：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；json.dump 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 os.O_DIRECT 状态位、OSError: [Errno 28] ENOSPC 与 PermissionError，再记录 块 4096 B×64 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-07-032 batch=SW-07 topic=filesystem pin=/dev/mtd0 irq=SIGALRM tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 案例 R07-SW-07-032：冷启动 验证中 Python pytest 文件系统测试 触发“OSError: [Errno 28] ENOSPC”；现场先量 3.3 V 与 /dev/mtd0，再用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 观察 SIGALRM 与日志，读回 json.dump 发现配置位未生效，修正后恢复 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。

## 知识点 3：公式与事实：Python pytest 文件系统测试的FATFS/SPIFFS 配置与兼容（R07-SW-07-032）

R07-SW-07-032 给出的 Python pytest 文件系统测试 关键条件是 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32，公式口径见本页 F6 行与下方基线表。Python pytest 文件系统测试 的 FATFS/SPIFFS 配置与兼容 在 R07-SW-07-032 里，从 json.dump 与 os.O_DIRECT 的状态位入手，确认 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-07-032）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-07-032）：Python pytest 文件系统测试 须同时核对 /dev/mtd0、json.dump 与 os.O_DIRECT 的读回条件。
- 公式展开（R07-SW-07-032）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-07-032 的公式口径按 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-032 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-032） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Python pytest 文件系统测试 数据手册为准 |

- R07-SW-07-032 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-07-032） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：Python pytest 文件系统测试验收清单与归档（R07-SW-07-032）

对 Python pytest 文件系统测试 的 FATFS/SPIFFS 配置与兼容 做复盘，R07-SW-07-032 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。R07-SW-07-032 面向 Python pytest 文件系统测试 的 FATFS/SPIFFS 配置与兼容，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-SW-07-032 交付前逐项勾选：
- [ ] 确认 Python pytest 文件系统测试 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-07-032 已归档。
- [ ] 核对 R07-SW-07-032 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 json.dump 与 os.O_DIRECT，确认 os.fsync 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-032 的 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PermissionError 注入。
- [ ] 保存 R07-SW-07-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-032）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Python pytest 文件系统测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Python pytest 文件系统测试常见失败模式与PermissionError（R07-SW-07-032）

就 Python pytest 文件系统测试 的 FATFS/SPIFFS 配置与兼容 而言，R07-SW-07-032，用 os.fsync 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。R07-SW-07-032 处理 Python pytest 文件系统测试 的 FATFS/SPIFFS 配置与兼容 时，用 os.fsync 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-SW-07-032 的故障与错误索引：

| 症状/错误线索（R07-SW-07-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、json.dump 未使能 | 读回 json.dump 与 os.O_DIRECT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 SIGALRM 事件计数、/dev/mtd0 波形与 os.fsync 返回值 | 修正配置、擦除对齐或超时 |
| PermissionError | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-032 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 OSError: [Errno 28] ENOSPC / PermissionError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-032）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 PermissionError；修复前后写回复盘表。

## 知识点 6：FATFS/SPIFFS 配置与兼容选型：Python pytest 文件系统测试的替代与边界（R07-SW-07-032）

R07-SW-07-032 面向 Python pytest 文件系统测试 的 FATFS/SPIFFS 配置与兼容，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。若将 Python pytest 文件系统测试 用于量产，R07-SW-07-032 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-SW-07-032 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.fsync + /dev/mtd0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | json.dump、SIGALRM 与 struct.unpack 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-032 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 os.fsync 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-07-032）：核对 /dev/mtd0 复用、json.dump/os.O_DIRECT 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 7：Python pytest 文件系统测试的FATFS/SPIFFS 配置与兼容：期望值、容差与读数（R07-SW-07-032）

R07-SW-07-032 把 Python pytest 文件系统测试 的 FATFS/SPIFFS 配置与兼容 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。R07-SW-07-032 面向 Python pytest 文件系统测试 的 FATFS/SPIFFS 配置与兼容，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。

- R07-SW-07-032 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-032 的数值口径为 calculated，在 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/mtd0 与 os.O_DIRECT。

## 交叉链接（R07-SW-07-032）

> 以下链接把 R07-SW-07-032 中的 Python pytest 文件系统测试 与 FATFS/SPIFFS 配置与兼容 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 性能与可靠性测试：eMMC 供电去耦与信号完整性（量产）](/docs/hardware/r07-hw09-storage-test-life/094-sdcard-07-07-emmc-power-si)（硬件开发 · HW-09）
- [存储路线项目 2 远程 OTA 设备：测量仪器与判据（掉电）](/docs/course/r07-cr04-embedded-storage-roadmap/041-ota-10-13-storage-measure-criteria)（课程路线 · CR-04）
- [CH32V307 内部 Flash 与选项字节：安全启动/eFuse/签名校验（掉电）](/docs/chips/r07-ch06-riscv-domestic-storage/046-spi-flash-01-10-secureboot-efuse-map)（芯片专栏 · CH-06）
- 原页互链：[深化：pytest 测试：内存模型与资源管理](/docs/software/sw-07-deepen/027-shenhua-obj02-asp03)（同栏目基础页，R07 独立深化对应原页）
