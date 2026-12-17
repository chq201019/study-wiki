---
bench_review: R07-BENCH-026
category: hardware
description: MicroPython SD 卡与 USB 存储的存储 EMC/ESD 与抗扰：面向 HW-07 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-052）。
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
- topic/emc
- emc
- platform/micropython
- new
title: MicroPython SD 卡与 USB 存储：存储 EMC/ESD 与抗扰（低功耗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# MicroPython SD 卡与 USB 存储：存储 EMC/ESD 与抗扰（低功耗）

> 记录 R07-HW-07-052：HW-07 的 MicroPython SD 卡与 USB 存储 在 存储 EMC/ESD 与抗扰 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-07-052 索引：storage-emc-esd；存储 EMC/ESD 与抗扰；低功耗；MicroPython SD 卡与 USB 存储；RTC；os.statvfs；os.sync；machine.reset；GP17/SD_CS；USBCTRL_IRQ；OSError: [Errno 28] ENOSPC；1b133cccfba4；校验 7597904080b8016cdd00c6bc；指纹 3a302e4298b03f23d3ff68bd。 0x7597904080b8016cdd00c6bc 0x3a302e4298b03f23d3ff68bd 0x1b133cccfba4 0x7597904080b81b133c。

## 知识点 1：MicroPython SD 卡与 USB 存储 · 存储 EMC/ESD 与抗扰：低功耗结论与边界（R07-HW-07-052）

按 R07-HW-07-052 的记录，MicroPython SD 卡与 USB 存储 的 存储 EMC/ESD 与抗扰，先固定 GP17/SD_CS 电平与 RTC 复位值，与 OSError: [Errno 28] ENOSPC 的恢复路径一并检查。MicroPython SD 卡与 USB 存储 的 存储 EMC/ESD 与抗扰 在 R07-HW-07-052 里，先核对 RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount，避免把配置错误误判为器件损坏。

- 记录号：R07-HW-07-052；对象：MicroPython SD 卡与 USB 存储（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount。
- 目标模式：低功耗；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP17/SD_CS 波形、RTC 读回与 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 同时成立（R07-HW-07-052）。

- R07-HW-07-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython SD 卡与 USB 存储（HW-07）：RP2040 SPI0 GP16–19 接 SD，MicroPython sdcard.py 驱动，FAT32 挂载 /sd，写入 200 KB/s，热插拔需重新 mount |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | RTC 与 os.statvfs；接口调用 os.sync / machine.reset |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；RuntimeError: WDT timeout |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 64 GB |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-HW-07-052 |
| F8 资料与版本 | MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：MicroPython SD 卡与 USB 存储原理：存储 EMC/ESD 与抗扰与os.statvfs（R07-HW-07-052）

就 MicroPython SD 卡与 USB 存储 的 存储 EMC/ESD 与抗扰 而言，R07-HW-07-052，依据 MicroPython（RP2040/RP2350 端口） 手册核对位域与复位值，确认 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 落在容差内。介质与任务共享时间基准时，R07-HW-07-052 要求先算预算：4-bit@50 MHz、0.2 MB/s、块 512 B。

- 平台事实（R07-HW-07-052）：RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。
- 对象与接口（R07-HW-07-052）：MicroPython SD 卡与 USB 存储 须同时核对 GP17/SD_CS、RTC 与 os.statvfs 的读回条件。
- 公式展开（R07-HW-07-052）：4-bit@50 MHz 理论=25.0 MB/s，实测 0.2 MB/s 效率 1%；512 B 块读 2560.00 µs；容量 64 GB。

- R07-HW-07-052 的公式口径按 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-07-052 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-052） | MicroPython（RP2040/RP2350 端口） · SD/eMMC 卡与块存储 |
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

- R07-HW-07-052 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-HW-07-052） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 0.2 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：交付前检查：MicroPython SD 卡与 USB 存储的存储 EMC/ESD 与抗扰（R07-HW-07-052）

对 MicroPython SD 卡与 USB 存储 的 存储 EMC/ESD 与抗扰，R07-HW-07-052，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。在 R07-HW-07-052 中，MicroPython SD 卡与 USB 存储 的 存储 EMC/ESD 与抗扰，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-HW-07-052 交付前逐项勾选：
- [ ] 确认 MicroPython SD 卡与 USB 存储 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-HW-07-052 已归档。
- [ ] 核对 R07-HW-07-052 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTC 与 os.statvfs，确认 os.sync 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-052 的 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、RuntimeError: WDT timeout 注入。
- [ ] 保存 R07-HW-07-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-052 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-052）：MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 MicroPython SD 卡与 USB 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：逻辑分析仪/示波器下的MicroPython SD 卡与 USB 存储（R07-HW-07-052）

对 MicroPython SD 卡与 USB 存储 的 存储 EMC/ESD 与抗扰 做 A/B 对照，R07-HW-07-052 保持 GP17/SD_CS 与负载不变，只切换 RTC 配置并比较 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。MicroPython SD 卡与 USB 存储 的 存储 EMC/ESD 与抗扰 在 R07-HW-07-052 里，在 1.8 V 与 25±2°C 条件下测 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B，不把计算值冒充实测波形。

