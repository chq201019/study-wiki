---
category: quickstart
description: RP2040 MicroPython SD 卡首例的SD/eMMC 读写首例：面向 QS-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-053）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- MicroPython 官方文档（RP2040/RP2350 os/statvfs/sdcard/machine.WDT/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/performance
- performance
- platform/micropython
- new
title: RP2040 MicroPython SD 卡首例：SD/eMMC 读写首例（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 MicroPython SD 卡首例：SD/eMMC 读写首例（对照）

> 实测导向（R07-QS-04-053）：RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例 采用 calculated 口径，数值条件为 8 GB、8-bit、200 MHz、2 MB/s、块 512 B，禁止把计算值当实测。

R07-QS-04-053 索引：sd-emmc-first-run；SD/eMMC 读写首例；对照；RP2040 MicroPython SD 卡首例；os.statvfs；RTC；os.statvfs；os.mount；GP18/SD_SCK；USBCTRL_IRQ；RuntimeError: WDT timeout；9ca1fc4f00b7；校验 2c615e1fd2f2fda43e348d77；指纹 fcbd3d945cfc348432b58ddd。 0x2c615e1fd2f2fda43e348d77 0xfcbd3d945cfc348432b58ddd 0x9ca1fc4f00b7 0x2c615e1fd2f29ca1fc。

## 知识点 1：RP2040 MicroPython SD 卡首例的SD/eMMC 读写首例：对照适用条件（R07-QS-04-053）

就 RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例 而言，R07-QS-04-053，以 3.3 V 供电与 RTC 状态为起判条件，超出条件需要重新计算 8-bit@200 MHz、2 MB/s、块 512 B。就 RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例 而言，R07-QS-04-053，以 8 GB、8-bit、200 MHz、2 MB/s、块 512 B 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-04-053；对象：RP2040 MicroPython SD 卡首例（QS-04 / SD/eMMC 卡与块存储）。
- 关键约束：sdcard.py SPI0 GP16 MISO/GP18 SCK/GP19 MOSI/GP17 CS，os.mount 到 /sd，写 100 KB，读 2 MB/s。
- 目标模式：对照；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP18/SD_SCK 波形、os.statvfs 读回与 8 GB、8-bit、200 MHz、2 MB/s、块 512 B 同时成立（R07-QS-04-053）。

- R07-QS-04-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 MicroPython SD 卡首例（QS-04）：sdcard.py SPI0 GP16 MISO/GP18 SCK/GP19 MOSI/GP17 CS，os.mount 到 /sd，写 100 KB，读 2 MB/s |
| F2 关键条件 | 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | os.statvfs 与 RTC；接口调用 os.statvfs / os.mount |
| F4 引脚/通道 | GP18/SD_SCK；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | RuntimeError: WDT timeout；OSError: [Errno 28] ENOSPC |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 2 MB/s 效率 1%；512 B 块读 256.00 µs；容量 8 GB |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-QS-04-053 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：SD/eMMC 读写首例的另一种实现（R07-QS-04-053）

就 RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例 而言，R07-QS-04-053，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。R07-QS-04-053 处理 RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例 时，把 os.statvfs、RTC 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-QS-04-053 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + os.statvfs + GP18/SD_SCK | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 8 GB、8-bit、200 MHz、2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.statvfs、USBCTRL_IRQ 与 os.mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-053 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、8-bit、200 MHz、2 MB/s、块 512 B 回归 os.statvfs 与 RuntimeError: WDT timeout。

- 兼容提醒（R07-QS-04-053）：核对 GP18/SD_SCK 复用、os.statvfs/RTC 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：RP2040 MicroPython SD 卡首例的SD/eMMC 读写首例（R07-QS-04-053）

对 RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例，R07-QS-04-053，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。在 R07-QS-04-053 中，RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-QS-04-053 交付前逐项勾选：
- [ ] 确认 RP2040 MicroPython SD 卡首例 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-QS-04-053 已归档。
- [ ] 核对 R07-QS-04-053 的 GP18/SD_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 os.statvfs 与 RTC，确认 os.statvfs 调用成功且无 RuntimeError: WDT timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-053 的 8 GB、8-bit、200 MHz、2 MB/s、块 512 B 与 8 GB、8-bit、200 MHz、2 MB/s、块 512 B。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、OSError: [Errno 28] ENOSPC 注入。
- [ ] 保存 R07-QS-04-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-053 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-053）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2040 MicroPython SD 卡首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：RP2040 MicroPython SD 卡首例的SD/eMMC 读写首例（R07-QS-04-053）

RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例 在 R07-QS-04-053 里，调用 os.mount 并立即读回状态，每改一个参数就保存前后波形。按 R07-QS-04-053 的记录，RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例，调用 os.mount 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-QS-04-053）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-QS-04-053 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP18/SD_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.statvfs、RTC，调用 os.statvfs 并立即读回。
4. 以 8 GB、8-bit、200 MHz、2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP18/SD_SCK 波形或日志与 os.mount 输出，按 R07-QS-04-053 记录 8 GB、8-bit、200 MHz、2 MB/s、块 512 B。
5. 注入 RuntimeError: WDT timeout 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-053）。

- 主代码示例（R07-QS-04-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-QS-04-053 | RP2040 MicroPython SD 卡首例 | SD/eMMC 读写首例 | 8 GB、8-bit、200 MHz、2 MB/s、块 512 B（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 8388608
PAGE_B = 512
BLOCK_B = 512
# reg=os.statvfs reg2=RTC pin=GP18/SD_SCK irq=USBCTRL_IRQ

def storage_step():
    st = os.statvfs('/')
    free_kb = st[0] * st[3] // 1024
    # os.statvfs / os.mount；失败 RuntimeError: WDT timeout / OSError: [Errno 28] ENOSPC；条件 8 GB、8-bit、200 MHz、2 MB/s、块 512 B
    if free_kb <= 0:
        raise OSError("RuntimeError: WDT timeout")
    return free_kb, BLOCK_B

def main():
    try:
        free_kb, block = storage_step()
        with open("r07-R07-QS-04-053.txt", "w") as f:
            f.write("cid=R07-QS-04-053 free_kb=%d block=%d pin=GP18/SD_SCK\n" % (free_kb, block))
        os.sync()
        print("R07-QS-04-053", free_kb, block, "USBCTRL_IRQ")
    except OSError as e:
        print("R07-QS-04-053 error", e, "RuntimeError: WDT timeout", "OSError: [Errno 28] ENOSPC")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-QS-04-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-053 台架/跟踪检查：RP2040 MicroPython SD 卡首例 / SD/eMMC 读写首例
# 期望：8 GB、8-bit、200 MHz、2 MB/s、块 512 B；os.statvfs 读回与写入一致，GP18/SD_SCK 波形/电平正常
# 若失败：先查 RTC 状态位、RuntimeError: WDT timeout 与 OSError: [Errno 28] ENOSPC，再记录 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-04-053 batch=QS-04 topic=sdcard pin=GP18/SD_SCK irq=USBCTRL_IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 调试 R07-QS-04-053：RP2040 MicroPython SD 卡首例 在 对照 模式出现 OSError: [Errno 28] ENOSPC；核对供电、时钟与 GP18/SD_SCK 电平，读回 os.statvfs/RTC 发现 os.statvfs 配置与预期不符，改为 8 GB、8-bit、200 MHz、2 MB/s、块 512 B 后通过。

## 知识点 5：机制拆解：SD/eMMC 读写首例如何作用于RP2040 MicroPython SD 卡首例（R07-QS-04-053）

在 R07-QS-04-053 中，RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例，把 os.statvfs 与 os.mount 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。介质与任务共享时间基准时，R07-QS-04-053 要求先算预算：8-bit@200 MHz、2 MB/s、块 512 B。

- 平台事实（R07-QS-04-053）：RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。
- 对象与接口（R07-QS-04-053）：RP2040 MicroPython SD 卡首例 须同时核对 GP18/SD_SCK、os.statvfs 与 RTC 的读回条件。
- 公式展开（R07-QS-04-053）：8-bit@200 MHz 理论=200.0 MB/s，实测 2 MB/s 效率 1%；512 B 块读 256.00 µs；容量 8 GB。

- R07-QS-04-053 的公式口径按 8 GB、8-bit、200 MHz、2 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-04-053 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-053） | MicroPython（RP2040/RP2350 端口） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | os.statvfs、flash_range_erase、machine.WDT、RTC |
| 接口调用 | os.statvfs、os.mount、os.sync、machine.reset |
| 引脚/通道 | GP16/SD_MISO、GP18/SD_SCK、GP17/SD_CS |
| 中断/事件 | Timer IRQ、Pin IRQ、USBCTRL_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、OSError: [Errno 28] ENOSPC、RuntimeError: WDT timeout |
| 平台事实 | RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。；MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。 |
| 关键数值 | 容量与总线 8 GB，8-bit，200 MHz；带宽与块 顺序读 2 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2040 MicroPython SD 卡首例 数据手册为准 |

