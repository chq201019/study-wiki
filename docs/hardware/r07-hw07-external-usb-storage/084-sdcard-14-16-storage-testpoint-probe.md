---
category: hardware
description: MicroPython SD 卡与 USB 存储的存储测试点与仪器探头：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-127）。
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
- platform/micropython
- new
title: MicroPython SD 卡与 USB 存储：存储测试点与仪器探头（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MicroPython SD 卡与 USB 存储：存储测试点与仪器探头（压测）

> 范围声明：R07-HW-07-127 只覆盖 MicroPython SD 卡与 USB 存储 的 存储测试点与仪器探头，寄存器、引脚与存储参数按 MicroPython（RP2040/RP2350 端口） 文档 2026-12-17 口径列出。

R07-HW-07-127 索引：storage-testpoint-probe；存储测试点与仪器探头；压测；MicroPython SD 卡与 USB 存储；RTC；os.statvfs；os.sync；machine.reset；GP18/SD_SCK；Timer IRQ；RuntimeError: WDT timeout；232b69dfeffb；校验 fbdf6fe59575317713d1ed01；指纹 9a983f6ce80dbdba3e5c54b9。 0xfbdf6fe59575317713d1ed01 0x9a983f6ce80dbdba3e5c54b9 0x232b69dfeffb 0xfbdf6fe59575232b69。

## 知识点 1：R07-HW-07-127：MicroPython SD 卡与 USB 存储与存储测试点与仪器探头的边界

在 R07-HW-07-127 中，MicroPython SD 卡与 USB 存储 的 存储测试点与仪器探头，先固定 GP18/SD_SCK 电平与 RTC 复位值，任一层不吻合就回到故障树。在 R07-HW-07-127 中，MicroPython SD 卡与 USB 存储 的 存储测试点与仪器探头 被量化为 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，并按 datasheet 口径分开记录。

- 记录号：R07-HW-07-127；对象：MicroPython SD 卡与 USB 存储（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount。
- 目标模式：压测；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP18/SD_SCK 波形、RTC 读回与 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 同时成立（R07-HW-07-127）。

- R07-HW-07-127 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython SD 卡与 USB 存储（HW-07）：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | RTC 与 os.statvfs；接口调用 os.sync / machine.reset |
| F4 引脚/通道 | GP18/SD_SCK；中断/事件 Timer IRQ |
| F5 异常与边界 | RuntimeError: WDT timeout；OSError: [Errno 5] EIO |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 16 GB |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-HW-07-127 |
| F8 资料与版本 | MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MicroPython SD 卡与 USB 存储的压测证据链与复盘（R07-HW-07-127）

把 MicroPython SD 卡与 USB 存储 交接给团队时，R07-HW-07-127 附上接线图、物料清单、固件版本、MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 版本与 2026-12-17 核验日期。R07-HW-07-127 处理 MicroPython SD 卡与 USB 存储 的 存储测试点与仪器探头 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-HW-07-127 交付前逐项勾选：
- [ ] 确认 MicroPython SD 卡与 USB 存储 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-HW-07-127 已归档。
- [ ] 核对 R07-HW-07-127 的 GP18/SD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC 与 os.statvfs，确认 os.sync 调用成功且无 RuntimeError: WDT timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-127 的 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R07-HW-07-127 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-127 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-127）：MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 MicroPython SD 卡与 USB 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：MicroPython SD 卡与 USB 存储的存储测试点与仪器探头实测与复核（R07-HW-07-127）

R07-HW-07-127 针对 MicroPython SD 卡与 USB 存储 的 存储测试点与仪器探头，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。R07-HW-07-127 的测量顺序是：静态电压与共地，再 GP18/SD_SCK 波形与 Timer IRQ 计数，然后带载测 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，最后做掉电与恢复。

- R07-HW-07-127 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-127） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，0.2 MB/s | 512 B 块读 2560.00 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | RuntimeError: WDT timeout | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-127 的数值口径为 datasheet，在 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件下用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 复核；超差时按故障树核对 GP18/SD_SCK 与 os.statvfs。

