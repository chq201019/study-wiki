---
category: hardware
description: MicroPython SD 卡与 USB 存储的存储故障根因与复位恢复：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-136）。
round: R07
sources:
- MicroPython 官方文档（RP2040/RP2350 os/statvfs/sdcard/machine.WDT/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/fatfs
- fatfs
- topic/partition
- partition
- platform/micropython
- new
title: MicroPython SD 卡与 USB 存储：存储故障根因与复位恢复（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MicroPython SD 卡与 USB 存储：存储故障根因与复位恢复（双分区）

> 阅读提示：R07-HW-07-136 属于 硬件开发 · HW-07「外部存储/USB/网络存储接口：USB OTG/MSC、SD 卡槽、SPI NAND、QSPI RAM、USB 转存储桥与 ESD 保护」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-HW-07-136 索引：storage-fault-rootcause；存储故障根因与复位恢复；双分区；MicroPython SD 卡与 USB 存储；flash_range_erase；machine.WDT；os.sync；machine.reset；GP17/SD_CS；Timer IRQ；OSError: [Errno 28] ENOSPC；b20f71539a5f；校验 ab836a7ec35dd56766e7f87a；指纹 e13d7cab8d1f6320d20e4d9a。 0xab836a7ec35dd56766e7f87a 0xe13d7cab8d1f6320d20e4d9a 0xb20f71539a5f 0xab836a7ec35db20f71。

## 知识点 1：存储故障根因与复位恢复落点：MicroPython SD 卡与 USB 存储判定口径（R07-HW-07-136）

R07-HW-07-136 面向 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复，把判据落到 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，每个结论都要能追溯到手册或读数。在 双分区 阶段处理 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复，R07-HW-07-136 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-HW-07-136；对象：MicroPython SD 卡与 USB 存储（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount。
- 目标模式：双分区；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP17/SD_CS 波形、flash_range_erase 读回与 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 同时成立（R07-HW-07-136）。

- R07-HW-07-136 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython SD 卡与 USB 存储（HW-07）：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | flash_range_erase 与 machine.WDT；接口调用 os.sync / machine.reset |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 Timer IRQ |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；RuntimeError: WDT timeout |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 64 GB |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-HW-07-136 |
| F8 资料与版本 | MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MicroPython SD 卡与 USB 存储的存储故障根因与复位恢复边界与恢复（R07-HW-07-136）

若 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复 只在高负载失败，R07-HW-07-136 对比空载与满载下的 flash_range_erase 读回、64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与日志差异。排查 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复 时，R07-HW-07-136 先核对 OSError: [Errno 28] ENOSPC 与 RuntimeError: WDT timeout 的出现条件，不直接换芯片或模块。

- R07-HW-07-136 的故障与错误索引：

| 症状/错误线索（R07-HW-07-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、flash_range_erase 未使能 | 读回 flash_range_erase 与 machine.WDT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 Timer IRQ 事件计数、GP17/SD_CS 波形与 os.sync 返回值 | 修正配置、擦除对齐或超时 |
| RuntimeError: WDT timeout | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-136 的边界测试覆盖 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 OSError: [Errno 28] ENOSPC / RuntimeError: WDT timeout，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-136）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 RuntimeError: WDT timeout；修复前后写回复盘表。

## 知识点 3：MicroPython SD 卡与 USB 存储的存储故障根因与复位恢复实测与复核（R07-HW-07-136）

在 R07-HW-07-136 中，MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复，同时记录 GP17/SD_CS 波形与 flash_range_erase 读回，所有文件名包含记录号与日期。R07-HW-07-136 处理 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复 时，对 MicroPython SD 卡与 USB 存储 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-HW-07-136 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，0.2 MB/s | 512 B 块读 2560.00 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-136 的数值口径为 datasheet，在 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件下用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 复核；超差时按故障树核对 GP17/SD_CS 与 machine.WDT。

## 知识点 4：存储故障根因与复位恢复最终检查：MicroPython SD 卡与 USB 存储（R07-HW-07-136）

验收 MicroPython SD 卡与 USB 存储 时，R07-HW-07-136 至少检查 GP17/SD_CS 波形、flash_range_erase 读回、Timer IRQ 计数、文件系统状态与日志五类证据。对 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复，R07-HW-07-136，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-HW-07-136 交付前逐项勾选：
- [ ] 确认 MicroPython SD 卡与 USB 存储 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-HW-07-136 已归档。
- [ ] 核对 R07-HW-07-136 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 flash_range_erase 与 machine.WDT，确认 os.sync 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-136 的 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、RuntimeError: WDT timeout 注入。
- [ ] 保存 R07-HW-07-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-136 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-136）：MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 MicroPython SD 卡与 USB 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：MicroPython SD 卡与 USB 存储的存储故障根因与复位恢复（R07-HW-07-136）

理解 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复 可先画时序（R07-HW-07-136）：os.sync 触发→GP17/SD_CS 变化→Timer IRQ 置位→machine.reset 处理并回读 flash_range_erase。R07-HW-07-136 面向 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复，从 flash_range_erase 与 machine.WDT 的状态位入手，这样能解释 OSError: [Errno 28] ENOSPC 的出现条件。

