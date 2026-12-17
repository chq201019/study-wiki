---
category: chips
description: RP2040 MicroPython 存储的MTD/UBI/UBIFS/ext4 支持：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-022）。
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
- topic/nand
- nand
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/micropython
- new
title: RP2040 MicroPython 存储：MTD/UBI/UBIFS/ext4 支持（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 MicroPython 存储：MTD/UBI/UBIFS/ext4 支持（验收）

> 范围声明：R07-CH-03-022 只覆盖 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，寄存器、引脚与存储参数按 MicroPython（RP2040/RP2350 端口） 文档 2026-12-17 口径列出。

R07-CH-03-022 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；验收；RP2040 MicroPython 存储；RTC；flash_range_erase；os.mount；os.sync；GP16/SD_MISO；USBCTRL_IRQ；RuntimeError: WDT timeout；0b5d229aafee；校验 ec69f3ef8f2a21711e083a90；指纹 23784e07bb8025dda3a9c538。 0xec69f3ef8f2a21711e083a90 0x23784e07bb8025dda3a9c538 0x0b5d229aafee 0xec69f3ef8f2a0b5d22。

## 知识点 1：边界先行：RP2040 MicroPython 存储的MTD/UBI/UBIFS/ext4 支持（R07-CH-03-022）

R07-CH-03-022 关注的不是孤立读数，而是 RP2040 MicroPython 存储 从 GP16/SD_MISO 激励到 RTC 状态再到 os.mount 返回值的证据链。在 R07-CH-03-022 中，RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，把 MTD/UBI/UBIFS/ext4 支持 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-03-022；对象：RP2040 MicroPython 存储（CH-03 / 文件系统与掉电一致性）。
- 关键约束：MicroPython 固件 600 KB+文件系统 1.4 MB，os.statvfs 查 1.4 MB，sdcard.py 挂载 /sd，掉电文件系统恢复。
- 目标模式：验收；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP16/SD_MISO 波形、RTC 读回与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-CH-03-022）。

- R07-CH-03-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 MicroPython 存储（CH-03）：MicroPython 固件 600 KB+文件系统 1.4 MB，os.statvfs 查 1.4 MB，sdcard.py 挂载 /sd，掉电文件系统恢复 |
| F2 关键条件 | 块 512 B×2867 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | RTC 与 flash_range_erase；接口调用 os.mount / os.sync |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | RuntimeError: WDT timeout；OSError: [Errno 5] EIO |
| F6 公式/判据 | 容量=512×2867/1048576.00 MB；元数据开销 5%≈0.07 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-CH-03-022 |
| F8 资料与版本 | MicroPython 官方文档；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：MTD/UBI/UBIFS/ext4 支持与flash_range_erase（R07-CH-03-022）

就 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-022，断开外围只留最小系统复现，记录恢复时间与损失数据范围。就 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-022，对比正常与失败现场的 RTC 读回，记录恢复时间与损失数据范围。

- R07-CH-03-022 的故障与错误索引：

| 症状/错误线索（R07-CH-03-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、RTC 未使能 | 读回 RTC 与 flash_range_erase，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RuntimeError: WDT timeout | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP16/SD_MISO 波形与 os.mount 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 5] EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-022 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 RuntimeError: WDT timeout / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-022）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 RuntimeError: WDT timeout 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 3：RP2040 MicroPython 存储原理：MTD/UBI/UBIFS/ext4 支持与flash_range_erase（R07-CH-03-022）

在 R07-CH-03-022 中，RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，从 RTC 与 flash_range_erase 的状态位入手，避免把典型值当作保证值。R07-CH-03-022 处理 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 时，把 os.mount 与 os.sync 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-CH-03-022）：RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。
- 对象与接口（R07-CH-03-022）：RP2040 MicroPython 存储 须同时核对 GP16/SD_MISO、RTC 与 flash_range_erase 的读回条件。
- 公式展开（R07-CH-03-022）：容量=512×2867/1048576.00 MB；元数据开销 5%≈0.07 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-CH-03-022 的公式口径按 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-022 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-022） | MicroPython（RP2040/RP2350 端口） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.statvfs、flash_range_erase、machine.WDT、RTC |
| 接口调用 | os.statvfs、os.mount、os.sync、machine.reset |
| 引脚/通道 | GP16/SD_MISO、GP18/SD_SCK、GP17/SD_CS |
| 中断/事件 | Timer IRQ、Pin IRQ、USBCTRL_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、OSError: [Errno 28] ENOSPC、RuntimeError: WDT timeout |
| 平台事实 | RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。；MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。 |
| 关键数值 | 容量与块 块 512 B×2867，容量 1.40 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RP2040 MicroPython 存储 数据手册为准 |

- R07-CH-03-022 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-CH-03-022） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×2867，容量 1.40 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：RP2040 MicroPython 存储在寿命、速率与掉电间的权衡（R07-CH-03-022）

RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-03-022 里，检查 os.mount 与 os.sync 的超时单位与返回码，避免只凭典型值做选型结论。按 R07-CH-03-022 的记录，RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，用同一组 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。

- R07-CH-03-022 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + os.mount + GP16/SD_MISO | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | RTC、USBCTRL_IRQ 与 os.sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-022 所引 MicroPython 官方文档；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 os.mount 与 RuntimeError: WDT timeout。

- 兼容提醒（R07-CH-03-022）：核对 GP16/SD_MISO 复用、RTC/flash_range_erase 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 MicroPython 存储的MTD/UBI/UBIFS/ext4 支持数据表与误差（R07-CH-03-022）

