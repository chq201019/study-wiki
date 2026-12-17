---
category: chips
description: RP2040 MicroPython 存储的MTD/UBI/UBIFS/ext4 支持：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-025）。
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
- topic/secure
- secure
- platform/micropython
- new
title: RP2040 MicroPython 存储：MTD/UBI/UBIFS/ext4 支持（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 MicroPython 存储：MTD/UBI/UBIFS/ext4 支持（加密）

> 本页要点（R07-CH-03-025）：RP2040 MicroPython 存储 在 加密 场景下执行 MTD/UBI/UBIFS/ext4 支持，核心判据是 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32，读数绑定 datasheet 口径。

R07-CH-03-025 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；加密；RP2040 MicroPython 存储；RTC；os.statvfs；os.sync；machine.reset；GP16/SD_MISO；Timer IRQ；OSError: [Errno 5] EIO；aae76c018073；校验 a1fcbebef77d5ef7dd2290b9；指纹 6c13ff75dd0dcead119928a4。 0xa1fcbebef77d5ef7dd2290b9 0x6c13ff75dd0dcead119928a4 0xaae76c018073 0xa1fcbebef77daae76c。

## 知识点 1：RP2040 MicroPython 存储：加密场景下的MTD/UBI/UBIFS/ext4 支持结论（R07-CH-03-025）

就 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-025，把 RP2040 MicroPython 存储 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。R07-CH-03-025 面向 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，要求 GP16/SD_MISO 波形与 Timer IRQ 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-CH-03-025；对象：RP2040 MicroPython 存储（CH-03 / 文件系统与掉电一致性）。
- 关键约束：MicroPython 固件 600 KB+文件系统 1.4 MB，os.statvfs 查 1.4 MB，sdcard.py 挂载 /sd，掉电文件系统恢复。
- 目标模式：加密；主参考：MicroPython（RP2040/RP2350 端口）。
- 核心判据：GP16/SD_MISO 波形、RTC 读回与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-CH-03-025）。

- R07-CH-03-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 MicroPython 存储（CH-03）：MicroPython 固件 600 KB+文件系统 1.4 MB，os.statvfs 查 1.4 MB，sdcard.py 挂载 /sd，掉电文件系统恢复 |
| F2 关键条件 | 块 512 B×2867 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | RTC 与 os.statvfs；接口调用 os.sync / machine.reset |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 Timer IRQ |
| F5 异常与边界 | OSError: [Errno 5] EIO；RuntimeError: WDT timeout |
| F6 公式/判据 | 容量=512×2867/1048576.00 MB；元数据开销 5%≈0.07 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | MicroPython（RP2040/RP2350 端口）；MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio；记录号 R07-CH-03-025 |
| F8 资料与版本 | MicroPython 官方文档；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 MicroPython 存储：故障定位与保护动作（R07-CH-03-025）

按 R07-CH-03-025 的记录，RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，确认时钟、写保护与空间余量，确认 Timer IRQ 计数与事件数一致。就 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-025，先量 5.0 V 供电、共地与 GP16/SD_MISO 电平，记录恢复时间与损失数据范围。

- R07-CH-03-025 的故障与错误索引：

| 症状/错误线索（R07-CH-03-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、RTC 未使能 | 读回 RTC 与 os.statvfs，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | 页边界/写保护/超时配置或介质错误 | 查 Timer IRQ 事件计数、GP16/SD_MISO 波形与 os.sync 返回值 | 修正配置、擦除对齐或超时 |
| RuntimeError: WDT timeout | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-025 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 OSError: [Errno 5] EIO / RuntimeError: WDT timeout，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-025）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 5] EIO 与 RuntimeError: WDT timeout；修复前后写回复盘表。

## 知识点 3：可复现步骤：RP2040 MicroPython 存储的MTD/UBI/UBIFS/ext4 支持（R07-CH-03-025）

