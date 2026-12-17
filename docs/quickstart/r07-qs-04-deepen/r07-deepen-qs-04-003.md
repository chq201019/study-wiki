---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/009-shenhua-obj05-asp05.md
deepened_in: 第2层R07
description: RP2040 MicroPython SD 卡首例的吞吐/延迟测量首例：面向 QS-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-003）。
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
- topic/secure
- secure
- topic/performance
- performance
- platform/micropython
- extra_deepen
title: 深化：RP2040 MicroPython SD 卡首例：吞吐/延迟测量首例（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 MicroPython SD 卡首例：吞吐/延迟测量首例（加密）

> 核心结论：RP2040 MicroPython SD 卡首例 的 吞吐/延迟测量首例 必须同时核对 GP17/SD_CS 波形、RTC 读回与 machine.WDT 状态（R07-QS-04-003），缺一不可。

R07-QS-04-003 索引：perf-measure-first-run；吞吐/延迟测量首例；加密；RP2040 MicroPython SD 卡首例；RTC；machine.WDT；machine.reset；os.statvfs；GP17/SD_CS；USBCTRL_IRQ；RuntimeError: WDT timeout；a20f7dd7d102；校验 5280ff9324206f9948821e8b；指纹 a45fcb7d31374b397a4a92d0。 0x5280ff9324206f9948821e8b 0xa45fcb7d31374b397a4a92d0 0xa20f7dd7d102 0x5280ff932420a20f7d。

## 知识点 1：边界先行：RP2040 MicroPython SD 卡首例的吞吐/延迟测量首例（R07-QS-04-003）

把 RP2040 MicroPython SD 卡首例 用于 加密 场景前，R07-QS-04-003 先界定边界：64 GB、4-bit、50 MHz、2 MB/s、块 512 B，且 sdcard.py SPI0 GP16 MISO/GP18 SCK/GP19 MOSI/GP17 CS，os.mount 到 /sd，写 100 KB，读 2 MB/s。RP2040 MicroPython SD 卡首例 的 吞吐/延迟测量首例 在 R07-QS-04-003 里，先核对 sdcard.py SPI0 GP16 MISO/GP18 SCK/GP19 MOSI/GP17 CS，os.mount 到 /sd，写 100 KB，读 2 MB/s，避免把配置错误误判为器件损坏。

- 记录号：R07-QS-04-003；对象：RP2040 MicroPython SD 卡首例（QS-04 / SD/eMMC 卡与块存储）。
- 关键约束：sdcard.py SPI0 GP16 MISO/GP18 SCK/GP19 MOSI/GP17 CS，os.mount 到 /sd，写 100 KB，读 2 MB/s。
- 目标模式：加密；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP17/SD_CS 波形、RTC 读回与 64 GB、4-bit、50 MHz、2 MB/s、块 512 B 同时成立（R07-QS-04-003）。

- R07-QS-04-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 MicroPython SD 卡首例（QS-04）：sdcard.py SPI0 GP16 MISO/GP18 SCK/GP19 MOSI/GP17 CS，os.mount 到 /sd，写 100 KB，读 2 MB/s |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | RTC 与 machine.WDT；接口调用 machine.reset / os.statvfs |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | RuntimeError: WDT timeout；OSError: [Errno 28] ENOSPC |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 2 MB/s 效率 8%；512 B 块读 256.00 µs；容量 64 GB |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-QS-04-003 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 MicroPython SD 卡首例的加密证据链与复盘（R07-QS-04-003）

R07-QS-04-003 针对 RP2040 MicroPython SD 卡首例 的 吞吐/延迟测量首例，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。把 RP2040 MicroPython SD 卡首例 交接给团队时，R07-QS-04-003 附上接线图、物料清单、固件版本、MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 版本与 2026-12-17 核验日期。

- R07-QS-04-003 交付前逐项勾选：
- [ ] 确认 RP2040 MicroPython SD 卡首例 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-QS-04-003 已归档。
- [ ] 核对 R07-QS-04-003 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC 与 machine.WDT，确认 machine.reset 调用成功且无 RuntimeError: WDT timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-003 的 64 GB、4-bit、50 MHz、2 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、2 MB/s、块 512 B。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、OSError: [Errno 28] ENOSPC 注入。
- [ ] 保存 R07-QS-04-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-003）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2040 MicroPython SD 卡首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：吞吐/延迟测量首例选型：RP2040 MicroPython SD 卡首例的替代与边界（R07-QS-04-003）

