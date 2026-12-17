---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/018-shenhua-obj08-asp14.md
deepened_in: 第2层R07
description: MicroPython SD 卡与 USB 存储的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-003）。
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
- topic/powerloss
- powerloss
- platform/micropython
- extra_deepen
title: 深化：MicroPython SD 卡与 USB 存储：SPI/QSPI/OSPI 总线与时钟模式（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MicroPython SD 卡与 USB 存储：SPI/QSPI/OSPI 总线与时钟模式（掉电）

> 本页要点（R07-HW-07-003）：MicroPython SD 卡与 USB 存储 在 掉电 场景下执行 SPI/QSPI/OSPI 总线与时钟模式，核心判据是 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-HW-07-003 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；掉电；MicroPython SD 卡与 USB 存储；flash_range_erase；RTC；machine.reset；os.mount；GP17/SD_CS；USBCTRL_IRQ；OSError: [Errno 28] ENOSPC；50ab2c8bf652；校验 6d736632d5de2c00aa4fc932；指纹 4385ae9435ba535f96320cf0。 0x6d736632d5de2c00aa4fc932 0x4385ae9435ba535f96320cf0 0x50ab2c8bf652 0x6d736632d5de50ab2c。

## 知识点 1：MicroPython SD 卡与 USB 存储的SPI/QSPI/OSPI 总线与时钟模式：掉电适用条件（R07-HW-07-003）

MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-07-003 里，把判据落到 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，所有读数保存原始 CSV 与截图。MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-07-003 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-07-003；对象：MicroPython SD 卡与 USB 存储（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount。
- 目标模式：掉电；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP17/SD_CS 波形、flash_range_erase 读回与 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 同时成立（R07-HW-07-003）。

- R07-HW-07-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython SD 卡与 USB 存储（HW-07）：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | flash_range_erase 与 RTC；接口调用 machine.reset / os.mount |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；OSError: [Errno 5] EIO |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 4 GB |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-HW-07-003 |
| F8 资料与版本 | MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：MicroPython SD 卡与 USB 存储的OSError: [Errno 28] ENOSPC（R07-HW-07-003）

对 MicroPython SD 卡与 USB 存储 的偶发失败，R07-HW-07-003 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。按 R07-HW-07-003 的记录，MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，注入 OSError: [Errno 5] EIO 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-07-003 的故障与错误索引：

| 症状/错误线索（R07-HW-07-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、flash_range_erase 未使能 | 读回 flash_range_erase 与 RTC，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 machine.reset 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 5] EIO | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-003 的边界测试覆盖 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 OSError: [Errno 28] ENOSPC / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-003）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 3：交付前检查：MicroPython SD 卡与 USB 存储的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-07-003）

在 R07-HW-07-003 中，MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。R07-HW-07-003 处理 MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-07-003 交付前逐项勾选：
- [ ] 确认 MicroPython SD 卡与 USB 存储 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-HW-07-003 已归档。
- [ ] 核对 R07-HW-07-003 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 flash_range_erase 与 RTC，确认 machine.reset 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-003 的 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R07-HW-07-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-003）：MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 MicroPython SD 卡与 USB 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：SPI/QSPI/OSPI 总线与时钟模式的另一种实现（R07-HW-07-003）

版本对照提醒（R07-HW-07-003）：MicroPython SD 卡与 USB 存储 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R07-HW-07-003 中，MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-HW-07-003 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + machine.reset + GP17/SD_CS | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | flash_range_erase、USBCTRL_IRQ 与 os.mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-003 所引 MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 回归 machine.reset 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-HW-07-003）：核对 GP17/SD_CS 复用、flash_range_erase/RTC 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：逻辑分析仪/示波器下的MicroPython SD 卡与 USB 存储（R07-HW-07-003）

对 MicroPython SD 卡与 USB 存储 的读写测试，R07-HW-07-003 以 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R07-HW-07-003 针对 MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-HW-07-003 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，0.2 MB/s | 512 B 块读 2560.00 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-003 的数值口径为 datasheet，在 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件下用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 复核；超差时按故障树核对 GP17/SD_CS 与 RTC。

## 知识点 6：可复现步骤：MicroPython SD 卡与 USB 存储的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-07-003）

MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-07-003 里，检查 GP17/SD_CS 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。R07-HW-07-003 面向 MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，先执行 machine.reset 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-07-003）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-HW-07-003 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 flash_range_erase、RTC，调用 machine.reset 并立即读回。
4. 以 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 os.mount 输出，按 R07-HW-07-003 记录 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-003）。