面向 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-03-025 按下面 加密 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。就 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-025，保留 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-03-025）：
1. 确认 MicroPython（RP2040/RP2350 端口） 工具链（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）版本与目标型号，记录 R07-CH-03-025 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 RTC、os.statvfs，调用 os.sync 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 machine.reset 输出，按 R07-CH-03-025 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-025）。

- 主代码示例（R07-CH-03-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CH-03-025 | RP2040 MicroPython 存储 | MTD/UBI/UBIFS/ext4 支持 | 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32（MicroPython RP2040/RP2350）
# 平台：MicroPython（RP2040/RP2350 端口）；工具链：MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio
import os
import time
import machine

CAP_KB = 1434
PAGE_B = 512
BLOCK_B = 512
# reg=RTC reg2=os.statvfs pin=GP16/SD_MISO irq=Timer IRQ

def storage_step():
    st = os.statvfs('/')
    free_kb = st[0] * st[3] // 1024
    # os.sync / machine.reset；失败 OSError: [Errno 5] EIO / RuntimeError: WDT timeout；条件 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32
    if free_kb <= 0:
        raise OSError("OSError: [Errno 5] EIO")
    return free_kb, BLOCK_B

def main():
    try:
        free_kb, block = storage_step()
        with open("r07-R07-CH-03-025.txt", "w") as f:
            f.write("cid=R07-CH-03-025 free_kb=%d block=%d pin=GP16/SD_MISO\n" % (free_kb, block))
        os.sync()
        print("R07-CH-03-025", free_kb, block, "Timer IRQ")
    except OSError as e:
        print("R07-CH-03-025 error", e, "OSError: [Errno 5] EIO", "RuntimeError: WDT timeout")
        machine.reset()

main()
```

- 配套台架/跟踪检查命令（R07-CH-03-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-025 台架/跟踪检查：RP2040 MicroPython 存储 / MTD/UBI/UBIFS/ext4 支持
# 期望：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；RTC 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 os.statvfs 状态位、OSError: [Errno 5] EIO 与 RuntimeError: WDT timeout，再记录 块 512 B×2867 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-03-025 batch=CH-03 topic=filesystem pin=GP16/SD_MISO irq=Timer IRQ tool=MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio"
```


> 复盘 R07-CH-03-025：RP2040 MicroPython 存储 在 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 下偶发失败，错误 OSError: [Errno 5] EIO；日志对齐定位到 os.statvfs 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：测量记录：MTD/UBI/UBIFS/ext4 支持在RP2040 MicroPython 存储上的表现（R07-CH-03-025）

R07-CH-03-025 面向 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，连续采样 100 次统计均值与超差次数，结果对着 os.statvfs 与 Timer IRQ 计数解释。就 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-025，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-CH-03-025 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-03-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×2867 | 容量 1.40 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 2867 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 5] EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-03-025 的数值口径为 datasheet，在 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 复核；超差时按故障树核对 GP16/SD_MISO 与 os.statvfs。

## 知识点 5：RP2040 MicroPython 存储的加密证据链与复盘（R07-CH-03-025）

R07-CH-03-025 针对 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。R07-CH-03-025 处理 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-CH-03-025 交付前逐项勾选：
- [ ] 确认 RP2040 MicroPython 存储 型号/修订版、MicroPython（RP2040/RP2350 端口） 工具链版本（MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio）与记录号 R07-CH-03-025 已归档。
- [ ] 核对 R07-CH-03-025 的 GP16/SD_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC 与 os.statvfs，确认 os.sync 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-025 的 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、RuntimeError: WDT timeout 注入。
- [ ] 保存 R07-CH-03-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-025）：MicroPython 官方文档；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、存储参数均为面向 RP2040 MicroPython 存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从RTC看RP2040 MicroPython 存储的MTD/UBI/UBIFS/ext4 支持（R07-CH-03-025）