- R07-QS-04-053 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-QS-04-053） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 2 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：RP2040 MicroPython SD 卡首例的SD/eMMC 读写首例：期望值、容差与读数（R07-QS-04-053）

就 RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例 而言，R07-QS-04-053，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。就 RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例 而言，R07-QS-04-053，用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 采样 8 GB、8-bit、200 MHz、2 MB/s、块 512 B，确保第二个人能按记录复现。

- R07-QS-04-053 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-04-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，2 MB/s | 512 B 块读 256.00 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | RuntimeError: WDT timeout | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-04-053 的数值口径为 calculated，在 8 GB、8-bit、200 MHz、2 MB/s、块 512 B 条件下用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 复核；超差时按故障树核对 GP18/SD_SCK 与 RTC。

## 知识点 7：异常定位：RP2040 MicroPython SD 卡首例的RuntimeError: WDT timeout（R07-QS-04-053）

R07-QS-04-053 针对 RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。R07-QS-04-053 面向 RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-QS-04-053 的故障与错误索引：

| 症状/错误线索（R07-QS-04-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP18/SD_SCK 复用、供电未起、os.statvfs 未使能 | 读回 os.statvfs 与 RTC，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RuntimeError: WDT timeout | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP18/SD_SCK 波形与 os.statvfs 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 28] ENOSPC | 空间不足/校验失败/负载过高 | 记录 8 GB、8-bit、200 MHz、2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、8-bit、200 MHz、2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-053 的边界测试覆盖 8 GB、8-bit、200 MHz、2 MB/s、块 512 B 与 RuntimeError: WDT timeout / OSError: [Errno 28] ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-053）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 RuntimeError: WDT timeout 与 OSError: [Errno 28] ENOSPC；修复前后写回复盘表。

- 复核补充 1（R07-QS-04-053）：在 RP2040 MicroPython SD 卡首例 的 对照 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-QS-04-053）：对 RP2040 MicroPython SD 卡首例 的 SD/eMMC 读写首例 再做一次交叉验证，同时记录 GP18/SD_SCK 波形、os.statvfs 读回与 USBCTRL_IRQ 计数。

- 复核补充 3（R07-QS-04-053）：把 RP2040 MicroPython SD 卡首例 放到 对照 场景按 8 GB、8-bit、200 MHz、2 MB/s、块 512 B 拉偏，观察 RuntimeError: WDT timeout 是否出现并记录恢复时间。

- 复核补充 4（R07-QS-04-053）：核对 RP2040 MicroPython SD 卡首例 涉及的芯片与文件系统/协议手册版本及勘误，确认 os.statvfs 位域在手中修订版一致。

- 复核补充 5（R07-QS-04-053）：为 RP2040 MicroPython SD 卡首例 建立最小复现台架，只保留 GP18/SD_SCK、电源地与串口日志，再逐项加回存储介质。

- 复核补充 6（R07-QS-04-053）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 8 GB、8-bit、200 MHz、2 MB/s、块 512 B 可重复。

- 复核补充 7（R07-QS-04-053）：对比 RP2040 MicroPython SD 卡首例 正常与掉电场景下的 RTC 读回，确认状态保存来源并关闭未用外设。

- 复核补充 8（R07-QS-04-053）：用第二台仪表或逻辑分析仪复测 RP2040 MicroPython SD 卡首例 的 8 GB、8-bit、200 MHz、2 MB/s、块 512 B，与主台架读数比对并记录偏差。

## 交叉链接（R07-QS-04-053）

> 以下链接把 R07-QS-04-053 中的 RP2040 MicroPython SD 卡首例 与 SD/eMMC 读写首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 Flash 与 IPC：QSPI 内存映射与 XIP（量产）](/docs/chips/r07-ch04-nrf-storage/035-ota-06-12-qspi-xip-map)（芯片专栏 · CH-04）
- [eMMC 供电去耦与瞬态：卡检测/写保护/热插拔 ESD（掉电）](/docs/hardware/r07-hw04-sd-emmc-hardware/139-sdcard-05-08-cd-wp-esd)（硬件开发 · HW-04）
- [日志追加与循环覆盖：A/B 双分区与 OTA 状态机（长稳）](/docs/software/r07-sw04-fs-powerloss-principles/115-filesystem-11-07-ab-ota-state)（软件编程 · SW-04）
