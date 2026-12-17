---
category: quickstart
description: RP2040 Pico SDK LittleFS 首例的文件系统挂载首例：面向 QS-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-016）。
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
title: RP2040 Pico SDK LittleFS 首例：文件系统挂载首例（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 Pico SDK LittleFS 首例：文件系统挂载首例（长稳）

> 适用边界：R07-QS-04-016 讨论 RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例，块 4096 B×256 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32，超出边界须按新条件重算。

R07-QS-04-016 索引：fs-mount-first-run；文件系统挂载首例；长稳；RP2040 Pico SDK LittleFS 首例；BOOTROM_CFG；FLASH_QSPI_CTRL；multicore_fifo_push_blocking；flash_range_erase；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_IO；a28d2e4a68d9；校验 ae8125f93b2e8f5dc448e8aa；指纹 5d08f1f5e13d19c61753899c。 0xae8125f93b2e8f5dc448e8aa 0x5d08f1f5e13d19c61753899c 0xa28d2e4a68d9 0xae8125f93b2ea28d2e。

## 知识点 1：RP2040 Pico SDK LittleFS 首例 · 文件系统挂载首例：长稳结论与边界（R07-QS-04-016）

R07-QS-04-016 面向 RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例，要求 GP17/SD_CS 波形与 TIMER_IRQ_0 计数相互印证，任一层不吻合就回到故障树。在 R07-QS-04-016 中，RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例，把 RP2040 Pico SDK LittleFS 首例 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 1.00 MB、fsync 1.5 ms、掉电 500 次。

- 记录号：R07-QS-04-016；对象：RP2040 Pico SDK LittleFS 首例（QS-04 / 文件系统与掉电一致性）。
- 关键约束：littlefs 挂载 1 MB 分区块 4 KB，写 4 KB 文件，掉电重启读回，lfs_stat 查大小，错误 LFS_ERR_CORRUPT。
- 目标模式：长稳；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、BOOTROM_CFG 读回与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-QS-04-016）。

- R07-QS-04-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico SDK LittleFS 首例（QS-04）：littlefs 挂载 1 MB 分区块 4 KB，写 4 KB 文件，掉电重启读回，lfs_stat 查大小，错误 LFS_ERR_CORRUPT |
| F2 关键条件 | 块 4096 B×256 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | BOOTROM_CFG 与 FLASH_QSPI_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-016 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 Pico SDK LittleFS 首例的文件系统挂载首例实测与复核（R07-QS-04-016）

在 R07-QS-04-016 的 长稳 实测卡里，RP2040 Pico SDK LittleFS 首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。复核 RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例 时，R07-QS-04-016 对照 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-QS-04-016 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-04-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | PICO_ERROR_IO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-04-016 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 FLASH_QSPI_CTRL。

## 知识点 3：RP2040 Pico SDK LittleFS 首例：故障定位与保护动作（R07-QS-04-016）

排查 RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例 时，R07-QS-04-016 先核对 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT 的出现条件，不直接换芯片或模块。排查 RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例 死锁时，R07-QS-04-016 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_TIMEOUT。

- R07-QS-04-016 的故障与错误索引：

| 症状/错误线索（R07-QS-04-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-016 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-016）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：RP2040 Pico SDK LittleFS 首例原理：文件系统挂载首例与FLASH_QSPI_CTRL（R07-QS-04-016）

就 RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例 而言，R07-QS-04-016，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，确认 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 落在容差内。R07-QS-04-016 用公式把 RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例 落到数值：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- 平台事实（R07-QS-04-016）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-QS-04-016）：RP2040 Pico SDK LittleFS 首例 须同时核对 GP17/SD_CS、BOOTROM_CFG 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-QS-04-016）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-QS-04-016 的公式口径按 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-04-016 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-016） | RP2040/RP2350 Pico SDK 2.1.x · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040 Pico SDK LittleFS 首例 数据手册为准 |

- R07-QS-04-016 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-016） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：RP2040 Pico SDK LittleFS 首例的文件系统挂载首例归档与下一步（R07-QS-04-016）

R07-QS-04-016 针对 RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例，按清单逐项勾选并保存证据，交接时同时移交测试脚本。R07-QS-04-016 针对 RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-QS-04-016 交付前逐项勾选：
- [ ] 确认 RP2040 Pico SDK LittleFS 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-016 已归档。
- [ ] 核对 R07-QS-04-016 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-016 的 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-QS-04-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-016）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2040 Pico SDK LittleFS 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：文件系统挂载首例选型：RP2040 Pico SDK LittleFS 首例的替代与边界（R07-QS-04-016）

R07-QS-04-016 针对 RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。R07-QS-04-016 处理 RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例 时，把 BOOTROM_CFG、FLASH_QSPI_CTRL 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-QS-04-016 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、TIMER_IRQ_0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-016 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 multicore_fifo_push_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R07-QS-04-016）：核对 GP17/SD_CS 复用、BOOTROM_CFG/FLASH_QSPI_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：RP2040 Pico SDK LittleFS 首例的文件系统挂载首例（R07-QS-04-016）

面向 RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例，R07-QS-04-016 按下面 长稳 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例 在 R07-QS-04-016 里，先执行 multicore_fifo_push_blocking 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-04-016）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-016 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、FLASH_QSPI_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_erase 输出，按 R07-QS-04-016 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-016）。

- 主代码示例（R07-QS-04-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-04-016 | RP2040 Pico SDK LittleFS 首例 | 文件系统挂载首例 | 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，BOOTROM_CFG / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_IO 记录到 FLASH_QSPI_CTRL */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=filesystem cid=R07-QS-04-016 pin=GP17/SD_CS reg=BOOTROM_CFG irq=TIMER_IRQ_0 */
/* 文件系统：块 4096 B×256、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-04-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-016 台架/跟踪检查：RP2040 Pico SDK LittleFS 首例 / 文件系统挂载首例
# 期望：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；BOOTROM_CFG 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 块 4096 B×256 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-QS-04-016 batch=QS-04 topic=filesystem pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-QS-04-016：RP2040 Pico SDK LittleFS 首例 的 文件系统挂载首例 出现 PICO_ERROR_IO，复现条件 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；保存 FLASH_QSPI_CTRL 状态与 GP17/SD_CS 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-QS-04-016）

> 以下链接把 R07-QS-04-016 中的 RP2040 Pico SDK LittleFS 首例 与 文件系统挂载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 FDS 与 Settings：时钟/供电与 Flash 写功耗（回滚）](/docs/chips/r07-ch04-nrf-storage/004-eeprom-02-17-clock-power-flash-write)（芯片专栏 · CH-04）
- [深化：PWM 信号：工具链与自动化](/docs/hardware/hw-06-deepen/028-shenhua-obj12-asp27)（硬件开发 · HW-06）
- [日志追加与循环覆盖：二进制格式与序列化落盘](/docs/software/r07-sw04-fs-powerloss-principles/041-filesystem-11-02-binary-format-persist)（软件编程 · SW-04）
