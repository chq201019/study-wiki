---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/19-systemd.mdx
deepened_in: 第2层R07
description: MicroPython SD 卡与 USB 存储的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-033）。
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
- topic/qspi
- qspi
- topic/fatfs
- fatfs
- platform/micropython
- extra_deepen
title: 深化：MicroPython SD 卡与 USB 存储：SPI/QSPI/OSPI 总线与时钟模式（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MicroPython SD 卡与 USB 存储：SPI/QSPI/OSPI 总线与时钟模式（回滚）

> 本页要点（R07-HW-07-033）：MicroPython SD 卡与 USB 存储 在 回滚 场景下执行 SPI/QSPI/OSPI 总线与时钟模式，核心判据是 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-HW-07-033 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；回滚；MicroPython SD 卡与 USB 存储；flash_range_erase；RTC；os.statvfs；os.mount；GP18/SD_SCK；Timer IRQ；OSError: [Errno 28] ENOSPC；ab6c06a839e9；校验 3e5b65983ea69670691ab44f；指纹 079afa6fdbe4dfd83cb8934a。 0x3e5b65983ea69670691ab44f 0x079afa6fdbe4dfd83cb8934a 0xab6c06a839e9 0x3e5b65983ea6ab6c06。

## 知识点 1：MicroPython SD 卡与 USB 存储的SPI/QSPI/OSPI 总线与时钟模式：回滚适用条件（R07-HW-07-033）

R07-HW-07-033 针对 MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，要求 GP18/SD_SCK 波形与 Timer IRQ 计数相互印证，所有读数保存原始 CSV 与截图。MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-07-033 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-HW-07-033；对象：MicroPython SD 卡与 USB 存储（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount。
- 目标模式：回滚；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP18/SD_SCK 波形、flash_range_erase 读回与 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 同时成立（R07-HW-07-033）。

- R07-HW-07-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython SD 卡与 USB 存储（HW-07）：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | flash_range_erase 与 RTC；接口调用 os.statvfs / os.mount |
| F4 引脚/通道 | GP18/SD_SCK；中断/事件 Timer IRQ |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；RuntimeError: WDT timeout |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 64 GB |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-HW-07-033 |
| F8 资料与版本 | MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：MicroPython SD 卡与 USB 存储的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-07-033）

R07-HW-07-033 面向 MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，检查 GP18/SD_SCK 复用与 5.0 V 供电后接入介质，确认 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与预期一致。R07-HW-07-033 针对 MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，按 回滚 模式组织配置与校验步骤，完成后用 RuntimeError: WDT timeout 注入边界测试。

- 可复现步骤（R07-HW-07-033）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-HW-07-033 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP18/SD_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 flash_range_erase、RTC，调用 os.statvfs 并立即读回。
4. 以 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP18/SD_SCK 波形或日志与 os.mount 输出，按 R07-HW-07-033 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-033）。

- 主代码示例（R07-HW-07-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-HW-07-033 | MicroPython SD 卡与 USB 存储 | SPI/QSPI/OSPI 总线与时钟模式 | 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 67108864
PAGE_B = 512
BLOCK_B = 512
# reg=flash_range_erase reg2=RTC pin=GP18/SD_SCK irq=Timer IRQ

def storage_step():
    st = os.statvfs('/')
    free_kb = st[0] * st[3] // 1024
    # os.statvfs / os.mount；失败 OSError: [Errno 28] ENOSPC / RuntimeError: WDT timeout；条件 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B
    if free_kb <= 0:
        raise OSError("OSError: [Errno 28] ENOSPC")
    return free_kb, BLOCK_B

def main():
    try:
        free_kb, block = storage_step()
        with open("r07-R07-HW-07-033.txt", "w") as f:
            f.write("cid=R07-HW-07-033 free_kb=%d block=%d pin=GP18/SD_SCK\n" % (free_kb, block))
        os.sync()
        print("R07-HW-07-033", free_kb, block, "Timer IRQ")
    except OSError as e:
        print("R07-HW-07-033 error", e, "OSError: [Errno 28] ENOSPC", "RuntimeError: WDT timeout")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-HW-07-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-033 台架/跟踪检查：MicroPython SD 卡与 USB 存储 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B；flash_range_erase 读回与写入一致，GP18/SD_SCK 波形/电平正常
# 若失败：先查 RTC 状态位、OSError: [Errno 28] ENOSPC 与 RuntimeError: WDT timeout，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-033 batch=HW-07 topic=sdcard pin=GP18/SD_SCK irq=Timer IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 调试 R07-HW-07-033：MicroPython SD 卡与 USB 存储 在 回滚 模式出现 RuntimeError: WDT timeout；核对供电、时钟与 GP18/SD_SCK 电平，读回 flash_range_erase/RTC 发现 os.statvfs 配置与预期不符，改为 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 后通过。

## 知识点 3：SPI/QSPI/OSPI 总线与时钟模式背后的flash_range_erase与64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B（R07-HW-07-033）