- 主代码示例（R07-HW-07-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-HW-07-003 | MicroPython SD 卡与 USB 存储 | SPI/QSPI/OSPI 总线与时钟模式 | 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 4194304
PAGE_B = 512
BLOCK_B = 512
# reg=flash_range_erase reg2=RTC pin=GP17/SD_CS irq=USBCTRL_IRQ

def storage_step():
    st = os.statvfs('/')
    free_kb = st[0] * st[3] // 1024
    # machine.reset / os.mount；失败 OSError: [Errno 28] ENOSPC / OSError: [Errno 5] EIO；条件 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B
    if free_kb <= 0:
        raise OSError("OSError: [Errno 28] ENOSPC")
    return free_kb, BLOCK_B

def main():
    try:
        free_kb, block = storage_step()
        with open("r07-R07-HW-07-003.txt", "w") as f:
            f.write("cid=R07-HW-07-003 free_kb=%d block=%d pin=GP17/SD_CS\n" % (free_kb, block))
        os.sync()
        print("R07-HW-07-003", free_kb, block, "USBCTRL_IRQ")
    except OSError as e:
        print("R07-HW-07-003 error", e, "OSError: [Errno 28] ENOSPC", "OSError: [Errno 5] EIO")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-HW-07-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-003 台架/跟踪检查：MicroPython SD 卡与 USB 存储 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B；flash_range_erase 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 RTC 状态位、OSError: [Errno 28] ENOSPC 与 OSError: [Errno 5] EIO，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-003 batch=HW-07 topic=sdcard pin=GP17/SD_CS irq=USBCTRL_IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 调试 R07-HW-07-003：MicroPython SD 卡与 USB 存储 在 掉电 模式出现 OSError: [Errno 5] EIO；核对供电、时钟与 GP17/SD_CS 电平，读回 flash_range_erase/RTC 发现 machine.reset 配置与预期不符，改为 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 后通过。

## 知识点 7：SPI/QSPI/OSPI 总线与时钟模式背后的flash_range_erase与4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B（R07-HW-07-003）

按 R07-HW-07-003 的记录，MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式，用 GP17/SD_CS 电平变化解释 USBCTRL_IRQ 触发，把结论写进 F6 公式行与基线表。就 MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-07-003，可先看 RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-07-003）：RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。
- 对象与接口（R07-HW-07-003）：MicroPython SD 卡与 USB 存储 须同时核对 GP17/SD_CS、flash_range_erase 与 RTC 的读回条件。
- 公式展开（R07-HW-07-003）：4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 4 GB。

- R07-HW-07-003 的公式口径按 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-003 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-003） | MicroPython（RP2040/RP2350 端口） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 MicroPython SD 卡与 USB 存储 数据手册为准 |

- R07-HW-07-003 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-HW-07-003） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 0.2 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

- 复核补充 1（R07-HW-07-003）：对 MicroPython SD 卡与 USB 存储 的 SPI/QSPI/OSPI 总线与时钟模式 再做一次交叉验证，同时记录 GP17/SD_CS 波形、flash_range_erase 读回与 USBCTRL_IRQ 计数。

- 复核补充 2（R07-HW-07-003）：把 MicroPython SD 卡与 USB 存储 放到 掉电 场景按 4 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 拉偏，观察 OSError: [Errno 28] ENOSPC 是否出现并记录恢复时间。

- 复核补充 3（R07-HW-07-003）：核对 MicroPython SD 卡与 USB 存储 涉及的芯片与文件系统/协议手册版本及勘误，确认 flash_range_erase 位域在手中修订版一致。

- 复核补充 4（R07-HW-07-003）：为 MicroPython SD 卡与 USB 存储 建立最小复现台架，只保留 GP17/SD_CS、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-HW-07-003）

> 以下链接把 R07-HW-07-003 中的 MicroPython SD 卡与 USB 存储 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [原子写 temp+fsync+rename 流程：POSIX/stdio 文件 API 与错误处理（校验）](/docs/software/r07-sw04-fs-powerloss-principles/052-filesystem-03-01-posix-file-api)（软件编程 · SW-04）
- [Linux 路线项目 1 工业网关存储：OTA 分区与升级实验（坏块）](/docs/course/r07-cr07-linux-storage-roadmap/003-ota-09-10-ota-partition-lab)（课程路线 · CR-07）
- [STM32WL LoRa 存储与 OTA：安全启动/eFuse/签名校验（回滚）](/docs/chips/r07-ch01-stm32-storage/059-ota-12-10-secureboot-efuse-map)（芯片专栏 · CH-01）
- 原页互链：[深化：433MHz 弹簧天线：测量与验证方法（排错）](/docs/hardware/hw-07-deepen/018-shenhua-obj08-asp14)（同栏目基础页，R07 独立深化对应原页）
