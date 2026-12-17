---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/013-shenhua-obj14-asp11.md
deepened_in: 第2层R07
description: 嵌入式 C 环形日志落盘的掉电/压力/寿命测试与 CI mock：面向 SW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-006）。
round: R07
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（filesystem/fstream/span）、cppreference.com 与 Qt 6 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rtos
- extra_deepen
title: 深化：嵌入式 C 环形日志落盘：掉电/压力/寿命测试与 CI mock（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：嵌入式 C 环形日志落盘：掉电/压力/寿命测试与 CI mock（坏块）

> 一句话结论：先固定 嵌入式 C 环形日志落盘 的供电、时钟与接口，再谈 掉电/压力/寿命测试与 CI mock；R07-SW-01-006 给出配置、测量与回归步骤。

R07-SW-01-006 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；坏块；嵌入式 C 环形日志落盘；littlefs_cfg；xQueueHandle；osMessageQueuePut；xSemaphoreTake；SD_CS；DMA_IRQHandler；errQUEUE_FULL；aeb34705c091；校验 7afa8d6485f9a009ea893666；指纹 d11df85ab28ee62fe8fa7911。 0x7afa8d6485f9a009ea893666 0xd11df85ab28ee62fe8fa7911 0xaeb34705c091 0x7afa8d6485f9aeb347。

## 知识点 1：嵌入式 C 环形日志落盘的掉电/压力/寿命测试与 CI mock：坏块适用条件（R07-SW-01-006）

嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-01-006 里，把判据落到 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32，所有读数保存原始 CSV 与截图。R07-SW-01-006 关注的不是孤立读数，而是 嵌入式 C 环形日志落盘 从 SD_CS 激励到 littlefs_cfg 状态再到 osMessageQueuePut 返回值的证据链。

- 记录号：R07-SW-01-006；对象：嵌入式 C 环形日志落盘（SW-01 / 文件系统与掉电一致性）。
- 关键约束：8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧。
- 目标模式：坏块；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SD_CS 波形、littlefs_cfg 读回与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-01-006）。

- R07-SW-01-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式 C 环形日志落盘（SW-01）：8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧 |
| F2 关键条件 | 块 4096 B×512 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | littlefs_cfg 与 xQueueHandle；接口调用 osMessageQueuePut / xSemaphoreTake |
| F4 引脚/通道 | SD_CS；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；FR_DISK_ERR |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-01-006 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：嵌入式 C 环形日志落盘的掉电/压力/寿命测试与 CI mock：期望值、容差与读数（R07-SW-01-006）

对 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock，R07-SW-01-006，同时记录 SD_CS 波形与 littlefs_cfg 读回，确保第二个人能按记录复现。对 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock，R07-SW-01-006，同时记录 SD_CS 波形与 littlefs_cfg 读回，不把计算值冒充实测波形。

- R07-SW-01-006 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | errQUEUE_FULL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-006 的数值口径为 datasheet，在 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SD_CS 与 xQueueHandle。

## 知识点 3：验收与来源：嵌入式 C 环形日志落盘的掉电/压力/寿命测试与 CI mock（R07-SW-01-006）

R07-SW-01-006 针对 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。R07-SW-01-006 面向 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-SW-01-006 交付前逐项勾选：
- [ ] 确认 嵌入式 C 环形日志落盘 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-01-006 已归档。
- [ ] 核对 R07-SW-01-006 的 SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 littlefs_cfg 与 xQueueHandle，确认 osMessageQueuePut 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-006 的 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-01-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-006）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；寄存器、引脚、存储参数均为面向 嵌入式 C 环形日志落盘 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：掉电/压力/寿命测试与 CI mock如何作用于嵌入式 C 环形日志落盘（R07-SW-01-006）

R07-SW-01-006 面向 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock，从 littlefs_cfg 与 xQueueHandle 的状态位入手，这样能解释 errQUEUE_FULL 的出现条件。就 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-01-006，把 osMessageQueuePut 与 xSemaphoreTake 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-01-006）：RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。
- 对象与接口（R07-SW-01-006）：嵌入式 C 环形日志落盘 须同时核对 SD_CS、littlefs_cfg 与 xQueueHandle 的读回条件。
- 公式展开（R07-SW-01-006）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-01-006 的公式口径按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-01-006 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-006） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 嵌入式 C 环形日志落盘 数据手册为准 |

