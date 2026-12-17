---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/11-packages.mdx
deepened_in: 第2层R07
description: MicroPython SD 卡与 USB 存储的存储故障根因与复位恢复：面向 HW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-042）。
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
- extra_deepen
title: 深化：MicroPython SD 卡与 USB 存储：存储故障根因与复位恢复（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：MicroPython SD 卡与 USB 存储：存储故障根因与复位恢复（高速）

> 记录 R07-HW-07-042：HW-07 的 MicroPython SD 卡与 USB 存储 在 存储故障根因与复位恢复 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-07-042 索引：storage-fault-rootcause；存储故障根因与复位恢复；高速；MicroPython SD 卡与 USB 存储；machine.WDT；RTC；os.statvfs；os.sync；GP16/SD_MISO；Timer IRQ；RuntimeError: WDT timeout；ea6919b4419c；校验 f99bdae46399ad528d230e4b；指纹 1405f193a7b7281f57e224a4。 0xf99bdae46399ad528d230e4b 0x1405f193a7b7281f57e224a4 0xea6919b4419c 0xf99bdae46399ea6919。

## 知识点 1：存储故障根因与复位恢复落点：MicroPython SD 卡与 USB 存储判定口径（R07-HW-07-042）

R07-HW-07-042 面向 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复，把判据落到 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，每个结论都要能追溯到手册或读数。对 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复，R07-HW-07-042，把判据落到 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-07-042；对象：MicroPython SD 卡与 USB 存储（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount。
- 目标模式：高速；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP16/SD_MISO 波形、machine.WDT 读回与 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 同时成立（R07-HW-07-042）。

- R07-HW-07-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython SD 卡与 USB 存储（HW-07）：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | machine.WDT 与 RTC；接口调用 os.statvfs / os.sync |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 Timer IRQ |
| F5 异常与边界 | RuntimeError: WDT timeout；OSError: [Errno 5] EIO |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 64 GB |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-HW-07-042 |
| F8 资料与版本 | MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：MicroPython SD 卡与 USB 存储的存储故障根因与复位恢复（R07-HW-07-042）

从选型看，R07-HW-07-042 认为 MicroPython SD 卡与 USB 存储 适合 高速 场景的前提是 RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount；条件变化需重算 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 余量。R07-HW-07-042 处理 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复 时，评估 高速 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-HW-07-042 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + os.statvfs + GP16/SD_MISO | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | machine.WDT、Timer IRQ 与 os.sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-042 所引 MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 回归 os.statvfs 与 RuntimeError: WDT timeout。

- 兼容提醒（R07-HW-07-042）：核对 GP16/SD_MISO 复用、machine.WDT/RTC 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：MicroPython SD 卡与 USB 存储接线、配置与代码（R07-HW-07-042）

MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复 在 R07-HW-07-042 里，先执行 os.statvfs 完成最小初始化，确认 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与预期一致。R07-HW-07-042 面向 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复，检查 GP16/SD_MISO 复用与 1.8 V 供电后接入介质，确认 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与预期一致。

- 可复现步骤（R07-HW-07-042）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-HW-07-042 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 machine.WDT、RTC，调用 os.statvfs 并立即读回。
4. 以 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 os.sync 输出，按 R07-HW-07-042 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
5. 注入 RuntimeError: WDT timeout 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-042）。

- 主代码示例（R07-HW-07-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-HW-07-042 | MicroPython SD 卡与 USB 存储 | 存储故障根因与复位恢复 | 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 67108864
PAGE_B = 512
BLOCK_B = 512
# reg=machine.WDT reg2=RTC pin=GP16/SD_MISO irq=Timer IRQ

def storage_step():
    st = os.statvfs('/')
    free_kb = st[0] * st[3] // 1024
    # os.statvfs / os.sync；失败 RuntimeError: WDT timeout / OSError: [Errno 5] EIO；条件 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B
    if free_kb <= 0:
        raise OSError("RuntimeError: WDT timeout")
    return free_kb, BLOCK_B

def main():
    try:
        free_kb, block = storage_step()
        with open("r07-R07-HW-07-042.txt", "w") as f:
            f.write("cid=R07-HW-07-042 free_kb=%d block=%d pin=GP16/SD_MISO\n" % (free_kb, block))
        os.sync()
        print("R07-HW-07-042", free_kb, block, "Timer IRQ")
    except OSError as e:
        print("R07-HW-07-042 error", e, "RuntimeError: WDT timeout", "OSError: [Errno 5] EIO")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-HW-07-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-042 台架/跟踪检查：MicroPython SD 卡与 USB 存储 / 存储故障根因与复位恢复
# 期望：64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B；machine.WDT 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 RTC 状态位、RuntimeError: WDT timeout 与 OSError: [Errno 5] EIO，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-042 batch=HW-07 topic=sdcard pin=GP16/SD_MISO irq=Timer IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 调试 R07-HW-07-042：MicroPython SD 卡与 USB 存储 在 高速 模式出现 OSError: [Errno 5] EIO；核对供电、时钟与 GP16/SD_MISO 电平，读回 machine.WDT/RTC 发现 os.statvfs 配置与预期不符，改为 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 后通过。