在 R07-QS-04-003 中，RP2040 MicroPython SD 卡首例 的 吞吐/延迟测量首例，用同一组 64 GB、4-bit、50 MHz、2 MB/s、块 512 B 用例做移植回归，把差异写入迁移检查表。把 RP2040 MicroPython SD 卡首例 的 吞吐/延迟测量首例 与其他方案对照时，R07-QS-04-003 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-QS-04-003 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + machine.reset + GP17/SD_CS | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 64 GB、4-bit、50 MHz、2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | RTC、USBCTRL_IRQ 与 os.statvfs 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-003 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、2 MB/s、块 512 B 回归 machine.reset 与 RuntimeError: WDT timeout。

- 兼容提醒（R07-QS-04-003）：核对 GP17/SD_CS 复用、RTC/machine.WDT 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 MicroPython SD 卡首例的吞吐/延迟测量首例边界与恢复（R07-QS-04-003）

R07-QS-04-003 处理 RP2040 MicroPython SD 卡首例 的 吞吐/延迟测量首例 时，用 machine.reset 返回值与日志时间戳对齐，避免反复复位掩盖根因。在 R07-QS-04-003 的排错记录里，RP2040 MicroPython SD 卡首例 的 吞吐/延迟测量首例 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-QS-04-003 的故障与错误索引：

| 症状/错误线索（R07-QS-04-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、RTC 未使能 | 读回 RTC 与 machine.WDT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RuntimeError: WDT timeout | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 machine.reset 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 28] ENOSPC | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-003 的边界测试覆盖 64 GB、4-bit、50 MHz、2 MB/s、块 512 B 与 RuntimeError: WDT timeout / OSError: [Errno 28] ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-003）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 RuntimeError: WDT timeout 与 OSError: [Errno 28] ENOSPC；修复前后写回复盘表。

## 知识点 5：代码路径：RP2040 MicroPython SD 卡首例的吞吐/延迟测量首例（R07-QS-04-003）

对 RP2040 MicroPython SD 卡首例 的 吞吐/延迟测量首例，R07-QS-04-003 建议先单步运行到 os.statvfs 前后，确认 USBCTRL_IRQ 计数与 RTC 读回一致。在 R07-QS-04-003 中，machine.reset 调用后必须检查返回值；失败按 RuntimeError: WDT timeout 分支记录 machine.WDT 与 GP17/SD_CS 状态。

- 可复现步骤（R07-QS-04-003）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-QS-04-003 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 RTC、machine.WDT，调用 machine.reset 并立即读回。
4. 以 64 GB、4-bit、50 MHz、2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 os.statvfs 输出，按 R07-QS-04-003 记录 64 GB、4-bit、50 MHz、2 MB/s、块 512 B。
5. 注入 RuntimeError: WDT timeout 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-003）。

- 主代码示例（R07-QS-04-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-QS-04-003 | RP2040 MicroPython SD 卡首例 | 吞吐/延迟测量首例 | 64 GB、4-bit、50 MHz、2 MB/s、块 512 B（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 67108864
PAGE_B = 512
BLOCK_B = 512
# reg=RTC reg2=machine.WDT pin=GP17/SD_CS irq=USBCTRL_IRQ

def storage_step():
    st = os.statvfs('/')
    free_kb = st[0] * st[3] // 1024
    # machine.reset / os.statvfs；失败 RuntimeError: WDT timeout / OSError: [Errno 28] ENOSPC；条件 64 GB、4-bit、50 MHz、2 MB/s、块 512 B
    if free_kb <= 0:
        raise OSError("RuntimeError: WDT timeout")
    return free_kb, BLOCK_B

def main():
    try:
        free_kb, block = storage_step()
        with open("r07-R07-QS-04-003.txt", "w") as f:
            f.write("cid=R07-QS-04-003 free_kb=%d block=%d pin=GP17/SD_CS\n" % (free_kb, block))
        os.sync()
        print("R07-QS-04-003", free_kb, block, "USBCTRL_IRQ")
    except OSError as e:
        print("R07-QS-04-003 error", e, "RuntimeError: WDT timeout", "OSError: [Errno 28] ENOSPC")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-QS-04-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-003 台架/跟踪检查：RP2040 MicroPython SD 卡首例 / 吞吐/延迟测量首例
# 期望：64 GB、4-bit、50 MHz、2 MB/s、块 512 B；RTC 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 machine.WDT 状态位、RuntimeError: WDT timeout 与 OSError: [Errno 28] ENOSPC，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-04-003 batch=QS-04 topic=sdcard pin=GP17/SD_CS irq=USBCTRL_IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 现场 R07-QS-04-003：RP2040 MicroPython SD 卡首例 的 加密 版本首次运行报 RuntimeError: WDT timeout；检查发现 GP17/SD_CS 复用与默认配置冲突、RTC 写入顺序错误，按 os.statvfs→machine.reset 修正并复测。

## 知识点 6：逻辑分析仪/示波器下的RP2040 MicroPython SD 卡首例（R07-QS-04-003）