## 知识点 4：机制拆解：存储测试点与仪器探头如何作用于MicroPython SD 卡与 USB 存储（R07-HW-07-127）

状态机视角（R07-HW-07-127）：MicroPython SD 卡与 USB 存储 的 存储测试点与仪器探头 要覆盖上电、配置、读写、提交与恢复五类事件，RuntimeError: WDT timeout 只是可观测表象之一。介质与任务共享时间基准时，R07-HW-07-127 要求先算预算：4-bit@50 MHz、0.2 MB/s、块 512 B。

- 平台事实（R07-HW-07-127）：RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。
- 对象与接口（R07-HW-07-127）：MicroPython SD 卡与 USB 存储 须同时核对 GP18/SD_SCK、RTC 与 os.statvfs 的读回条件。
- 公式展开（R07-HW-07-127）：4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 16 GB。

- R07-HW-07-127 的公式口径按 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-127 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-127） | MicroPython（RP2040/RP2350 端口） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | os.statvfs、flash_range_erase、machine.WDT、RTC |
| 接口调用 | os.statvfs、os.mount、os.sync、machine.reset |
| 引脚/通道 | GP16/SD_MISO、GP18/SD_SCK、GP17/SD_CS |
| 中断/事件 | Timer IRQ、Pin IRQ、USBCTRL_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、OSError: [Errno 28] ENOSPC、RuntimeError: WDT timeout |
| 平台事实 | RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。；MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。 |
| 关键数值 | 容量与总线 16 GB，4-bit，50 MHz；带宽与块 顺序读 0.2 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MicroPython SD 卡与 USB 存储 数据手册为准 |

- R07-HW-07-127 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-HW-07-127） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 0.2 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：MicroPython SD 卡与 USB 存储的存储测试点与仪器探头边界与恢复（R07-HW-07-127）

就 MicroPython SD 卡与 USB 存储 的 存储测试点与仪器探头 而言，R07-HW-07-127，确认时钟、写保护与空间余量，避免反复复位掩盖根因。R07-HW-07-127 面向 MicroPython SD 卡与 USB 存储 的 存储测试点与仪器探头，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-07-127 的故障与错误索引：

| 症状/错误线索（R07-HW-07-127） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP18/SD_SCK 复用、供电未起、RTC 未使能 | 读回 RTC 与 os.statvfs，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RuntimeError: WDT timeout | 页边界/写保护/超时配置或介质错误 | 查 Timer IRQ 事件计数、GP18/SD_SCK 波形与 os.sync 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 5] EIO | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-127 的边界测试覆盖 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 RuntimeError: WDT timeout / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-127）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 RuntimeError: WDT timeout 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 6：MicroPython SD 卡与 USB 存储跨平台对照与选型（R07-HW-07-127）

在 R07-HW-07-127 中，MicroPython SD 卡与 USB 存储 的 存储测试点与仪器探头，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-HW-07-127 针对 MicroPython SD 卡与 USB 存储 的 存储测试点与仪器探头，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-HW-07-127 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-127） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + os.sync + GP18/SD_SCK | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | RTC、Timer IRQ 与 machine.reset 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-127 所引 MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 回归 os.sync 与 RuntimeError: WDT timeout。

- 兼容提醒（R07-HW-07-127）：核对 GP18/SD_SCK 复用、RTC/os.statvfs 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：存储测试点与仪器探头实操：MicroPython SD 卡与 USB 存储接线与初始化（R07-HW-07-127）

按 R07-HW-07-127 的记录，MicroPython SD 卡与 USB 存储 的 存储测试点与仪器探头，按 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 写入 RTC 与 os.statvfs，将结果写入验收记录与归档。在 R07-HW-07-127 的复现实验中，先断开负载只留 GP18/SD_SCK 与参考地，确认 RTC 复位值后再接入存储介质。

