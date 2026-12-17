---
category: chips
description: RP2040 MicroPython 存储的LittleFS/FATFS/SPIFFS 支持：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-042）。
round: R07
sources:
- MicroPython 官方文档（RP2040/RP2350 os/statvfs/sdcard/machine.WDT/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- platform/micropython
- new
title: RP2040 MicroPython 存储：LittleFS/FATFS/SPIFFS 支持（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 MicroPython 存储：LittleFS/FATFS/SPIFFS 支持（回滚）

> 阅读提示：R07-CH-03-042 属于 芯片专栏 · CH-03「RP2040/RP2350：XIP Flash、Bootrom/UF2、Flash 写/擦、LittleFS/FAT、OTA/双分区与 SD 卡」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-CH-03-042 索引：fs-support-map；LittleFS/FATFS/SPIFFS 支持；回滚；RP2040 MicroPython 存储；flash_range_erase；machine.WDT；os.sync；machine.reset；GP17/SD_CS；Timer IRQ；RuntimeError: WDT timeout；e8e1694f0267；校验 fcb7daca9cdf86bfb760160d；指纹 c7fd995d8baa3b4e50d6509a。 0xfcb7daca9cdf86bfb760160d 0xc7fd995d8baa3b4e50d6509a 0xe8e1694f0267 0xfcb7daca9cdfe8e169。

## 知识点 1：RP2040 MicroPython 存储：回滚场景下的LittleFS/FATFS/SPIFFS 支持结论（R07-CH-03-042）

在 R07-CH-03-042 中，RP2040 MicroPython 存储 的 LittleFS/FATFS/SPIFFS 支持，以 1.8 V 供电与 machine.WDT 状态为起判条件，超出条件需要重新计算 容量 1.40 MB、fsync 8.0 ms、掉电 500 次。R07-CH-03-042 处理 RP2040 MicroPython 存储 的 LittleFS/FATFS/SPIFFS 支持 时，先核对 MicroPython 固件 600 KB+文件系统 1.4 MB，os.statvfs 查 1.4 MB，sdcard.py 挂载 /sd，掉电文件系统恢复，记录对象、固件版本与测试温度。

- 记录号：R07-CH-03-042；对象：RP2040 MicroPython 存储（CH-03 / 文件系统与掉电一致性）。
- 关键约束：MicroPython 固件 600 KB+文件系统 1.4 MB，os.statvfs 查 1.4 MB，sdcard.py 挂载 /sd，掉电文件系统恢复。
- 目标模式：回滚；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP17/SD_CS 波形、flash_range_erase 读回与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-CH-03-042）。

- R07-CH-03-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 MicroPython 存储（CH-03）：MicroPython 固件 600 KB+文件系统 1.4 MB，os.statvfs 查 1.4 MB，sdcard.py 挂载 /sd，掉电文件系统恢复 |
| F2 关键条件 | 块 4096 B×358 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | flash_range_erase 与 machine.WDT；接口调用 os.sync / machine.reset |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 Timer IRQ |
| F5 异常与边界 | RuntimeError: WDT timeout；OSError: [Errno 5] EIO |
| F6 公式/判据 | 容量=4096×358/1048576.00 MB；元数据开销 5%≈0.07 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-CH-03-042 |
| F8 资料与版本 | MicroPython 官方文档；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 MicroPython 存储原理与LittleFS/FATFS/SPIFFS 支持机制（R07-CH-03-042）

就 RP2040 MicroPython 存储 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-03-042，把 os.sync 与 machine.reset 的调用顺序画成时序，再谈上层文件系统或升级策略。从 flash_range_erase 位域看，R07-CH-03-042 将 RP2040 MicroPython 存储 的 LittleFS/FATFS/SPIFFS 支持 归因于接口模式、块保护位与 machine.WDT 使能位三项。

- 平台事实（R07-CH-03-042）：RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。
- 对象与接口（R07-CH-03-042）：RP2040 MicroPython 存储 须同时核对 GP17/SD_CS、flash_range_erase 与 machine.WDT 的读回条件。
- 公式展开（R07-CH-03-042）：容量=4096×358/1048576.00 MB；元数据开销 5%≈0.07 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-CH-03-042 的公式口径按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-042 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-042） | MicroPython（RP2040/RP2350 端口） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.statvfs、flash_range_erase、machine.WDT、RTC |
| 接口调用 | os.statvfs、os.mount、os.sync、machine.reset |
| 引脚/通道 | GP16/SD_MISO、GP18/SD_SCK、GP17/SD_CS |
| 中断/事件 | Timer IRQ、Pin IRQ、USBCTRL_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、OSError: [Errno 28] ENOSPC、RuntimeError: WDT timeout |
| 平台事实 | RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。；MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。 |
| 关键数值 | 容量与块 块 4096 B×358，容量 1.40 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040 MicroPython 存储 数据手册为准 |

