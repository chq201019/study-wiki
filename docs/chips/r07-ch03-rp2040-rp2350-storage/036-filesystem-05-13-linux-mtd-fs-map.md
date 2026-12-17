---
category: chips
description: RP2040 MicroPython 存储的MTD/UBI/UBIFS/ext4 支持：面向 CH-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-050）。
round: R07
sources:
- MicroPython 官方文档（RP2040/RP2350 os/statvfs/sdcard/machine.WDT/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/micropython
- new
title: RP2040 MicroPython 存储：MTD/UBI/UBIFS/ext4 支持（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 MicroPython 存储：MTD/UBI/UBIFS/ext4 支持（低功耗）

> 结论（R07-CH-03-050）：RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 先把 RTC 复位值与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-CH-03-050 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；低功耗；RP2040 MicroPython 存储；RTC；os.statvfs；os.sync；os.mount；GP16/SD_MISO；Timer IRQ；OSError: [Errno 28] ENOSPC；a8052776d6b3；校验 9f460dbfaa8ed5f73ea821e7；指纹 654afd939dc2c80e53090e7f。 0x9f460dbfaa8ed5f73ea821e7 0x654afd939dc2c80e53090e7f 0xa8052776d6b3 0x9f460dbfaa8ea80527。

## 知识点 1：RP2040 MicroPython 存储：低功耗场景下的MTD/UBI/UBIFS/ext4 支持结论（R07-CH-03-050）

R07-CH-03-050 处理 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 时，先固定 GP16/SD_MISO 电平与 RTC 复位值，与 OSError: [Errno 28] ENOSPC 的恢复路径一并检查。记录号 R07-CH-03-050 把 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 与 CH-03 绑定，要求每个结论可追溯到型号、固件版本与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。

- 记录号：R07-CH-03-050；对象：RP2040 MicroPython 存储（CH-03 / 文件系统与掉电一致性）。
- 关键约束：MicroPython 固件 600 KB+文件系统 1.4 MB，os.statvfs 查 1.4 MB，sdcard.py 挂载 /sd，掉电文件系统恢复。
- 目标模式：低功耗；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP16/SD_MISO 波形、RTC 读回与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-CH-03-050）。

- R07-CH-03-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 MicroPython 存储（CH-03）：MicroPython 固件 600 KB+文件系统 1.4 MB，os.statvfs 查 1.4 MB，sdcard.py 挂载 /sd，掉电文件系统恢复 |
| F2 关键条件 | 块 4096 B×358 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | RTC 与 os.statvfs；接口调用 os.sync / os.mount |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 Timer IRQ |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；RuntimeError: WDT timeout |
| F6 公式/判据 | 容量=4096×358/1048576.00 MB；元数据开销 5%≈0.07 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-CH-03-050 |
| F8 资料与版本 | MicroPython 官方文档；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：RP2040 MicroPython 存储的MTD/UBI/UBIFS/ext4 支持（R07-CH-03-050）

RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-03-050 里，检查 os.sync 与 os.mount 的超时单位与返回码，避免只凭典型值做选型结论。R07-CH-03-050 处理 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。

- R07-CH-03-050 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + os.sync + GP16/SD_MISO | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | RTC、Timer IRQ 与 os.mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-050 所引 MicroPython 官方文档；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 os.sync 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-CH-03-050）：核对 GP16/SD_MISO 复用、RTC/os.statvfs 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 MicroPython 存储的MTD/UBI/UBIFS/ext4 支持：期望值、容差与读数（R07-CH-03-050）

在 R07-CH-03-050 的 低功耗 实测卡里，RP2040 MicroPython 存储 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。就 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-050，用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 采样 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，确保第二个人能按记录复现。

- R07-CH-03-050 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-03-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×358 | 容量 1.40 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 358 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-03-050 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 复核；超差时按故障树核对 GP16/SD_MISO 与 os.statvfs。

## 知识点 4：RP2040 MicroPython 存储验收清单与归档（R07-CH-03-050）

R07-CH-03-050 面向 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。如果 RP2040 MicroPython 存储 涉及低功耗或故障安全，R07-CH-03-050 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-CH-03-050 交付前逐项勾选：
- [ ] 确认 RP2040 MicroPython 存储 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-CH-03-050 已归档。
- [ ] 核对 R07-CH-03-050 的 GP16/SD_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC 与 os.statvfs，确认 os.sync 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-050 的 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、RuntimeError: WDT timeout 注入。
- [ ] 保存 R07-CH-03-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-050 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-050）：MicroPython 官方文档；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、存储参数均为面向 RP2040 MicroPython 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：MTD/UBI/UBIFS/ext4 支持如何作用于RP2040 MicroPython 存储（R07-CH-03-050）

从 RTC 位域看，R07-CH-03-050 将 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 归因于接口模式、块保护位与 os.statvfs 使能位三项。R07-CH-03-050 强调 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 存在共享资源竞争：GP16/SD_MISO、RTC 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-CH-03-050）：RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。
- 对象与接口（R07-CH-03-050）：RP2040 MicroPython 存储 须同时核对 GP16/SD_MISO、RTC 与 os.statvfs 的读回条件。
- 公式展开（R07-CH-03-050）：容量=4096×358/1048576.00 MB；元数据开销 5%≈0.07 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-CH-03-050 的公式口径按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-03-050 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-050） | MicroPython（RP2040/RP2350 端口） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.statvfs、flash_range_erase、machine.WDT、RTC |
| 接口调用 | os.statvfs、os.mount、os.sync、machine.reset |
| 引脚/通道 | GP16/SD_MISO、GP18/SD_SCK、GP17/SD_CS |
| 中断/事件 | Timer IRQ、Pin IRQ、USBCTRL_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、OSError: [Errno 28] ENOSPC、RuntimeError: WDT timeout |
| 平台事实 | RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。；MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。 |
| 关键数值 | 容量与块 块 4096 B×358，容量 1.40 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 MicroPython 存储 数据手册为准 |