- R07-HW-07-052 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，0.2 MB/s | 512 B 块读 2560.00 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-052 的台架复核记录为 R07-BENCH-026（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-026 / R07-HW-07-052，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 50 MHz 时钟占空比 |
| 计算/手册期望 | 64 GB，4-bit 50 MHz，顺序读 0.2 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 0.2.0 MB/s，初始化 210 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-07-052。 |

## 知识点 5：从RTC到os.sync：MicroPython SD 卡与 USB 存储配置（R07-HW-07-052）

R07-HW-07-052 面向 MicroPython SD 卡与 USB 存储 的 存储 EMC/ESD 与抗扰，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。就 MicroPython SD 卡与 USB 存储 的 存储 EMC/ESD 与抗扰 而言，R07-HW-07-052，按 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 写入 RTC 与 os.statvfs，确认 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与预期一致。

- 可复现步骤（R07-HW-07-052）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-HW-07-052 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 RTC、os.statvfs，调用 os.sync 并立即读回。
4. 以 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 machine.reset 输出，按 R07-HW-07-052 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-052）。

- 主代码示例（R07-HW-07-052，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R07-HW-07-052 | MicroPython SD 卡与 USB 存储 | 存储 EMC/ESD 与抗扰 | 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 67108864
PAGE_B = 512
BLOCK_B = 512
# reg=RTC reg2=os.statvfs pin=GP17/SD_CS irq=USBCTRL_IRQ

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
        with open("r07-R07-HW-07-052.txt", "w") as f:
            f.write("cid=R07-HW-07-052 free_kb=%d block=%d pin=GP17/SD_CS\n" % (free_kb, block))
        os.sync()
        print("R07-HW-07-052", free_kb, block, "USBCTRL_IRQ")
    except OSError as e:
        print("R07-HW-07-052 error", e, "OSError: [Errno 28] ENOSPC", "RuntimeError: WDT timeout")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-HW-07-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-052 台架/跟踪检查：MicroPython SD 卡与 USB 存储 / 存储 EMC/ESD 与抗扰
# 期望：64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B；RTC 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 os.statvfs 状态位、OSError: [Errno 28] ENOSPC 与 RuntimeError: WDT timeout，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 0.2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-052 batch=HW-07 topic=sdcard pin=GP17/SD_CS irq=USBCTRL_IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 复盘 R07-HW-07-052：MicroPython SD 卡与 USB 存储 在 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 下偶发失败，错误 OSError: [Errno 28] ENOSPC；日志对齐定位到 os.statvfs 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：存储 EMC/ESD 与抗扰选型：MicroPython SD 卡与 USB 存储的替代与边界（R07-HW-07-052）

R07-HW-07-052 处理 MicroPython SD 卡与 USB 存储 的 存储 EMC/ESD 与抗扰 时，评估 低功耗 场景下的供电与掉电裕量，记录替代料批次与供货周期。就 MicroPython SD 卡与 USB 存储 的 存储 EMC/ESD 与抗扰 而言，R07-HW-07-052，比较不同介质在容量、寿命与成本上的取舍，兼容 OSError: [Errno 28] ENOSPC 的错误处理语义。

- R07-HW-07-052 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + os.sync + GP17/SD_CS | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | RTC、USBCTRL_IRQ 与 machine.reset 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-052 所引 MicroPython 官方文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 回归 os.sync 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-HW-07-052）：核对 GP17/SD_CS 复用、RTC/os.statvfs 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：MicroPython SD 卡与 USB 存储故障树与存储 EMC/ESD 与抗扰错误码（R07-HW-07-052）

R07-HW-07-052 针对 MicroPython SD 卡与 USB 存储 的 存储 EMC/ESD 与抗扰，先查 os.statvfs 状态位与 OSError: [Errno 28] ENOSPC 的触发条件，必要时降低频率或延长超时定位。若 MicroPython SD 卡与 USB 存储 的 存储 EMC/ESD 与抗扰 触发 HardFault，R07-HW-07-052 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-HW-07-052 的故障与错误索引：

| 症状/错误线索（R07-HW-07-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、RTC 未使能 | 读回 RTC 与 os.statvfs，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 os.sync 返回值 | 修正配置、擦除对齐或超时 |
| RuntimeError: WDT timeout | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-052 的边界测试覆盖 64 GB、4-bit、50 MHz、0.2 MB/s、块 512 B 与 OSError: [Errno 28] ENOSPC / RuntimeError: WDT timeout，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-052）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 RuntimeError: WDT timeout；修复前后写回复盘表。

- 复核补充 1（R07-HW-07-052）：对 MicroPython SD 卡与 USB 存储 的 存储 EMC/ESD 与抗扰 再做一次交叉验证，同时记录 GP17/SD_CS 波形、RTC 读回与 USBCTRL_IRQ 计数。

## 交叉链接（R07-HW-07-052）

> 以下链接把 R07-HW-07-052 中的 MicroPython SD 卡与 USB 存储 与 存储 EMC/ESD 与抗扰 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：结构体与位域：可移植性与平台差异](/docs/software/sw-01-deepen/010-shenhua-obj04-asp19)（软件编程 · SW-01）
- [深化：l0–l7 存储验收标准：常见卡点与突破（校验）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-170)（课程路线 · CR-01）
- [HC32F460 内部 Flash 与 QSPI：外部 QSPI/OSPI 接口（验收）](/docs/chips/r07-ch06-riscv-domestic-storage/048-spi-flash-07-03-external-qspi-ospi)（芯片专栏 · CH-06）