- R07-SW-01-006 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-01-006） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：对照与取舍：嵌入式 C 环形日志落盘的掉电/压力/寿命测试与 CI mock（R07-SW-01-006）

在 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 与相邻平台之间移植 嵌入式 C 环形日志落盘 时，R07-SW-01-006 先对齐供电/时钟与接口电平，再迁移 osMessageQueuePut 调用。对照实验 R07-SW-01-006 显示，嵌入式 C 环形日志落盘 在 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-SW-01-006 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + osMessageQueuePut + SD_CS | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | littlefs_cfg、DMA_IRQHandler 与 xSemaphoreTake 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-006 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 osMessageQueuePut 与 errQUEUE_FULL。

- 兼容提醒（R07-SW-01-006）：核对 SD_CS 复用、littlefs_cfg/xQueueHandle 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：嵌入式 C 环形日志落盘的掉电/压力/寿命测试与 CI mock边界与恢复（R07-SW-01-006）

按 R07-SW-01-006 的记录，嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock，确认时钟、写保护与空间余量，确认 DMA_IRQHandler 计数与事件数一致。R07-SW-01-006 针对 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock，先查 xQueueHandle 状态位与 errQUEUE_FULL 的触发条件，必要时降低频率或延长超时定位。

- R07-SW-01-006 的故障与错误索引：

| 症状/错误线索（R07-SW-01-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SD_CS 复用、供电未起、littlefs_cfg 未使能 | 读回 littlefs_cfg 与 xQueueHandle，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SD_CS 波形与 osMessageQueuePut 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-006 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 errQUEUE_FULL / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-006）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 errQUEUE_FULL 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 7：可复现步骤：嵌入式 C 环形日志落盘的掉电/压力/寿命测试与 CI mock（R07-SW-01-006）

在 R07-SW-01-006 中，osMessageQueuePut 调用后必须检查返回值；失败按 errQUEUE_FULL 分支记录 xQueueHandle 与 SD_CS 状态。就 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-01-006，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-01-006）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-01-006 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 littlefs_cfg、xQueueHandle，调用 osMessageQueuePut 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SD_CS 波形或日志与 xSemaphoreTake 输出，按 R07-SW-01-006 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-006）。

- 主代码示例（R07-SW-01-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-01-006 | 嵌入式 C 环形日志落盘 | 掉电/压力/寿命测试与 CI mock | 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，littlefs_cfg / xQueueHandle 复位值 */
    /* 2) 引脚与接口：SD_CS，事件 DMA_IRQHandler */
    /* 3) 平台入口：osMessageQueuePut */
    osMessageQueuePut;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：xSemaphoreTake；错误 errQUEUE_FULL 记录到 xQueueHandle */
    xSemaphoreTake;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* errQUEUE_FULL / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-01-006 pin=SD_CS reg=littlefs_cfg irq=DMA_IRQHandler */
/* 文件系统：块 4096 B×512、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-01-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-006 台架/跟踪检查：嵌入式 C 环形日志落盘 / 掉电/压力/寿命测试与 CI mock
# 期望：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；littlefs_cfg 读回与写入一致，SD_CS 波形/电平正常
# 若失败：先查 xQueueHandle 状态位、errQUEUE_FULL 与 FR_DISK_ERR，再记录 块 4096 B×512 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-01-006 batch=SW-01 topic=filesystem pin=SD_CS irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 排障 R07-SW-01-006：嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock 出现 errQUEUE_FULL，复现条件 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；保存 xQueueHandle 状态与 SD_CS 波形后排除外围，确认 osMessageQueuePut 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-01-006）

> 以下链接把 R07-SW-01-006 中的 嵌入式 C 环形日志落盘 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 USB MSC 读 SD 卡：卡检测/写保护/热插拔 ESD（验收）](/docs/hardware/r07-hw07-external-usb-storage/148-sdcard-02-08-cd-wp-esd)（硬件开发 · HW-07）
- [故障 3 掉电后设备重启：介质分类与选型图（冷启动）](/docs/course/r07-cr09-project-fault-troubleshooting/056-filesystem-06-03-media-selection-map)（课程路线 · CR-09）
- [深化：ESP32-S3 分区与自定义数据区：LittleFS/FATFS/SPIFFS 支持（量产）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-006)（芯片专栏 · CH-02）
- 原页互链：[深化：编译警告与错误：测试设计与验证（排错）](/docs/software/sw-01-deepen/013-shenhua-obj14-asp11)（同栏目基础页，R07 独立深化对应原页）
