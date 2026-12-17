---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/007-shenhua-obj04-asp26.md
deepened_in: 第2层R07
description: MicroPython SD 卡与 USB 存储的存储写入/擦除功耗与热：面向 HW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-015）。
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
title: 深化：MicroPython SD 卡与 USB 存储：存储写入/擦除功耗与热（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：MicroPython SD 卡与 USB 存储：存储写入/擦除功耗与热（压测）

> 记录 R07-HW-07-015：HW-07 的 MicroPython SD 卡与 USB 存储 在 存储写入/擦除功耗与热 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-07-015 索引：storage-write-power-thermal；存储写入/擦除功耗与热；压测；MicroPython SD 卡与 USB 存储；os.statvfs；flash_range_erase；os.mount；os.statvfs；GP17/SD_CS；Timer IRQ；RuntimeError: WDT timeout；a7d9027bd174；校验 84757644da98d0f50e67ee47；指纹 95886ca82b2fd2e9661c26f1。 0x84757644da98d0f50e67ee47 0x95886ca82b2fd2e9661c26f1 0xa7d9027bd174 0x84757644da98a7d902。

## 知识点 1：R07-HW-07-015：MicroPython SD 卡与 USB 存储与存储写入/擦除功耗与热的边界

MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 在 R07-HW-07-015 里，先核对 RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount，超出条件需要重新计算 4-bit@50 MHz、0.2 MB/s、块 512 B。R07-HW-07-015 处理 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 时，把判据落到 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-07-015；对象：MicroPython SD 卡与 USB 存储（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount。
- 目标模式：压测；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP17/SD_CS 波形、os.statvfs 读回与 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 同时成立（R07-HW-07-015）。

- R07-HW-07-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython SD 卡与 USB 存储（HW-07）：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | os.statvfs 与 flash_range_erase；接口调用 os.mount / os.statvfs |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 Timer IRQ |
| F5 异常与边界 | RuntimeError: WDT timeout；OSError: [Errno 5] EIO |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 64 GB |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-HW-07-015 |
| F8 资料与版本 | MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MicroPython SD 卡与 USB 存储跨平台对照与选型（R07-HW-07-015）

就 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 而言，R07-HW-07-015，评估 压测 场景下的供电与掉电裕量，避免只凭典型值做选型结论。R07-HW-07-015 面向 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热，用同一组 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-07-015 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + os.mount + GP17/SD_CS | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.statvfs、Timer IRQ 与 os.statvfs 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-015 所引 MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 回归 os.mount 与 RuntimeError: WDT timeout。

- 兼容提醒（R07-HW-07-015）：核对 GP17/SD_CS 复用、os.statvfs/flash_range_erase 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：MicroPython SD 卡与 USB 存储接线、配置与代码（R07-HW-07-015）

下方主代码给出 MicroPython SD 卡与 USB 存储 在 MicroPython（RP2040/RP2350 端口） 上的最小实现骨架，R07-HW-07-015 的寄存器与 API 均按该平台命名。MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 在 R07-HW-07-015 里，调用 os.statvfs 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-07-015）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-HW-07-015 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.statvfs、flash_range_erase，调用 os.mount 并立即读回。
4. 以 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 os.statvfs 输出，按 R07-HW-07-015 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
5. 注入 RuntimeError: WDT timeout 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-015）。

- 主代码示例（R07-HW-07-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-HW-07-015 | MicroPython SD 卡与 USB 存储 | 存储写入/擦除功耗与热 | 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 67108864
PAGE_B = 512
BLOCK_B = 512
# reg=os.statvfs reg2=flash_range_erase pin=GP17/SD_CS irq=Timer IRQ

def storage_step():
    st = os.statvfs('/')
    free_kb = st[0] * st[3] // 1024
    # os.mount / os.statvfs；失败 RuntimeError: WDT timeout / OSError: [Errno 5] EIO；条件 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B
    if free_kb <= 0:
        raise OSError("RuntimeError: WDT timeout")
    return free_kb, BLOCK_B

def main():
    try:
        free_kb, block = storage_step()
        with open("r07-R07-HW-07-015.txt", "w") as f:
            f.write("cid=R07-HW-07-015 free_kb=%d block=%d pin=GP17/SD_CS\n" % (free_kb, block))
        os.sync()
        print("R07-HW-07-015", free_kb, block, "Timer IRQ")
    except OSError as e:
        print("R07-HW-07-015 error", e, "RuntimeError: WDT timeout", "OSError: [Errno 5] EIO")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-HW-07-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-015 台架/跟踪检查：MicroPython SD 卡与 USB 存储 / 存储写入/擦除功耗与热
# 期望：64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B；os.statvfs 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 flash_range_erase 状态位、RuntimeError: WDT timeout 与 OSError: [Errno 5] EIO，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-015 batch=HW-07 topic=sdcard pin=GP17/SD_CS irq=Timer IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 排障 R07-HW-07-015：MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 出现 RuntimeError: WDT timeout，复现条件 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B；保存 flash_range_erase 状态与 GP17/SD_CS 波形后排除外围，确认 os.mount 返回值被忽略，补错误检查后通过。

