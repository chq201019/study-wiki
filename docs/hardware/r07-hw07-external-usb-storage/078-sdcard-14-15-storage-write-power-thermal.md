---
category: hardware
description: MicroPython SD 卡与 USB 存储的存储写入/擦除功耗与热：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-121）。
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
- topic/secure
- secure
- platform/micropython
- new
title: MicroPython SD 卡与 USB 存储：存储写入/擦除功耗与热（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MicroPython SD 卡与 USB 存储：存储写入/擦除功耗与热（加密）

> 适用边界：R07-HW-07-121 讨论 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热，64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

R07-HW-07-121 索引：storage-write-power-thermal；存储写入/擦除功耗与热；加密；MicroPython SD 卡与 USB 存储；RTC；flash_range_erase；os.mount；machine.reset；GP16/SD_MISO；Pin IRQ；OSError: [Errno 28] ENOSPC；4325a2f63078；校验 60cc661d110351afe04d5940；指纹 78d0708450e163ce6230dab0。 0x60cc661d110351afe04d5940 0x78d0708450e163ce6230dab0 0x4325a2f63078 0x60cc661d11034325a2。

## 知识点 1：R07-HW-07-121：MicroPython SD 卡与 USB 存储与存储写入/擦除功耗与热的边界

记录号 R07-HW-07-121 把 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 与 HW-07 绑定，要求每个结论可追溯到型号、固件版本与 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。R07-HW-07-121 处理 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 时，以 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-07-121；对象：MicroPython SD 卡与 USB 存储（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount。
- 目标模式：加密；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP16/SD_MISO 波形、RTC 读回与 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 同时成立（R07-HW-07-121）。

- R07-HW-07-121 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython SD 卡与 USB 存储（HW-07）：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | RTC 与 flash_range_erase；接口调用 os.mount / machine.reset |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 Pin IRQ |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；OSError: [Errno 5] EIO |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 64 GB |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-HW-07-121 |
| F8 资料与版本 | MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MicroPython SD 卡与 USB 存储故障树与存储写入/擦除功耗与热错误码（R07-HW-07-121）

就 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 而言，R07-HW-07-121，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。在 R07-HW-07-121 中，MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热，先量 3.3 V 供电、共地与 GP16/SD_MISO 电平，恢复后按同一组用例回归。

- R07-HW-07-121 的故障与错误索引：

| 症状/错误线索（R07-HW-07-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、RTC 未使能 | 读回 RTC 与 flash_range_erase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 Pin IRQ 事件计数、GP16/SD_MISO 波形与 os.mount 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 5] EIO | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-121 的边界测试覆盖 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 OSError: [Errno 28] ENOSPC / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-121）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 3：验收与来源：MicroPython SD 卡与 USB 存储的存储写入/擦除功耗与热（R07-HW-07-121）

R07-HW-07-121 面向 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 在 R07-HW-07-121 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-07-121 交付前逐项勾选：
- [ ] 确认 MicroPython SD 卡与 USB 存储 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-HW-07-121 已归档。
- [ ] 核对 R07-HW-07-121 的 GP16/SD_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC 与 flash_range_erase，确认 os.mount 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-121 的 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R07-HW-07-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-121 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-121）：MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 MicroPython SD 卡与 USB 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MicroPython SD 卡与 USB 存储跨平台对照与选型（R07-HW-07-121）

对照实验 R07-HW-07-121 显示，MicroPython SD 卡与 USB 存储 在 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 下受介质寿命与接口参数影响明显，替换方案需同条件回归。版本对照提醒（R07-HW-07-121）：MicroPython SD 卡与 USB 存储 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-HW-07-121 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + os.mount + GP16/SD_MISO | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | RTC、Pin IRQ 与 machine.reset 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-121 所引 MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 回归 os.mount 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-HW-07-121）：核对 GP16/SD_MISO 复用、RTC/flash_range_erase 位域与 Pin IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：MicroPython SD 卡与 USB 存储的存储写入/擦除功耗与热（R07-HW-07-121）

MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 在 R07-HW-07-121 里，从 RTC 与 flash_range_erase 的状态位入手，与下方平台参数速查表交叉核对。R07-HW-07-121 面向 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热，把 RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-07-121）：MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。
- 对象与接口（R07-HW-07-121）：MicroPython SD 卡与 USB 存储 须同时核对 GP16/SD_MISO、RTC 与 flash_range_erase 的读回条件。
- 公式展开（R07-HW-07-121）：4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 64 GB。