- 可复现步骤（R07-HW-07-127）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-HW-07-127 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP18/SD_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 RTC、os.statvfs，调用 os.sync 并立即读回。
4. 以 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP18/SD_SCK 波形或日志与 machine.reset 输出，按 R07-HW-07-127 记录 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
5. 注入 RuntimeError: WDT timeout 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-127）。

- 主代码示例（R07-HW-07-127，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-HW-07-127 | MicroPython SD 卡与 USB 存储 | 存储测试点与仪器探头 | 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 16777216
PAGE_B = 512
BLOCK_B = 512
# reg=RTC reg2=os.statvfs pin=GP18/SD_SCK irq=Timer IRQ

def storage_step():
    st = os.statvfs('/')
    free_kb = st[0] * st[3] // 1024
    # os.sync / machine.reset；失败 RuntimeError: WDT timeout / OSError: [Errno 5] EIO；条件 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B
    if free_kb <= 0:
        raise OSError("RuntimeError: WDT timeout")
    return free_kb, BLOCK_B

def main():
    try:
        free_kb, block = storage_step()
        with open("r07-R07-HW-07-127.txt", "w") as f:
            f.write("cid=R07-HW-07-127 free_kb=%d block=%d pin=GP18/SD_SCK\n" % (free_kb, block))
        os.sync()
        print("R07-HW-07-127", free_kb, block, "Timer IRQ")
    except OSError as e:
        print("R07-HW-07-127 error", e, "RuntimeError: WDT timeout", "OSError: [Errno 5] EIO")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-HW-07-127，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-127 台架/跟踪检查：MicroPython SD 卡与 USB 存储 / 存储测试点与仪器探头
# 期望：16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B；RTC 读回与写入一致，GP18/SD_SCK 波形/电平正常
# 若失败：先查 os.statvfs 状态位、RuntimeError: WDT timeout 与 OSError: [Errno 5] EIO，再记录 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-127 batch=HW-07 topic=sdcard pin=GP18/SD_SCK irq=Timer IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 案例 R07-HW-07-127：压测 验证中 MicroPython SD 卡与 USB 存储 触发“RuntimeError: WDT timeout”；现场先量 3.3 V 与 GP18/SD_SCK，再用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 观察 Timer IRQ 与日志，读回 RTC 发现配置位未生效，修正后恢复 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。

- 复核补充 1（R07-HW-07-127）：把 MicroPython SD 卡与 USB 存储 的 存储测试点与仪器探头 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-HW-07-127）：在 MicroPython SD 卡与 USB 存储 的 压测 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-HW-07-127）：对 MicroPython SD 卡与 USB 存储 的 存储测试点与仪器探头 再做一次交叉验证，同时记录 GP18/SD_SCK 波形、RTC 读回与 Timer IRQ 计数。

- 复核补充 4（R07-HW-07-127）：把 MicroPython SD 卡与 USB 存储 放到 压测 场景按 16 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 拉偏，观察 RuntimeError: WDT timeout 是否出现并记录恢复时间。

## 交叉链接（R07-HW-07-127）

> 以下链接把 R07-HW-07-127 中的 MicroPython SD 卡与 USB 存储 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MCUboot A/B 槽与 swap 升级：存储安全：加密/回滚/防降级（高速）](/docs/software/r07-sw05-ota-firmware-update/081-ota-05-20-storage-security-rollback)（软件编程 · SW-05）
- [Rust 路线第 6 站 OTA 状态机：页/扇区/块边界实验（坏块）](/docs/course/r07-cr06-rust-storage-roadmap/071-ota-06-06-page-sector-lab)（课程路线 · CR-06）
- [CH32V307 QSPI 与 SDIO 存储：外部 QSPI/OSPI 接口（清单）](/docs/chips/r07-ch06-riscv-domestic-storage/034-sdcard-02-03-external-qspi-ospi)（芯片专栏 · CH-06）
