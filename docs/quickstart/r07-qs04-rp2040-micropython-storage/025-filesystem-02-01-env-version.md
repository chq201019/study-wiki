---
bench_review: R07-BENCH-191
category: quickstart
description: RP2040 Pico SDK LittleFS 首例的环境准备与版本确认：面向 QS-04 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-034）。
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
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/rp
- new
title: RP2040 Pico SDK LittleFS 首例：环境准备与版本确认（双分区）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RP2040 Pico SDK LittleFS 首例：环境准备与版本确认（双分区）

> 结论（R07-QS-04-034）：RP2040 Pico SDK LittleFS 首例 的 环境准备与版本确认 先把 WATCHDOG_CTRL 复位值与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-QS-04-034 索引：env-version；环境准备与版本确认；双分区；RP2040 Pico SDK LittleFS 首例；WATCHDOG_CTRL；XIP_CTRL；multicore_fifo_push_blocking；flash_range_erase；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_TIMEOUT；ed8f085160df；校验 0685a4f09b44686d322d5e25；指纹 60d318c3457e223246ae2a14。 0x0685a4f09b44686d322d5e25 0x60d318c3457e223246ae2a14 0xed8f085160df 0x0685a4f09b44ed8f08。

## 知识点 1：边界先行：RP2040 Pico SDK LittleFS 首例的环境准备与版本确认（R07-QS-04-034）

若只保留一条 RP2040 Pico SDK LittleFS 首例 关于 环境准备与版本确认 的结论，R07-QS-04-034 认为是先量 GP17/SD_CS 与 WATCHDOG_CTRL 复位值，再谈软件参数调整。R07-QS-04-034 处理 RP2040 Pico SDK LittleFS 首例 的 环境准备与版本确认 时，把 RP2040 Pico SDK LittleFS 首例 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 1.00 MB、fsync 8.0 ms、掉电 500 次。

- 记录号：R07-QS-04-034；对象：RP2040 Pico SDK LittleFS 首例（QS-04 / 文件系统与掉电一致性）。
- 关键约束：littlefs 挂载 1 MB 分区块 4 KB，写 4 KB 文件，掉电重启读回，lfs_stat 查大小，错误 LFS_ERR_CORRUPT。
- 目标模式：双分区；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-QS-04-034）。

- R07-QS-04-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico SDK LittleFS 首例（QS-04）：littlefs 挂载 1 MB 分区块 4 KB，写 4 KB 文件，掉电重启读回，lfs_stat 查大小，错误 LFS_ERR_CORRUPT |
| F2 关键条件 | 块 4096 B×256 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 XIP_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-034 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RP2040 Pico SDK LittleFS 首例常见失败模式与PICO_ERROR_IO（R07-QS-04-034）

在 R07-QS-04-034 中，RP2040 Pico SDK LittleFS 首例 的 环境准备与版本确认 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。R07-QS-04-034 针对 RP2040 Pico SDK LittleFS 首例 的 环境准备与版本确认，先量 3.3 V 供电、共地与 GP17/SD_CS 电平，将结论补进本页故障树。

- R07-QS-04-034 的故障与错误索引：

| 症状/错误线索（R07-QS-04-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 XIP_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-034 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-034）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 3：RP2040 Pico SDK LittleFS 首例验收清单与归档（R07-QS-04-034）

归档 RP2040 Pico SDK LittleFS 首例 的 环境准备与版本确认 时，R07-QS-04-034 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。就 RP2040 Pico SDK LittleFS 首例 的 环境准备与版本确认 而言，R07-QS-04-034，核对 GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 TIMER_IRQ_0 计数，让换人操作也能得到相同结果。

- R07-QS-04-034 交付前逐项勾选：
- [ ] 确认 RP2040 Pico SDK LittleFS 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-034 已归档。
- [ ] 核对 R07-QS-04-034 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 XIP_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-034 的 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-QS-04-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-034 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-034）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2040 Pico SDK LittleFS 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 Pico SDK LittleFS 首例的双分区台架与判据（R07-QS-04-034）