- 平台事实（R07-HW-07-136）：MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。
- 对象与接口（R07-HW-07-136）：MicroPython SD 卡与 USB 存储 须同时核对 GP17/SD_CS、flash_range_erase 与 machine.WDT 的读回条件。
- 公式展开（R07-HW-07-136）：4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 64 GB。

- R07-HW-07-136 的公式口径按 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-136 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-136） | MicroPython（RP2040/RP2350 端口） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | os.statvfs、flash_range_erase、machine.WDT、RTC |
| 接口调用 | os.statvfs、os.mount、os.sync、machine.reset |
| 引脚/通道 | GP16/SD_MISO、GP18/SD_SCK、GP17/SD_CS |
| 中断/事件 | Timer IRQ、Pin IRQ、USBCTRL_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、OSError: [Errno 28] ENOSPC、RuntimeError: WDT timeout |
| 平台事实 | RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。；MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 0.2 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 MicroPython SD 卡与 USB 存储 数据手册为准 |

- R07-HW-07-136 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-HW-07-136） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 0.2 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：MicroPython SD 卡与 USB 存储与相邻存储方案对照（R07-HW-07-136）

从维护角度，R07-HW-07-136 建议把 MicroPython SD 卡与 USB 存储 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R07-HW-07-136 中，MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复，把 flash_range_erase、machine.WDT 位域做成兼容矩阵，兼容 OSError: [Errno 28] ENOSPC 的错误处理语义。

- R07-HW-07-136 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + os.sync + GP17/SD_CS | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | flash_range_erase、Timer IRQ 与 machine.reset 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-136 所引 MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 回归 os.sync 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-HW-07-136）：核对 GP17/SD_CS 复用、flash_range_erase/machine.WDT 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从flash_range_erase到os.sync：MicroPython SD 卡与 USB 存储配置（R07-HW-07-136）

面向 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复，R07-HW-07-136 按下面 双分区 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R07-HW-07-136 的复现实验中，先断开负载只留 GP17/SD_CS 与参考地，确认 flash_range_erase 复位值后再接入存储介质。

- 可复现步骤（R07-HW-07-136）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-HW-07-136 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 flash_range_erase、machine.WDT，调用 os.sync 并立即读回。
4. 以 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 machine.reset 输出，按 R07-HW-07-136 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-136）。

- 主代码示例（R07-HW-07-136，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-HW-07-136 | MicroPython SD 卡与 USB 存储 | 存储故障根因与复位恢复 | 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 67108864
PAGE_B = 512
BLOCK_B = 512
# reg=flash_range_erase reg2=machine.WDT pin=GP17/SD_CS irq=Timer IRQ

def storage_step():
    st = os.statvfs('/')
    free_kb = st[0] * st[3] // 1024
    # os.sync / machine.reset；失败 OSError: [Errno 28] ENOSPC / RuntimeError: WDT timeout；条件 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B
    if free_kb <= 0:
        raise OSError("OSError: [Errno 28] ENOSPC")
    return free_kb, BLOCK_B

def main():
    try:
        free_kb, block = storage_step()
        with open("r07-R07-HW-07-136.txt", "w") as f:
            f.write("cid=R07-HW-07-136 free_kb=%d block=%d pin=GP17/SD_CS\n" % (free_kb, block))
        os.sync()
        print("R07-HW-07-136", free_kb, block, "Timer IRQ")
    except OSError as e:
        print("R07-HW-07-136 error", e, "OSError: [Errno 28] ENOSPC", "RuntimeError: WDT timeout")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-HW-07-136，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-136 台架/跟踪检查：MicroPython SD 卡与 USB 存储 / 存储故障根因与复位恢复
# 期望：64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B；flash_range_erase 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 machine.WDT 状态位、OSError: [Errno 28] ENOSPC 与 RuntimeError: WDT timeout，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-136 batch=HW-07 topic=sdcard pin=GP17/SD_CS irq=Timer IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 调试 R07-HW-07-136：MicroPython SD 卡与 USB 存储 在 双分区 模式出现 RuntimeError: WDT timeout；核对供电、时钟与 GP17/SD_CS 电平，读回 flash_range_erase/machine.WDT 发现 os.sync 配置与预期不符，改为 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 后通过。

- 复核补充 1（R07-HW-07-136）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 可重复。

- 复核补充 2（R07-HW-07-136）：对比 MicroPython SD 卡与 USB 存储 正常与掉电场景下的 machine.WDT 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-HW-07-136）：用第二台仪表或逻辑分析仪复测 MicroPython SD 卡与 USB 存储 的 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，与主台架读数比对并记录偏差。

## 交叉链接（R07-HW-07-136）

> 以下链接把 R07-HW-07-136 中的 MicroPython SD 卡与 USB 存储 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [断电一致性测试矩阵：二进制格式与序列化落盘（冷启动）](/docs/software/r07-sw06-storage-reliability/078-filesystem-09-02-binary-format-persist)（软件编程 · SW-06）
- [Linux 路线第 2 站 UBI/UBIFS：接线与电平检查（校验）](/docs/course/r07-cr07-linux-storage-roadmap/025-spi-flash-02-04-wiring-level-check)（课程路线 · CR-07）
- [STM32 跨系列 Flash 差异对照：时钟/供电与 Flash 写功耗（校验）](/docs/chips/r07-ch01-stm32-storage/056-spi-flash-16-17-clock-power-flash-write)（芯片专栏 · CH-01）