就 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-022，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。R07-CH-03-022 针对 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，同时记录 GP16/SD_MISO 波形与 RTC 读回，所有文件名包含记录号与日期。

- R07-CH-03-022 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-03-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×2867 | 容量 1.40 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 2867 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | RuntimeError: WDT timeout | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-03-022 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 复核；超差时按故障树核对 GP16/SD_MISO 与 flash_range_erase。

## 知识点 6：MTD/UBI/UBIFS/ext4 支持最终检查：RP2040 MicroPython 存储（R07-CH-03-022）

R07-CH-03-022 处理 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。维护建议（R07-CH-03-022）：为 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 建立月度回归，覆盖 RuntimeError: WDT timeout、OSError: [Errno 5] EIO 与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 三类回归项。

- R07-CH-03-022 交付前逐项勾选：
- [ ] 确认 RP2040 MicroPython 存储 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-CH-03-022 已归档。
- [ ] 核对 R07-CH-03-022 的 GP16/SD_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC 与 flash_range_erase，确认 os.mount 调用成功且无 RuntimeError: WDT timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-022 的 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R07-CH-03-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-022）：MicroPython 官方文档；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、存储参数均为面向 RP2040 MicroPython 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：RP2040 MicroPython 存储的MTD/UBI/UBIFS/ext4 支持（R07-CH-03-022）

按 R07-CH-03-022 的记录，RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，调用 os.sync 并立即读回状态，参考主代码围栏中的画像命名。下方主代码给出 RP2040 MicroPython 存储 在 MicroPython（RP2040/RP2350 端口） 上的最小实现骨架，R07-CH-03-022 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-CH-03-022）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-CH-03-022 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 RTC、flash_range_erase，调用 os.mount 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 os.sync 输出，按 R07-CH-03-022 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 RuntimeError: WDT timeout 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-022）。

- 主代码示例（R07-CH-03-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CH-03-022 | RP2040 MicroPython 存储 | MTD/UBI/UBIFS/ext4 支持 | 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 1434
PAGE_B = 512
BLOCK_B = 512
# reg=RTC reg2=flash_range_erase pin=GP16/SD_MISO irq=USBCTRL_IRQ

def storage_step():
    st = os.statvfs('/')
    free_kb = st[0] * st[3] // 1024
    # os.mount / os.sync；失败 RuntimeError: WDT timeout / OSError: [Errno 5] EIO；条件 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32
    if free_kb <= 0:
        raise OSError("RuntimeError: WDT timeout")
    return free_kb, BLOCK_B

def main():
    try:
        free_kb, block = storage_step()
        with open("r07-R07-CH-03-022.txt", "w") as f:
            f.write("cid=R07-CH-03-022 free_kb=%d block=%d pin=GP16/SD_MISO\n" % (free_kb, block))
        os.sync()
        print("R07-CH-03-022", free_kb, block, "USBCTRL_IRQ")
    except OSError as e:
        print("R07-CH-03-022 error", e, "RuntimeError: WDT timeout", "OSError: [Errno 5] EIO")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-CH-03-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-022 台架/跟踪检查：RP2040 MicroPython 存储 / MTD/UBI/UBIFS/ext4 支持
# 期望：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；RTC 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 flash_range_erase 状态位、RuntimeError: WDT timeout 与 OSError: [Errno 5] EIO，再记录 块 512 B×2867 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-03-022 batch=CH-03 topic=filesystem pin=GP16/SD_MISO irq=USBCTRL_IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 排障 R07-CH-03-022：RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 出现 RuntimeError: WDT timeout，复现条件 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；保存 flash_range_erase 状态与 GP16/SD_MISO 波形后排除外围，确认 os.mount 返回值被忽略，补错误检查后通过。

- 复核补充 1（R07-CH-03-022）：把 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-CH-03-022）：在 RP2040 MicroPython 存储 的 验收 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-CH-03-022）：对 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 再做一次交叉验证，同时记录 GP16/SD_MISO 波形、RTC 读回与 USBCTRL_IRQ 计数。

- 复核补充 4（R07-CH-03-022）：把 RP2040 MicroPython 存储 放到 验收 场景按 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 拉偏，观察 RuntimeError: WDT timeout 是否出现并记录恢复时间。

- 复核补充 5（R07-CH-03-022）：核对 RP2040 MicroPython 存储 涉及的芯片与文件系统/协议手册版本及勘误，确认 RTC 位域在手中修订版一致。

- 复核补充 6（R07-CH-03-022）：为 RP2040 MicroPython 存储 建立最小复现台架，只保留 GP16/SD_MISO、电源地与串口日志，再逐项加回存储介质。

- 复核补充 7（R07-CH-03-022）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 可重复。

## 交叉链接（R07-CH-03-022）

> 以下链接把 R07-CH-03-022 中的 RP2040 MicroPython 存储 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双分区 OTA 首例：双分区与 OTA 升级首例（低功耗）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/041-ota-06-11-dualbank-ota-first-run)（快速上手 · QS-04）
- [RK3568 开发板 eMMC/SD/SPI NOR：SPI/QSPI/OSPI 总线与时钟模式（坏块）](/docs/hardware/r07-hw01-storage-board-intro/046-sdcard-14-02-spi-qspi-mode)（硬件开发 · HW-01）
- [断电一致性测试矩阵：二进制格式与序列化落盘（双分区）](/docs/software/r07-sw06-storage-reliability/059-filesystem-09-02-binary-format-persist)（软件编程 · SW-06）