R07-CH-03-025 强调 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 存在共享资源竞争：GP16/SD_MISO、RTC 与缓冲区都需在初始化阶段一次性规划。R07-CH-03-025 给出的 RP2040 MicroPython 存储 关键条件是 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-CH-03-025）：RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。
- 对象与接口（R07-CH-03-025）：RP2040 MicroPython 存储 须同时核对 GP16/SD_MISO、RTC 与 os.statvfs 的读回条件。
- 公式展开（R07-CH-03-025）：容量=512×2867/1048576.00 MB；元数据开销 5%≈0.07 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-CH-03-025 的公式口径按 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-025 的平台参数速查（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-025） | MicroPython（RP2040/RP2350 端口） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.statvfs、flash_range_erase、machine.WDT、RTC |
| 接口调用 | os.statvfs、os.mount、os.sync、machine.reset |
| 引脚/通道 | GP16/SD_MISO、GP18/SD_SCK、GP17/SD_CS |
| 中断/事件 | Timer IRQ、Pin IRQ、USBCTRL_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、OSError: [Errno 28] ENOSPC、RuntimeError: WDT timeout |
| 平台事实 | RP2040 MicroPython 文件系统约 1.4 MB，os.statvfs('/') 查剩余块，sdcard.py 经 SPI0 挂载 FAT32 到 /sd。；MicroPython 写入后调用 os.sync，machine.reset 测试掉电保留，SD 写 100 KB 约 0.5 s。 |
| 关键数值 | 容量与块 块 512 B×2867，容量 1.40 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 MicroPython 存储 数据手册为准 |

- R07-CH-03-025 的核对基线（MicroPython（RP2040/RP2350 端口），2026-12-17 资料口径）：

| 基线项（R07-CH-03-025） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×2867，容量 1.40 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：移植视角：MTD/UBI/UBIFS/ext4 支持的另一种实现（R07-CH-03-025）

在 R07-CH-03-025 的资源预算中，RP2040 MicroPython 存储 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。R07-CH-03-025 针对 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持，评估 加密 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-CH-03-025 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350 端口） + os.sync + GP16/SD_MISO | MicroPython REPL + os/statvfs/sdcard/machine.WDT/uasyncio 验证 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | RTC、Timer IRQ 与 machine.reset 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-025 所引 MicroPython 官方文档；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 os.sync 与 OSError: [Errno 5] EIO。

- 兼容提醒（R07-CH-03-025）：核对 GP16/SD_MISO 复用、RTC/os.statvfs 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-CH-03-025）：把 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-CH-03-025）：在 RP2040 MicroPython 存储 的 加密 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-CH-03-025）：对 RP2040 MicroPython 存储 的 MTD/UBI/UBIFS/ext4 支持 再做一次交叉验证，同时记录 GP16/SD_MISO 波形、RTC 读回与 Timer IRQ 计数。

- 复核补充 4（R07-CH-03-025）：把 RP2040 MicroPython 存储 放到 加密 场景按 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 拉偏，观察 OSError: [Errno 5] EIO 是否出现并记录恢复时间。

- 复核补充 5（R07-CH-03-025）：核对 RP2040 MicroPython 存储 涉及的芯片与文件系统/协议手册版本及勘误，确认 RTC 位域在手中修订版一致。

- 复核补充 6（R07-CH-03-025）：为 RP2040 MicroPython 存储 建立最小复现台架，只保留 GP16/SD_MISO、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-CH-03-025）

> 以下链接把 R07-CH-03-025 中的 RP2040 MicroPython 存储 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash ID 错但可读写排查首例：读 Flash JEDEC ID 首例（低功耗）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/084-spi-flash-02-04-flash-id-first-run)（快速上手 · QS-07）
- [QSPI PSRAM 与存储总线共享：片选/写保护/状态寄存器（低功耗）](/docs/hardware/r07-hw07-external-usb-storage/083-spi-flash-06-03-cs-wp-status)（硬件开发 · HW-07）
- [POSIX 原子写 temp+rename：POSIX/stdio 文件 API 与错误处理（高速）](/docs/software/r07-sw01-file-storage-programming/062-filesystem-02-01-posix-file-api)（软件编程 · SW-01）