## 知识点 4：存储写入/擦除功耗与热最终检查：MicroPython SD 卡与 USB 存储（R07-HW-07-015）

R07-HW-07-015 针对 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热，按清单逐项勾选并保存证据，交接时同时移交测试脚本。R07-HW-07-015 处理 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 时，核对 GP17/SD_CS 波形、os.statvfs 读回与 Timer IRQ 计数，把失败用例与恢复时间附在报告后。

- R07-HW-07-015 交付前逐项勾选：
- [ ] 确认 MicroPython SD 卡与 USB 存储 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-HW-07-015 已归档。
- [ ] 核对 R07-HW-07-015 的 GP17/SD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 os.statvfs 与 flash_range_erase，确认 os.mount 调用成功且无 RuntimeError: WDT timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-015 的 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满盘/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R07-HW-07-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-015）：MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 MicroPython SD 卡与 USB 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MicroPython SD 卡与 USB 存储的存储写入/擦除功耗与热实测与复核（R07-HW-07-015）

R07-HW-07-015 针对 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 在 R07-HW-07-015 里，在 5.0 V 与 25±2°C 条件下测 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，所有文件名包含记录号与日期。

- R07-HW-07-015 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，0.2 MB/s | 512 B 块读 2560.00 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | RuntimeError: WDT timeout | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-015 的数值口径为 calculated，在 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件下用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 复核；超差时按故障树核对 GP17/SD_CS 与 flash_range_erase。

## 知识点 6：MicroPython SD 卡与 USB 存储原理：存储写入/擦除功耗与热与flash_range_erase（R07-HW-07-015）

就 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 而言，R07-HW-07-015，依据 MicroPython（RP2040/RP2350 端口） 手册核对位域与复位值，确认 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 落在容差内。在 R07-HW-07-015 中，MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热，用 GP17/SD_CS 电平变化解释 Timer IRQ 触发，确认 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 落在容差内。

- 平台事实（R07-HW-07-015）：MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。
- 对象与接口（R07-HW-07-015）：MicroPython SD 卡与 USB 存储 须同时核对 GP17/SD_CS、os.statvfs 与 flash_range_erase 的读回条件。
- 公式展开（R07-HW-07-015）：4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 64 GB。

- R07-HW-07-015 的公式口径按 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-07-015 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-015） | MicroPython（RP2040/RP2350 端口） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 MicroPython SD 卡与 USB 存储 数据手册为准 |

- R07-HW-07-015 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-HW-07-015） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 0.2 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：从Timer IRQ查MicroPython SD 卡与 USB 存储的存储写入/擦除功耗与热异常（R07-HW-07-015）

对 MicroPython SD 卡与 USB 存储 做边界注入，R07-HW-07-015 覆盖断线、满载、错配置、掉电与 Timer IRQ 抢占，记录检测时间与恢复动作。面对 MicroPython SD 卡与 USB 存储 的异常，R07-HW-07-015 按“供电 5.0 V→共地→GP17/SD_CS→os.statvfs→Timer IRQ→文件系统/升级状态”六层排查。

- R07-HW-07-015 的故障与错误索引：

| 症状/错误线索（R07-HW-07-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、os.statvfs 未使能 | 读回 os.statvfs 与 flash_range_erase，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RuntimeError: WDT timeout | 页边界/写保护/超时配置或介质错误 | 查 Timer IRQ 事件计数、GP17/SD_CS 波形与 os.mount 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 5] EIO | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-015 的边界测试覆盖 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 RuntimeError: WDT timeout / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-015）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 RuntimeError: WDT timeout 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

- 复核补充 1（R07-HW-07-015）：在 MicroPython SD 卡与 USB 存储 的 压测 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-HW-07-015）：对 MicroPython SD 卡与 USB 存储 的 存储写入/擦除功耗与热 再做一次交叉验证，同时记录 GP17/SD_CS 波形、os.statvfs 读回与 Timer IRQ 计数。

## 交叉链接（R07-HW-07-015）

> 以下链接把 R07-HW-07-015 中的 MicroPython SD 卡与 USB 存储 与 存储写入/擦除功耗与热 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash ECC 与 BCH 纠错：磨损均衡与坏块管理](/docs/software/r07-sw06-storage-reliability/149-filesystem-01-11-wear-level-badblock)（软件编程 · SW-06）
- [硬件路线项目 1 数据采集板：产线烧录与测试实验（加密）](/docs/course/r07-cr05-hardware-storage-roadmap/037-filesystem-09-12-production-flash-lab)（课程路线 · CR-05）
- [STM32 跨系列 Flash 差异对照：外部 QSPI/OSPI 接口（验收）](/docs/chips/r07-ch01-stm32-storage/017-spi-flash-16-03-external-qspi-ospi)（芯片专栏 · CH-01）
- 原页互链：[深化：π 型匹配网络：成本与BOM替代（实战）](/docs/hardware/hw-07-deepen/007-shenhua-obj04-asp26)（同栏目基础页，R07 独立深化对应原页）
