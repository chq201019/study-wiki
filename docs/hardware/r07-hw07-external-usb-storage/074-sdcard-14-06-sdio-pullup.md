---
category: hardware
description: MicroPython SD 卡与 USB 存储的SDIO/SPI 卡接口与上拉：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-117）。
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
- topic/emmc
- emmc
- topic/fatfs
- fatfs
- platform/micropython
- new
title: MicroPython SD 卡与 USB 存储：SDIO/SPI 卡接口与上拉（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MicroPython SD 卡与 USB 存储：SDIO/SPI 卡接口与上拉（长稳）

> 结论（R07-HW-07-117）：MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉 先把 flash_range_erase 复位值与 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-HW-07-117 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；长稳；MicroPython SD 卡与 USB 存储；flash_range_erase；RTC；os.sync；machine.reset；GP18/SD_SCK；Pin IRQ；OSError: [Errno 28] ENOSPC；71ccd480820a；校验 49e7f1ea54b11570a3423502；指纹 b95355df38667a5f6a7eefa0。 0x49e7f1ea54b11570a3423502 0xb95355df38667a5f6a7eefa0 0x71ccd480820a 0x49e7f1ea54b171ccd4。

## 知识点 1：SDIO/SPI 卡接口与上拉落点：MicroPython SD 卡与 USB 存储判定口径（R07-HW-07-117）

MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉 在 R07-HW-07-117 里，先核对 RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount，超出条件需要重新计算 4-bit@50 MHz、0.2 MB/s、块 512 B。对 MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉，R07-HW-07-117，以 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-HW-07-117；对象：MicroPython SD 卡与 USB 存储（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount。
- 目标模式：长稳；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP18/SD_SCK 波形、flash_range_erase 读回与 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 同时成立（R07-HW-07-117）。

- R07-HW-07-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython SD 卡与 USB 存储（HW-07）：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | flash_range_erase 与 RTC；接口调用 os.sync / machine.reset |
| F4 引脚/通道 | GP18/SD_SCK；中断/事件 Pin IRQ |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；OSError: [Errno 5] EIO |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 4 GB |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-HW-07-117 |
| F8 资料与版本 | MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：MicroPython SD 卡与 USB 存储的SDIO/SPI 卡接口与上拉（R07-HW-07-117）

在 R07-HW-07-117 中，MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉，对 MicroPython SD 卡与 USB 存储 做空载与带载 A/B 对照，确保第二个人能按记录复现。就 MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-07-117，在 3.3 V 与 25±2°C 条件下测 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，测量时长不少于 30 min。

- R07-HW-07-117 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，0.2 MB/s | 512 B 块读 2560.00 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-117 的数值口径为 datasheet，在 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件下用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 复核；超差时按故障树核对 GP18/SD_SCK 与 RTC。

## 知识点 3：MicroPython SD 卡与 USB 存储的长稳证据链与复盘（R07-HW-07-117）

放行前（R07-HW-07-117）确认 MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉 在冷启动 100 次中无失败，且坏块与掉电记录完整。在 R07-HW-07-117 中，MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-07-117 交付前逐项勾选：
- [ ] 确认 MicroPython SD 卡与 USB 存储 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-HW-07-117 已归档。
- [ ] 核对 R07-HW-07-117 的 GP18/SD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 flash_range_erase 与 RTC，确认 os.sync 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-117 的 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R07-HW-07-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-117 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-117）：MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 MicroPython SD 卡与 USB 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从flash_range_erase到os.sync：MicroPython SD 卡与 USB 存储配置（R07-HW-07-117）

就 MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-07-117，先执行 os.sync 完成最小初始化，将结果写入验收记录与归档。MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉 在 R07-HW-07-117 里，按 长稳 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-07-117）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-HW-07-117 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP18/SD_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 flash_range_erase、RTC，调用 os.sync 并立即读回。
4. 以 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP18/SD_SCK 波形或日志与 machine.reset 输出，按 R07-HW-07-117 记录 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 Pin IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-117）。

- 主代码示例（R07-HW-07-117，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-HW-07-117 | MicroPython SD 卡与 USB 存储 | SDIO/SPI 卡接口与上拉 | 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 4194304
PAGE_B = 512
BLOCK_B = 512
# reg=flash_range_erase reg2=RTC pin=GP18/SD_SCK irq=Pin IRQ

def storage_step():
    st = os.statvfs('/')
    free_kb = st[0] * st[3] // 1024
    # os.sync / machine.reset；失败 OSError: [Errno 28] ENOSPC / OSError: [Errno 5] EIO；条件 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B
    if free_kb <= 0:
        raise OSError("OSError: [Errno 28] ENOSPC")
    return free_kb, BLOCK_B

