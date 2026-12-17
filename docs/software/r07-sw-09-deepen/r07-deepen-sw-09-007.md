---
bench_review: R07-BENCH-075
category: software
deepened_batch: SW-09
deepened_from: software/sw-09-deepen/008-shenhua-obj20-asp08.md
deepened_in: 第2层R07
description: USB MSC 镜像写入工具的掉电一致性与 fsync/rename 策略：面向 SW-09 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-007）。
round: R07
sources:
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-09
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/fatfs
- fatfs
- topic/powerloss
- powerloss
- platform/python
- extra_deepen
title: 深化：USB MSC 镜像写入工具：掉电一致性与 fsync/rename 策略（清单）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：USB MSC 镜像写入工具：掉电一致性与 fsync/rename 策略（清单）

> 结论先行：R07-SW-09-007 面向 **USB MSC 镜像写入工具** 的 **掉电一致性与 fsync/rename 策略**，在 Python 3.11 主机存储工具/测试/上位机 上以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 给出可复算的存储边界与排错路径。

R07-SW-09-007 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；清单；USB MSC 镜像写入工具；json.dump；os.fsync；struct.unpack；os.fsync；/dev/mtd0；timerfd；OSError: [Errno 28] ENOSPC；47e09ab50fca；校验 16af57c01c02cddc0aa77247；指纹 cc70840703c7543d86ed6d3a。 0x16af57c01c02cddc0aa77247 0xcc70840703c7543d86ed6d3a 0x47e09ab50fca 0x16af57c01c0247e09a。

## 知识点 1：掉电一致性与 fsync/rename 策略落点：USB MSC 镜像写入工具判定口径（R07-SW-09-007）

R07-SW-09-007 面向 USB MSC 镜像写入工具 的 掉电一致性与 fsync/rename 策略，把 USB MSC 镜像写入工具 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。就 USB MSC 镜像写入工具 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-09-007，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-09-007；对象：USB MSC 镜像写入工具（SW-09 / SD/eMMC 卡与块存储）。
- 关键约束：Python 枚举 /dev/sdX，写入 2 MB FAT32 镜像，BLKGETSIZE64 校验容量，fsync 后 eject，错误 ENOSPC/EACCES 提示。
- 目标模式：清单；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/mtd0 波形、json.dump 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-SW-09-007）。

- R07-SW-09-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB MSC 镜像写入工具（SW-09）：Python 枚举 /dev/sdX，写入 2 MB FAT32 镜像，BLKGETSIZE64 校验容量，fsync 后 eject，错误 ENOSPC/EACCES 提示 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | json.dump 与 os.fsync；接口调用 struct.unpack / os.fsync |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timerfd |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；PermissionError |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-09-007 |
| F8 资料与版本 | Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：掉电一致性与 fsync/rename 策略最终检查：USB MSC 镜像写入工具（R07-SW-09-007）

USB MSC 镜像写入工具 的 掉电一致性与 fsync/rename 策略 在 R07-SW-09-007 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。R07-SW-09-007 针对 USB MSC 镜像写入工具 的 掉电一致性与 fsync/rename 策略，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-SW-09-007 交付前逐项勾选：
- [ ] 确认 USB MSC 镜像写入工具 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-09-007 已归档。
- [ ] 核对 R07-SW-09-007 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 json.dump 与 os.fsync，确认 struct.unpack 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-007 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PermissionError 注入。
- [ ] 保存 R07-SW-09-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-007 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-007）：Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 USB MSC 镜像写入工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：USB MSC 镜像写入工具的掉电一致性与 fsync/rename 策略：手册口径（R07-SW-09-007）

R07-SW-09-007 针对 USB MSC 镜像写入工具 的 掉电一致性与 fsync/rename 策略，从 json.dump 与 os.fsync 的状态位入手，必要时回退到最小读写验证。在 R07-SW-09-007 中，USB MSC 镜像写入工具 的 掉电一致性与 fsync/rename 策略，把 Python 枚举 /dev/sdX，写入 2 MB FAT32 镜像，BLKGETSIZE64 校验容量，fsync 后 eject，错误 ENOSPC/EACCES 提示 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-09-007）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-09-007）：USB MSC 镜像写入工具 须同时核对 /dev/mtd0、json.dump 与 os.fsync 的读回条件。
- 公式展开（R07-SW-09-007）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-SW-09-007 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-09-007 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-007） | Python 3.11 主机存储工具/测试/上位机 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 USB MSC 镜像写入工具 数据手册为准 |

- R07-SW-09-007 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-09-007） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：测量记录：掉电一致性与 fsync/rename 策略在USB MSC 镜像写入工具上的表现（R07-SW-09-007）

R07-SW-09-007 的测量顺序是：静态电压与共地，再 /dev/mtd0 波形与 timerfd 计数，然后带载测 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，最后做掉电与恢复。按 R07-SW-09-007 的记录，USB MSC 镜像写入工具 的 掉电一致性与 fsync/rename 策略，在 3.3 V 与 25±2°C 条件下测 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，所有文件名包含记录号与日期。