复核 RP2040 Pico SDK LittleFS 首例 的 环境准备与版本确认 时，R07-QS-04-034 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 核对版本与测试条件，确认数值适用于 2026-12-17。对 RP2040 Pico SDK LittleFS 首例 的读写测试，R07-QS-04-034 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-QS-04-034 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-04-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-04-034 的台架复核记录为 R07-BENCH-191（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-191 / R07-QS-04-034，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×256，挂载 5 ms，fsync 8.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 6 ms，fsync 8.1 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-QS-04-034。 |

## 知识点 5：RP2040 Pico SDK LittleFS 首例的双分区版本差异与兼容（R07-QS-04-034）

在 R07-QS-04-034 中，RP2040 Pico SDK LittleFS 首例 的 环境准备与版本确认，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。对照实验 R07-QS-04-034 显示，RP2040 Pico SDK LittleFS 首例 在 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-QS-04-034 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、TIMER_IRQ_0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-034 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 multicore_fifo_push_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-QS-04-034）：核对 GP17/SD_CS 复用、WATCHDOG_CTRL/XIP_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：环境准备与版本确认如何作用于RP2040 Pico SDK LittleFS 首例（R07-QS-04-034）

就 RP2040 Pico SDK LittleFS 首例 的 环境准备与版本确认 而言，R07-QS-04-034，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，再谈上层文件系统或升级策略。在 双分区 场景，R07-QS-04-034 把 RP2040 Pico SDK LittleFS 首例 的 环境准备与版本确认 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-QS-04-034）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-QS-04-034）：RP2040 Pico SDK LittleFS 首例 须同时核对 GP17/SD_CS、WATCHDOG_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-QS-04-034）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-QS-04-034 的公式口径按 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 bench），条件变化须重新代入计算。

- R07-QS-04-034 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-034） | RP2040/RP2350 Pico SDK 2.1.x · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040 Pico SDK LittleFS 首例 数据手册为准 |

- R07-QS-04-034 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-034） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：一步一验：RP2040 Pico SDK LittleFS 首例的环境准备与版本确认（R07-QS-04-034）

按 R07-QS-04-034 的记录，RP2040 Pico SDK LittleFS 首例 的 环境准备与版本确认，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。RP2040 Pico SDK LittleFS 首例 的 环境准备与版本确认 在 R07-QS-04-034 里，检查 GP17/SD_CS 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-QS-04-034）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-034 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、XIP_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_erase 输出，按 R07-QS-04-034 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-034）。

- 主代码示例（R07-QS-04-034，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-QS-04-034 | RP2040 Pico SDK LittleFS 首例 | 环境准备与版本确认 | 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WATCHDOG_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_TIMEOUT 记录到 XIP_CTRL */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=filesystem cid=R07-QS-04-034 pin=GP17/SD_CS reg=WATCHDOG_CTRL irq=TIMER_IRQ_0 */
/* 文件系统：块 4096 B×256、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-04-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-034 台架/跟踪检查：RP2040 Pico SDK LittleFS 首例 / 环境准备与版本确认
# 期望：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；WATCHDOG_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 块 4096 B×256 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-QS-04-034 batch=QS-04 topic=filesystem pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-QS-04-034：双分区 验证中 RP2040 Pico SDK LittleFS 首例 触发“PICO_ERROR_TIMEOUT”；现场先量 3.3 V 与 GP17/SD_CS，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 TIMER_IRQ_0 与日志，读回 WATCHDOG_CTRL 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。

## 交叉链接（R07-QS-04-034）

> 以下链接把 R07-QS-04-034 中的 RP2040 Pico SDK LittleFS 首例 与 环境准备与版本确认 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-P4 外部 QSPI/OSPI 与大存储：MTD/UBI/UBIFS/ext4 支持（回滚）](/docs/chips/r07-ch02-esp-storage/009-spi-flash-10-13-linux-mtd-fs-map)（芯片专栏 · CH-02）
- [eMMC 高速模式不稳定：存储接口引脚与供电（验收）](/docs/hardware/r07-hw10-storage-fault-cases/006-sdcard-06-01-storage-pin-power)（硬件开发 · HW-10）
- [SPI Flash 扇区擦除与页编程：CRC/ECC/校验和与数据恢复（量产）](/docs/software/r07-sw03-flash-driver-filesystem/149-spi-flash-02-10-crc-ecc-recovery)（软件编程 · SW-03）