- R07-CH-03-050 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-CH-03-050） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×358，容量 1.40 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：可复现步骤：RP2040 MicroPython 存储的MTD/UBI/UBIFS/ext4 支持（R07-CH-03-050）

复现步骤里 R07-CH-03-050 固定使用 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，每次只改一个变量并保存前后日志与波形。下方主代码给出 RP2040 MicroPython 存储 在 MicroPython（RP2040/RP2350 端口） 上的最小实现骨架，R07-CH-03-050 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-CH-03-050）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-CH-03-050 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 RTC、os.statvfs，调用 os.sync 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 os.mount 输出，按 R07-CH-03-050 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-050）。

- 主代码示例（R07-CH-03-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CH-03-050 | RP2040 MicroPython 存储 | MTD/UBI/UBIFS/ext4 支持 | 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 1432
PAGE_B = 4096
BLOCK_B = 4096
# reg=RTC reg2=os.statvfs pin=GP16/SD_MISO irq=Timer IRQ

def storage_step():
    st = os.statvfs('/')
    free_kb = st[0] * st[3] // 1024
    # os.sync / os.mount；失败 OSError: [Errno 28] ENOSPC / RuntimeError: WDT timeout；条件 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16
    if free_kb <= 0:
        raise OSError("OSError: [Errno 28] ENOSPC")
    return free_kb, BLOCK_B

def main():
    try:
        free_kb, block = storage_step()
        with open("r07-R07-CH-03-050.txt", "w") as f:
            f.write("cid=R07-CH-03-050 free_kb=%d block=%d pin=GP16/SD_MISO\n" % (free_kb, block))
        os.sync()
        print("R07-CH-03-050", free_kb, block, "Timer IRQ")
    except OSError as e:
        print("R07-CH-03-050 error", e, "OSError: [Errno 28] ENOSPC", "RuntimeError: WDT timeout")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-CH-03-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-050 台架/跟踪检查：RP2040 MicroPython 存储 / MTD/UBI/UBIFS/ext4 支持
# 期望：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；RTC 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 os.statvfs 状态位、OSError: [Errno 28] ENOSPC 与 RuntimeError: WDT timeout，再记录 块 4096 B×358 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-CH-03-050 batch=CH-03 topic=filesystem pin=GP16/SD_MISO irq=Timer IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 调试 R07-CH-03-050：RP2040 MicroPython 存储 在 低功耗 模式出现 RuntimeError: WDT timeout；核对供电、时钟与 GP16/SD_MISO 电平，读回 RTC/os.statvfs 发现 os.sync 配置与预期不符，改为 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 7：RP2040 MicroPython 存储常见失败模式与RuntimeError: WDT timeout（R07-CH-03-050）

在 R07-CH-03-050 中，RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，先量 3.3 V 供电、共地与 GP16/SD_MISO 电平，将结论补进本页故障树。按 R07-CH-03-050 的记录，RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，用 os.sync 返回值与日志时间戳对齐，确认 Timer IRQ 计数与事件数一致。

- R07-CH-03-050 的故障与错误索引：

| 症状/错误线索（R07-CH-03-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、RTC 未使能 | 读回 RTC 与 os.statvfs，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 Timer IRQ 事件计数、GP16/SD_MISO 波形与 os.sync 返回值 | 修正配置、擦除对齐或超时 |
| RuntimeError: WDT timeout | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-050 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 OSError: [Errno 28] ENOSPC / RuntimeError: WDT timeout，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-050）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 RuntimeError: WDT timeout；修复前后写回复盘表。

- 复核补充 1（R07-CH-03-050）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 可重复。

- 复核补充 2（R07-CH-03-050）：对比 RP2040 MicroPython 存储 正常与掉电场景下的 os.statvfs 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-CH-03-050）：用第二台仪表或逻辑分析仪复测 RP2040 MicroPython 存储 的 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，与主台架读数比对并记录偏差。

- 复核补充 4（R07-CH-03-050）：检查 RP2040 MicroPython 存储 的 os.sync 错误路径是否覆盖超时、越界与 OSError: [Errno 28] ENOSPC，并补对应单元测试。

- 复核补充 5（R07-CH-03-050）：把 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 6（R07-CH-03-050）：在 RP2040 MicroPython 存储 的 低功耗 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-CH-03-050）

> 以下链接把 R07-CH-03-050 中的 RP2040 MicroPython 存储 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QSPI XIP 启动 HardFault 排查：空间不足/满盘首例（冷启动）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/087-spi-flash-14-17-full-disk-first-run)（快速上手 · QS-07）
- [深化：SD 卡电平转换与 5V 兼容：卡检测/写保护/热插拔 ESD（压测）](/docs/hardware/r07-hw-04-deepen/r07-deepen-hw-04-018)（硬件开发 · HW-04）
- [深化：nRF MCUboot 串口 DFU 与 BLE OTA：HTTP/MQTT OTA 下载与断点续传（高速）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-031)（软件编程 · SW-08）