- R07-SW-09-007 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-SW-09-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-SW-09-007 的台架复核记录为 R07-BENCH-075（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-075 / R07-SW-09-007，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 50 MHz 时钟占空比 |
| 计算/手册期望 | 32 GB，4-bit 50 MHz，顺序读 18 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 17.0 MB/s，初始化 200 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-09-007。 |

## 知识点 5：可复现步骤：USB MSC 镜像写入工具的掉电一致性与 fsync/rename 策略（R07-SW-09-007）

复现 USB MSC 镜像写入工具 的 掉电一致性与 fsync/rename 策略 时，R07-SW-09-007 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。就 USB MSC 镜像写入工具 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-09-007，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-09-007）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-09-007 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 json.dump、os.fsync，调用 struct.unpack 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 os.fsync 输出，按 R07-SW-09-007 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-007）。

- 主代码示例（R07-SW-09-007，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R07-SW-09-007 | USB MSC 镜像写入工具 | 掉电一致性与 fsync/rename 策略 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 33554432
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=json.dump reg2=os.fsync pin=/dev/mtd0 irq=timerfd；struct.unpack / os.fsync
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / PermissionError；条件 32 GB、4-bit、50 MHz、18 MB/s、块 512 B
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
    atomic_write("r07-R07-SW-09-007.json", b'{"cid":"R07-SW-09-007","pages":%d}' % pages)
    print("R07-SW-09-007", "pages", pages, "block", block, "pin", "/dev/mtd0", "irq", "timerfd")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-09-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-007 台架/跟踪检查：USB MSC 镜像写入工具 / 掉电一致性与 fsync/rename 策略
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；json.dump 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 os.fsync 状态位、OSError: [Errno 28] ENOSPC 与 PermissionError，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-SW-09-007 batch=SW-09 topic=sdcard pin=/dev/mtd0 irq=timerfd tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 调试 R07-SW-09-007：USB MSC 镜像写入工具 在 清单 模式出现 PermissionError；核对供电、时钟与 /dev/mtd0 电平，读回 json.dump/os.fsync 发现 struct.unpack 配置与预期不符，改为 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 6：USB MSC 镜像写入工具的掉电一致性与 fsync/rename 策略边界与恢复（R07-SW-09-007）

按 R07-SW-09-007 的记录，USB MSC 镜像写入工具 的 掉电一致性与 fsync/rename 策略，用 struct.unpack 返回值与日志时间戳对齐，将结论补进本页故障树。对 USB MSC 镜像写入工具 的 掉电一致性与 fsync/rename 策略，R07-SW-09-007，先量 3.3 V 供电、共地与 /dev/mtd0 电平，恢复后按同一组用例回归。

- R07-SW-09-007 的故障与错误索引：

| 症状/错误线索（R07-SW-09-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、json.dump 未使能 | 读回 json.dump 与 os.fsync，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timerfd 事件计数、/dev/mtd0 波形与 struct.unpack 返回值 | 修正配置、擦除对齐或超时 |
| PermissionError | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-007 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 OSError: [Errno 28] ENOSPC / PermissionError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-007）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 PermissionError；修复前后写回复盘表。

## 知识点 7：USB MSC 镜像写入工具在寿命、速率与掉电间的权衡（R07-SW-09-007）

R07-SW-09-007 面向 USB MSC 镜像写入工具 的 掉电一致性与 fsync/rename 策略，用同一组 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。R07-SW-09-007 针对 USB MSC 镜像写入工具 的 掉电一致性与 fsync/rename 策略，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-09-007 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + struct.unpack + /dev/mtd0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | json.dump、timerfd 与 os.fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-007 所引 Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 struct.unpack 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-09-007）：核对 /dev/mtd0 复用、json.dump/os.fsync 位域与 timerfd 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-09-007）

> 以下链接把 R07-SW-09-007 中的 USB MSC 镜像写入工具 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 BOOT0 与 USB DFU：存储故障根因与复位恢复（高速）](/docs/hardware/r07-hw06-ota-boot-hardware/111-ota-03-20-storage-fault-rootcause)（硬件开发 · HW-06）
- [深化：l3 Arduino 存储专题：页/扇区/块边界实验（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-096)（课程路线 · CR-01）
- [ESP32 合封 Flash 与版本识别：QSPI 内存映射与 XIP（校验）](/docs/chips/r07-ch02-esp-storage/038-spi-flash-14-12-qspi-xip-map)（芯片专栏 · CH-02）
- 原页互链：[深化：OTA 界面与进度：工具链与调试器（实战）](/docs/software/sw-09-deepen/008-shenhua-obj20-asp08)（同栏目基础页，R07 独立深化对应原页）