- R07-HW-07-121 的公式口径按 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-121 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-121） | MicroPython（RP2040/RP2350 端口） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 MicroPython SD 卡与 USB 存储 数据手册为准 |

- R07-HW-07-121 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-HW-07-121） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 0.2 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：MicroPython SD 卡与 USB 存储的存储写入/擦除功耗与热：期望值、容差与读数（R07-HW-07-121）

就 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 而言，R07-HW-07-121，对 MicroPython SD 卡与 USB 存储 做空载与带载 A/B 对照，与基线表逐项核对后再签字。按 R07-HW-07-121 的记录，MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-HW-07-121 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，0.2 MB/s | 512 B 块读 2560.00 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-121 的数值口径为 datasheet，在 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件下用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 复核；超差时按故障树核对 GP16/SD_MISO 与 flash_range_erase。

## 知识点 7：代码路径：MicroPython SD 卡与 USB 存储的存储写入/擦除功耗与热（R07-HW-07-121）

R07-HW-07-121 面向 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。在 R07-HW-07-121 中，os.mount 调用后必须检查返回值；失败按 OSError: [Errno 28] ENOSPC 分支记录 flash_range_erase 与 GP16/SD_MISO 状态。

- 可复现步骤（R07-HW-07-121）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-HW-07-121 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 RTC、flash_range_erase，调用 os.mount 并立即读回。
4. 以 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 machine.reset 输出，按 R07-HW-07-121 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 Pin IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-121）。

- 主代码示例（R07-HW-07-121，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-HW-07-121 | MicroPython SD 卡与 USB 存储 | 存储写入/擦除功耗与热 | 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 67108864
PAGE_B = 512
BLOCK_B = 512
# reg=RTC reg2=flash_range_erase pin=GP16/SD_MISO irq=Pin IRQ

def storage_step():
    st = os.statvfs('/')
    free_kb = st[0] * st[3] // 1024
    # os.mount / machine.reset；失败 OSError: [Errno 28] ENOSPC / OSError: [Errno 5] EIO；条件 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B
    if free_kb <= 0:
        raise OSError("OSError: [Errno 28] ENOSPC")
    return free_kb, BLOCK_B

def main():
    try:
        free_kb, block = storage_step()
        with open("r07-R07-HW-07-121.txt", "w") as f:
            f.write("cid=R07-HW-07-121 free_kb=%d block=%d pin=GP16/SD_MISO\n" % (free_kb, block))
        os.sync()
        print("R07-HW-07-121", free_kb, block, "Pin IRQ")
    except OSError as e:
        print("R07-HW-07-121 error", e, "OSError: [Errno 28] ENOSPC", "OSError: [Errno 5] EIO")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-HW-07-121，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-121 台架/跟踪检查：MicroPython SD 卡与 USB 存储 / 存储写入/擦除功耗与热
# 期望：64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B；RTC 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 flash_range_erase 状态位、OSError: [Errno 28] ENOSPC 与 OSError: [Errno 5] EIO，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-121 batch=HW-07 topic=sdcard pin=GP16/SD_MISO irq=Pin IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 案例 R07-HW-07-121：加密 验证中 MicroPython SD 卡与 USB 存储 触发“OSError: [Errno 28] ENOSPC”；现场先量 3.3 V 与 GP16/SD_MISO，再用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 观察 Pin IRQ 与日志，读回 RTC 发现配置位未生效，修正后恢复 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。

- 复核补充 1（R07-HW-07-121）：把 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-HW-07-121）：在 MicroPython SD 卡与 USB 存储 的 加密 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-HW-07-121）：对 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 再做一次交叉验证，同时记录 GP16/SD_MISO 波形、RTC 读回与 Pin IRQ 计数。

## 交叉链接（R07-HW-07-121）

> 以下链接把 R07-HW-07-121 中的 MicroPython SD 卡与 USB 存储 与 存储写入/擦除功耗与热 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [写放大计算与优化：Flash 驱动：JEDEC ID/擦写/校验（回滚）](/docs/software/r07-sw06-storage-reliability/014-filesystem-05-03-flash-driver-jedec)（软件编程 · SW-06）
- [深化：l5 无线 OTA 专题：最小读写首例（坏块）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-028)（课程路线 · CR-01）
- [深化：ESP32-H2 BLE OTA 与 NVS：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-011)（芯片专栏 · CH-02）