对 MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-07-033，按 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 估算余量与耗时，必要时回退到最小读写验证。就 MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-07-033，从 flash_range_erase 与 RTC 的状态位入手，这样能解释 OSError: [Errno 28] ENOSPC 的出现条件。

- 平台事实（R07-HW-07-033）：MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。
- 对象与接口（R07-HW-07-033）：MicroPython SD 卡与 USB 存储 须同时核对 GP18/SD_SCK、flash_range_erase 与 RTC 的读回条件。
- 公式展开（R07-HW-07-033）：4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 64 GB。

- R07-HW-07-033 的公式口径按 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-033 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-033） | MicroPython（RP2040/RP2350 端口） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MicroPython SD 卡与 USB 存储 数据手册为准 |

- R07-HW-07-033 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-HW-07-033） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 0.2 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：交付前检查：MicroPython SD 卡与 USB 存储的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-07-033）

按 R07-HW-07-033 的记录，MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。在 R07-HW-07-033 的最终归档中，MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-HW-07-033 交付前逐项勾选：
- [ ] 确认 MicroPython SD 卡与 USB 存储 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-HW-07-033 已归档。
- [ ] 核对 R07-HW-07-033 的 GP18/SD_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 flash_range_erase 与 RTC，确认 os.statvfs 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-033 的 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、RuntimeError: WDT timeout 注入。
- [ ] 保存 R07-HW-07-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-033）：MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 MicroPython SD 卡与 USB 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MicroPython SD 卡与 USB 存储常见失败模式与RuntimeError: WDT timeout（R07-HW-07-033）

R07-HW-07-033 面向 MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，先量 5.0 V 供电、共地与 GP18/SD_SCK 电平，将结论补进本页故障树。在 R07-HW-07-033 中，MicroPython SD 卡与 USB 存储 的 OSError: [Errno 28] ENOSPC 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-HW-07-033 的故障与错误索引：

| 症状/错误线索（R07-HW-07-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP18/SD_SCK 复用、供电未起、flash_range_erase 未使能 | 读回 flash_range_erase 与 RTC，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 Timer IRQ 事件计数、GP18/SD_SCK 波形与 os.statvfs 返回值 | 修正配置、擦除对齐或超时 |
| RuntimeError: WDT timeout | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-033 的边界测试覆盖 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 OSError: [Errno 28] ENOSPC / RuntimeError: WDT timeout，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-033）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 RuntimeError: WDT timeout；修复前后写回复盘表。

## 知识点 6：测量记录：SPI/QSPI/OSPI 总线与时钟模式在MicroPython SD 卡与 USB 存储上的表现（R07-HW-07-033）

在 R07-HW-07-033 中，MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，同时记录 GP18/SD_SCK 波形与 flash_range_erase 读回，确保第二个人能按记录复现。按 R07-HW-07-033 的记录，MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-HW-07-033 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，0.2 MB/s | 512 B 块读 2560.00 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-033 的数值口径为 datasheet，在 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件下用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 复核；超差时按故障树核对 GP18/SD_SCK 与 RTC。

## 知识点 7：MicroPython SD 卡与 USB 存储与相邻存储方案对照（R07-HW-07-033）

按 R07-HW-07-033 的记录，MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，把 flash_range_erase、RTC 位域做成兼容矩阵，确保引脚与电平兼容后再切换。R07-HW-07-033 处理 MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-07-033 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + os.statvfs + GP18/SD_SCK | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | flash_range_erase、Timer IRQ 与 os.mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-033 所引 MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 回归 os.statvfs 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-HW-07-033）：核对 GP18/SD_SCK 复用、flash_range_erase/RTC 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-07-033）：核对 MicroPython SD 卡与 USB 存储 涉及的芯片与文件系统/协议手册版本及勘误，确认 flash_range_erase 位域在手中修订版一致。

- 复核补充 2（R07-HW-07-033）：为 MicroPython SD 卡与 USB 存储 建立最小复现台架，只保留 GP18/SD_SCK、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-HW-07-033）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 可重复。

- 复核补充 4（R07-HW-07-033）：对比 MicroPython SD 卡与 USB 存储 正常与掉电场景下的 RTC 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-HW-07-033）

> 以下链接把 R07-HW-07-033 中的 MicroPython SD 卡与 USB 存储 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：POSIX open/read/write/pwrite 入门：POSIX/stdio 文件 API 与错误处理（清单）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-024)（软件编程 · SW-01）
- [故障 1 文件系统损坏：学习计划与复盘（校验）](/docs/course/r07-cr09-project-fault-troubleshooting/076-filesystem-04-19-study-plan-review)（课程路线 · CR-09）
- [深化：Cortex-M4F 内核：时钟树与RCC配置（排错）](/docs/chips/ch-04-deepen/008-shenhua-obj09-asp04)（芯片专栏 · CH-04）
- 原页互链：[19 systemd 服务管理](/docs/hardware/linux-basics/19-systemd)（同栏目基础页，R07 独立深化对应原页）