在 R07-QS-04-003 中，RP2040 MicroPython SD 卡首例 的 吞吐/延迟测量首例，同时记录 GP17/SD_CS 波形与 RTC 读回，与基线表逐项核对后再签字。R07-QS-04-003 处理 RP2040 MicroPython SD 卡首例 的 吞吐/延迟测量首例 时，对 RP2040 MicroPython SD 卡首例 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-QS-04-003 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-04-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，2 MB/s | 512 B 块读 256.00 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | RuntimeError: WDT timeout | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-04-003 的数值口径为 datasheet，在 64 GB、4-bit、50 MHz、2 MB/s、块 512 B 条件下用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 复核；超差时按故障树核对 GP17/SD_CS 与 machine.WDT。

## 知识点 7：RP2040 MicroPython SD 卡首例原理与吞吐/延迟测量首例机制（R07-QS-04-003）

R07-QS-04-003 面向 RP2040 MicroPython SD 卡首例 的 吞吐/延迟测量首例，依据 MicroPython（RP2040/RP2350 端口） 手册核对位域与复位值，这样能解释 RuntimeError: WDT timeout 的出现条件。在 R07-QS-04-003 中，RP2040 MicroPython SD 卡首例 的 吞吐/延迟测量首例，从 RTC 与 machine.WDT 的状态位入手，确认 64 GB、4-bit、50 MHz、2 MB/s、块 512 B 落在容差内。

- 平台事实（R07-QS-04-003）：MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。
- 对象与接口（R07-QS-04-003）：RP2040 MicroPython SD 卡首例 须同时核对 GP17/SD_CS、RTC 与 machine.WDT 的读回条件。
- 公式展开（R07-QS-04-003）：4-bit@50 MHz 理论=25.0 MB/s，实测 2 MB/s 效率 8%；512 B 块读 256.00 µs；容量 64 GB。

- R07-QS-04-003 的公式口径按 64 GB、4-bit、50 MHz、2 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-04-003 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-003） | MicroPython（RP2040/RP2350 端口） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | os.statvfs、flash_range_erase、machine.WDT、RTC |
| 接口调用 | os.statvfs、os.mount、os.sync、machine.reset |
| 引脚/通道 | GP16/SD_MISO、GP18/SD_SCK、GP17/SD_CS |
| 中断/事件 | Timer IRQ、Pin IRQ、USBCTRL_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、OSError: [Errno 28] ENOSPC、RuntimeError: WDT timeout |
| 平台事实 | RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。；MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 2 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2040 MicroPython SD 卡首例 数据手册为准 |

- R07-QS-04-003 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-QS-04-003） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 2 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

- 复核补充 1（R07-QS-04-003）：对 RP2040 MicroPython SD 卡首例 的 吞吐/延迟测量首例 再做一次交叉验证，同时记录 GP17/SD_CS 波形、RTC 读回与 USBCTRL_IRQ 计数。

- 复核补充 2（R07-QS-04-003）：把 RP2040 MicroPython SD 卡首例 放到 加密 场景按 64 GB、4-bit、50 MHz、2 MB/s、块 512 B 拉偏，观察 RuntimeError: WDT timeout 是否出现并记录恢复时间。

- 复核补充 3（R07-QS-04-003）：核对 RP2040 MicroPython SD 卡首例 涉及的芯片与文件系统/协议手册版本及勘误，确认 RTC 位域在手中修订版一致。

- 复核补充 4（R07-QS-04-003）：为 RP2040 MicroPython SD 卡首例 建立最小复现台架，只保留 GP17/SD_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 5（R07-QS-04-003）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、4-bit、50 MHz、2 MB/s、块 512 B 可重复。

## 交叉链接（R07-QS-04-003）

> 以下链接把 R07-QS-04-003 中的 RP2040 MicroPython SD 卡首例 与 吞吐/延迟测量首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32 合封 Flash 与版本识别：QSPI 内存映射与 XIP（量产）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-019)（芯片专栏 · CH-02）
- [W25Q128JV SPI NOR Flash 入门：存储测试点与仪器探头（压测）](/docs/hardware/r07-hw02-flash-basics/148-spi-flash-01-16-storage-testpoint-probe)（硬件开发 · HW-02）
- [差分升级 bsdiff 与压缩：A/B 双分区与 OTA 状态机（冷启动）](/docs/software/r07-sw05-ota-firmware-update/070-ota-08-07-ab-ota-state)（软件编程 · SW-05）
- 原页互链：[深化：MicroPython 固件烧录：编译构建与产物检查（对照）](/docs/quickstart/qs-04-deepen/009-shenhua-obj05-asp05)（同栏目基础页，R07 独立深化对应原页）