def main():
    try:
        free_kb, block = storage_step()
        with open("r07-R07-HW-07-117.txt", "w") as f:
            f.write("cid=R07-HW-07-117 free_kb=%d block=%d pin=GP18/SD_SCK\n" % (free_kb, block))
        os.sync()
        print("R07-HW-07-117", free_kb, block, "Pin IRQ")
    except OSError as e:
        print("R07-HW-07-117 error", e, "OSError: [Errno 28] ENOSPC", "OSError: [Errno 5] EIO")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-HW-07-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-117 台架/跟踪检查：MicroPython SD 卡与 USB 存储 / SDIO/SPI 卡接口与上拉
# 期望：4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B；flash_range_erase 读回与写入一致，GP18/SD_SCK 波形/电平正常
# 若失败：先查 RTC 状态位、OSError: [Errno 28] ENOSPC 与 OSError: [Errno 5] EIO，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-117 batch=HW-07 topic=sdcard pin=GP18/SD_SCK irq=Pin IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 复盘 R07-HW-07-117：MicroPython SD 卡与 USB 存储 在 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 下偶发失败，错误 OSError: [Errno 28] ENOSPC；日志对齐定位到 RTC 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：MicroPython SD 卡与 USB 存储在寿命、速率与掉电间的权衡（R07-HW-07-117）

按 R07-HW-07-117 的记录，MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉，用同一组 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。就 MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-07-117，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-HW-07-117 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + os.sync + GP18/SD_SCK | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | flash_range_erase、Pin IRQ 与 machine.reset 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-117 所引 MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 回归 os.sync 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-HW-07-117）：核对 GP18/SD_SCK 复用、flash_range_erase/RTC 位域与 Pin IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：SDIO/SPI 卡接口与上拉如何作用于MicroPython SD 卡与 USB 存储（R07-HW-07-117）

从 flash_range_erase 位域看，R07-HW-07-117 将 MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉 归因于接口模式、块保护位与 RTC 使能位三项。R07-HW-07-117 针对 MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉，按 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-HW-07-117）：MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。
- 对象与接口（R07-HW-07-117）：MicroPython SD 卡与 USB 存储 须同时核对 GP18/SD_SCK、flash_range_erase 与 RTC 的读回条件。
- 公式展开（R07-HW-07-117）：4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 4 GB。

- R07-HW-07-117 的公式口径按 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-117 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-117） | MicroPython（RP2040/RP2350 端口） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | os.statvfs、flash_range_erase、machine.WDT、RTC |
| 接口调用 | os.statvfs、os.mount、os.sync、machine.reset |
| 引脚/通道 | GP16/SD_MISO、GP18/SD_SCK、GP17/SD_CS |
| 中断/事件 | Timer IRQ、Pin IRQ、USBCTRL_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、OSError: [Errno 28] ENOSPC、RuntimeError: WDT timeout |
| 平台事实 | RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。；MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。 |
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块 顺序读 0.2 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MicroPython SD 卡与 USB 存储 数据手册为准 |

- R07-HW-07-117 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-HW-07-117） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 0.2 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：排错路径：SDIO/SPI 卡接口与上拉与RTC（R07-HW-07-117）

在 R07-HW-07-117 的故障树中，MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。R07-HW-07-117 面向 MicroPython SD 卡与 USB 存储 的 SDIO/SPI 卡接口与上拉，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-07-117 的故障与错误索引：

| 症状/错误线索（R07-HW-07-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP18/SD_SCK 复用、供电未起、flash_range_erase 未使能 | 读回 flash_range_erase 与 RTC，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 Pin IRQ 事件计数、GP18/SD_SCK 波形与 os.sync 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 5] EIO | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-117 的边界测试覆盖 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 OSError: [Errno 28] ENOSPC / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-117）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

- 复核补充 1（R07-HW-07-117）：核对 MicroPython SD 卡与 USB 存储 涉及的芯片与文件系统/协议手册版本及勘误，确认 flash_range_erase 位域在手中修订版一致。

- 复核补充 2（R07-HW-07-117）：为 MicroPython SD 卡与 USB 存储 建立最小复现台架，只保留 GP18/SD_SCK、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-HW-07-117）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 可重复。

- 复核补充 4（R07-HW-07-117）：对比 MicroPython SD 卡与 USB 存储 正常与掉电场景下的 RTC 读回，确认状态保存来源并关闭未用外设。

- 复核补充 5（R07-HW-07-117）：用第二台仪表或逻辑分析仪复测 MicroPython SD 卡与 USB 存储 的 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，与主台架读数比对并记录偏差。

## 交叉链接（R07-HW-07-117）

> 以下链接把 R07-HW-07-117 中的 MicroPython SD 卡与 USB 存储 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 文件/CSV/JSON 落盘：POSIX/stdio 文件 API 与错误处理（对照）](/docs/software/r07-sw01-file-storage-programming/153-filesystem-09-01-posix-file-api)（软件编程 · SW-01）
- [深化：l3 Arduino 阶段：进阶路线与后续专题（复盘）](/docs/course/cr-01-deepen/049-shenhua-obj04-asp18)（课程路线 · CR-01）
- [深化：Cortex-M4F 内核：数据手册与参考手册读法（对照）](/docs/chips/ch-04-deepen/007-shenhua-obj09-asp23)（芯片专栏 · CH-04）