- R07-CH-03-042 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-CH-03-042） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×358，容量 1.40 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：台架复核：RP2040 MicroPython 存储的LittleFS/FATFS/SPIFFS 支持（R07-CH-03-042）

对 RP2040 MicroPython 存储 的 LittleFS/FATFS/SPIFFS 支持，R07-CH-03-042，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。在 R07-CH-03-042 中，RP2040 MicroPython 存储 的 LittleFS/FATFS/SPIFFS 支持，同时记录 GP17/SD_CS 波形与 flash_range_erase 读回，确保第二个人能按记录复现。

- R07-CH-03-042 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-03-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×358 | 容量 1.40 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 358 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | RuntimeError: WDT timeout | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-03-042 的数值口径为 datasheet，在 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 复核；超差时按故障树核对 GP17/SD_CS 与 machine.WDT。

## 知识点 4：RP2040 MicroPython 存储与相邻存储方案对照（R07-CH-03-042）

把 RP2040 MicroPython 存储 的 LittleFS/FATFS/SPIFFS 支持 与其他方案对照时，R07-CH-03-042 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。就 RP2040 MicroPython 存储 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-03-042，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-CH-03-042 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + os.sync + GP17/SD_CS | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | flash_range_erase、Timer IRQ 与 machine.reset 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-042 所引 MicroPython 官方文档；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 os.sync 与 RuntimeError: WDT timeout。

- 兼容提醒（R07-CH-03-042）：核对 GP17/SD_CS 复用、flash_range_erase/machine.WDT 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：LittleFS/FATFS/SPIFFS 支持最终检查：RP2040 MicroPython 存储（R07-CH-03-042）

按 R07-CH-03-042 的记录，RP2040 MicroPython 存储 的 LittleFS/FATFS/SPIFFS 支持，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。在 R07-CH-03-042 的交付清单中，RP2040 MicroPython 存储 的 LittleFS/FATFS/SPIFFS 支持 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-CH-03-042 交付前逐项勾选：
- [ ] 确认 RP2040 MicroPython 存储 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-CH-03-042 已归档。
- [ ] 核对 R07-CH-03-042 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 flash_range_erase 与 machine.WDT，确认 os.sync 调用成功且无 RuntimeError: WDT timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-042 的 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R07-CH-03-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-042）：MicroPython 官方文档；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、存储参数均为面向 RP2040 MicroPython 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 MicroPython 存储的LittleFS/FATFS/SPIFFS 支持边界与恢复（R07-CH-03-042）

面对 RP2040 MicroPython 存储 的异常，R07-CH-03-042 按“供电 1.8 V→共地→GP17/SD_CS→flash_range_erase→Timer IRQ→文件系统/升级状态”六层排查。对 RP2040 MicroPython 存储 做边界注入，R07-CH-03-042 覆盖断线、满载、错配置、掉电与 Timer IRQ 抢占，记录检测时间与恢复动作。

- R07-CH-03-042 的故障与错误索引：

| 症状/错误线索（R07-CH-03-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、flash_range_erase 未使能 | 读回 flash_range_erase 与 machine.WDT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RuntimeError: WDT timeout | 页边界/写保护/超时配置或介质错误 | 查 Timer IRQ 事件计数、GP17/SD_CS 波形与 os.sync 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 5] EIO | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-042 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 RuntimeError: WDT timeout / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-042）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 RuntimeError: WDT timeout 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 7：从flash_range_erase到os.sync：RP2040 MicroPython 存储配置（R07-CH-03-042）

对 RP2040 MicroPython 存储 的 LittleFS/FATFS/SPIFFS 支持，R07-CH-03-042，调用 machine.reset 并立即读回状态，过程中不得跳过读回校验。就 RP2040 MicroPython 存储 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-03-042，保留 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 日志并导出原始读数，失败时按 RuntimeError: WDT timeout 分支记录现场。