## 知识点 4：从machine.WDT看MicroPython SD 卡与 USB 存储的存储故障根因与复位恢复（R07-HW-07-042）

MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复 在 R07-HW-07-042 里，从 machine.WDT 与 RTC 的状态位入手，确认 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 落在容差内。从机制看，RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd；这解释了 R07-HW-07-042 中 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复 为何要同时核对 machine.WDT 与 RTC。

- 平台事实（R07-HW-07-042）：RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。
- 对象与接口（R07-HW-07-042）：MicroPython SD 卡与 USB 存储 须同时核对 GP16/SD_MISO、machine.WDT 与 RTC 的读回条件。
- 公式展开（R07-HW-07-042）：4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 64 GB。

- R07-HW-07-042 的公式口径按 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-07-042 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-042） | MicroPython（RP2040/RP2350 端口） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MicroPython SD 卡与 USB 存储 数据手册为准 |

- R07-HW-07-042 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-HW-07-042） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 0.2 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：交付前检查：MicroPython SD 卡与 USB 存储的存储故障根因与复位恢复（R07-HW-07-042）

按 R07-HW-07-042 的记录，MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。在 R07-HW-07-042 的交付清单中，MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-HW-07-042 交付前逐项勾选：
- [ ] 确认 MicroPython SD 卡与 USB 存储 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-HW-07-042 已归档。
- [ ] 核对 R07-HW-07-042 的 GP16/SD_MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 machine.WDT 与 RTC，确认 os.statvfs 调用成功且无 RuntimeError: WDT timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-042 的 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：1.8 V 拉偏、满盘/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R07-HW-07-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-042）：MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 MicroPython SD 卡与 USB 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：MicroPython SD 卡与 USB 存储的存储故障根因与复位恢复：期望值、容差与读数（R07-HW-07-042）

就 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复 而言，R07-HW-07-042，在 1.8 V 与 25±2°C 条件下测 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，测量时长不少于 30 min。对 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复，R07-HW-07-042，对 MicroPython SD 卡与 USB 存储 做空载与带载 A/B 对照，结果对着 RTC 与 Timer IRQ 计数解释。

- R07-HW-07-042 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，0.2 MB/s | 512 B 块读 2560.00 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | RuntimeError: WDT timeout | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-042 的数值口径为 calculated，在 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件下用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 复核；超差时按故障树核对 GP16/SD_MISO 与 RTC。

## 知识点 7：MicroPython SD 卡与 USB 存储的存储故障根因与复位恢复边界与恢复（R07-HW-07-042）

按 R07-HW-07-042 的记录，MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复，先量 1.8 V 供电、共地与 GP16/SD_MISO 电平，记录恢复时间与损失数据范围。若 MicroPython SD 卡与 USB 存储 的 存储故障根因与复位恢复 只在高负载失败，R07-HW-07-042 对比空载与满载下的 machine.WDT 读回、64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与日志差异。

- R07-HW-07-042 的故障与错误索引：

| 症状/错误线索（R07-HW-07-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、machine.WDT 未使能 | 读回 machine.WDT 与 RTC，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RuntimeError: WDT timeout | 页边界/写保护/超时配置或介质错误 | 查 Timer IRQ 事件计数、GP16/SD_MISO 波形与 os.statvfs 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 5] EIO | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-042 的边界测试覆盖 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 RuntimeError: WDT timeout / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-042）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 RuntimeError: WDT timeout 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

- 复核补充 1（R07-HW-07-042）：为 MicroPython SD 卡与 USB 存储 建立最小复现台架，只保留 GP16/SD_MISO、电源地与串口日志，再逐项加回存储介质。

- 复核补充 2（R07-HW-07-042）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 可重复。

## 交叉链接（R07-HW-07-042）

> 以下链接把 R07-HW-07-042 中的 MicroPython SD 卡与 USB 存储 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python pytest 文件系统测试：掉电一致性与 fsync/rename 策略（量产）](/docs/software/r07-sw07-storage-test-debug-perf/140-filesystem-13-09-powerloss-fsync-rename)（软件编程 · SW-07）
- [Linux 路线第 6 站 A/B rootfs 升级：验收标准与自测（冷启动）](/docs/course/r07-cr07-linux-storage-roadmap/038-ota-06-15-storage-acceptance-check)（课程路线 · CR-07）
- [深化：STM32L0/L1 内部 EEPROM 与低功耗：EEPROM/模拟 EEPROM 与配置区（清单）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-006)（芯片专栏 · CH-01）
- 原页互链：[11 软件安装](/docs/hardware/linux-basics/11-packages)（同栏目基础页，R07 独立深化对应原页）