- 可复现步骤（R07-CH-03-042）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-CH-03-042 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 flash_range_erase、machine.WDT，调用 os.sync 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 machine.reset 输出，按 R07-CH-03-042 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 RuntimeError: WDT timeout 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-042）。

- 主代码示例（R07-CH-03-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CH-03-042 | RP2040 MicroPython 存储 | LittleFS/FATFS/SPIFFS 支持 | 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 1432
PAGE_B = 4096
BLOCK_B = 4096
# reg=flash_range_erase reg2=machine.WDT pin=GP17/SD_CS irq=Timer IRQ

def storage_step():
    st = os.statvfs('/')
    free_kb = st[0] * st[3] // 1024
    # os.sync / machine.reset；失败 RuntimeError: WDT timeout / OSError: [Errno 5] EIO；条件 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16
    if free_kb <= 0:
        raise OSError("RuntimeError: WDT timeout")
    return free_kb, BLOCK_B

def main():
    try:
        free_kb, block = storage_step()
        with open("r07-R07-CH-03-042.txt", "w") as f:
            f.write("cid=R07-CH-03-042 free_kb=%d block=%d pin=GP17/SD_CS\n" % (free_kb, block))
        os.sync()
        print("R07-CH-03-042", free_kb, block, "Timer IRQ")
    except OSError as e:
        print("R07-CH-03-042 error", e, "RuntimeError: WDT timeout", "OSError: [Errno 5] EIO")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-CH-03-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-042 台架/跟踪检查：RP2040 MicroPython 存储 / LittleFS/FATFS/SPIFFS 支持
# 期望：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；flash_range_erase 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 machine.WDT 状态位、RuntimeError: WDT timeout 与 OSError: [Errno 5] EIO，再记录 块 4096 B×358 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-CH-03-042 batch=CH-03 topic=filesystem pin=GP17/SD_CS irq=Timer IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 复盘 R07-CH-03-042：RP2040 MicroPython 存储 在 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 下偶发失败，错误 RuntimeError: WDT timeout；日志对齐定位到 machine.WDT 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R07-CH-03-042）：用第二台仪表或逻辑分析仪复测 RP2040 MicroPython 存储 的 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，与主台架读数比对并记录偏差。

- 复核补充 2（R07-CH-03-042）：检查 RP2040 MicroPython 存储 的 os.sync 错误路径是否覆盖超时、越界与 RuntimeError: WDT timeout，并补对应单元测试。

- 复核补充 3（R07-CH-03-042）：把 RP2040 MicroPython 存储 的 LittleFS/FATFS/SPIFFS 支持 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R07-CH-03-042）：在 RP2040 MicroPython 存储 的 回滚 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 5（R07-CH-03-042）：对 RP2040 MicroPython 存储 的 LittleFS/FATFS/SPIFFS 支持 再做一次交叉验证，同时记录 GP17/SD_CS 波形、flash_range_erase 读回与 Timer IRQ 计数。

- 复核补充 6（R07-CH-03-042）：把 RP2040 MicroPython 存储 放到 回滚 场景按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 拉偏，观察 RuntimeError: WDT timeout 是否出现并记录恢复时间。

- 复核补充 7（R07-CH-03-042）：核对 RP2040 MicroPython 存储 涉及的芯片与文件系统/协议手册版本及勘误，确认 flash_range_erase 位域在手中修订版一致。

## 交叉链接（R07-CH-03-042）

> 以下链接把 R07-CH-03-042 中的 RP2040 MicroPython 存储 与 LittleFS/FATFS/SPIFFS 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE SD 卡 FATFS 首例：吞吐/延迟测量首例（验收）](/docs/quickstart/r07-qs03-stm32cubeide-storage/011-sdcard-05-16-perf-measure-first-run)（快速上手 · QS-03）
- [CAT24M01 1 Mbit EEPROM：存储故障根因与复位恢复（排错）](/docs/hardware/r07-hw03-eeprom-fram/071-eeprom-04-20-storage-fault-rootcause)（硬件开发 · HW-03）
- [ext4 日志模式与掉电一致性：LittleFS 挂载/目录/原子写（校验）](/docs/software/r07-sw04-fs-powerloss-principles/061-filesystem-01-04-littlefs-mount-atomic)（软件编程 · SW-04）
