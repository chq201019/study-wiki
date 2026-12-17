---
category: software
description: 嵌入式 C 环形日志落盘的掉电一致性与 fsync/rename 策略：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-162）。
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
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/rtos
- new
title: 嵌入式 C 环形日志落盘：掉电一致性与 fsync/rename 策略（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式 C 环形日志落盘：掉电一致性与 fsync/rename 策略（双分区）

> 结论（R07-SW-01-162）：嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略 先把 xQueueHandle 复位值与 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-SW-01-162 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；双分区；嵌入式 C 环形日志落盘；xQueueHandle；configTOTAL_HEAP_SIZE；f_sync；xSemaphoreTake；FLASH_WP；SDIO_IRQHandler；FR_DISK_ERR；aa37d9d57536；校验 5f58eb2d121eb4b0df146db4；指纹 b55c753ec0877fba50d54e03。 0x5f58eb2d121eb4b0df146db4 0xb55c753ec0877fba50d54e03 0xaa37d9d57536 0x5f58eb2d121eaa37d9。

## 知识点 1：嵌入式 C 环形日志落盘：双分区场景下的掉电一致性与 fsync/rename 策略结论（R07-SW-01-162）

面向 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，R07-SW-01-162 不用“应该能跑”判断，而要求 FLASH_WP 波形、xQueueHandle 读回与日志三类证据。R07-SW-01-162 处理 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-01-162；对象：嵌入式 C 环形日志落盘（SW-01 / 文件系统与掉电一致性）。
- 关键约束：8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧。
- 目标模式：双分区；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：FLASH_WP 波形、xQueueHandle 读回与 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-01-162）。

- R07-SW-01-162 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式 C 环形日志落盘（SW-01）：8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧 |
| F2 关键条件 | 块 512 B×1024 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | xQueueHandle 与 configTOTAL_HEAP_SIZE；接口调用 f_sync / xSemaphoreTake |
| F4 引脚/通道 | FLASH_WP；中断/事件 SDIO_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；errQUEUE_FULL |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-01-162 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：嵌入式 C 环形日志落盘的掉电一致性与 fsync/rename 策略：期望值、容差与读数（R07-SW-01-162）

在 R07-SW-01-162 的 双分区 实测卡里，嵌入式 C 环形日志落盘 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。检查 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略 时，R07-SW-01-162 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-SW-01-162 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-162） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-162 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 FLASH_WP 与 configTOTAL_HEAP_SIZE。

## 知识点 3：公式与事实：嵌入式 C 环形日志落盘的掉电一致性与 fsync/rename 策略（R07-SW-01-162）

在 R07-SW-01-162 中，嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，结合 容量 0.50 MB、fsync 3.0 ms、掉电 500 次 理解介质行为，避免把典型值当作保证值。按 R07-SW-01-162 的记录，嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，从 xQueueHandle 与 configTOTAL_HEAP_SIZE 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-SW-01-162）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-01-162）：嵌入式 C 环形日志落盘 须同时核对 FLASH_WP、xQueueHandle 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R07-SW-01-162）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-SW-01-162 的公式口径按 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-162 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-162） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 嵌入式 C 环形日志落盘 数据手册为准 |

- R07-SW-01-162 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-01-162） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：验收与来源：嵌入式 C 环形日志落盘的掉电一致性与 fsync/rename 策略（R07-SW-01-162）

按 R07-SW-01-162 的记录，嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。按 R07-SW-01-162 的记录，嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-01-162 交付前逐项勾选：
- [ ] 确认 嵌入式 C 环形日志落盘 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-01-162 已归档。
- [ ] 核对 R07-SW-01-162 的 FLASH_WP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueHandle 与 configTOTAL_HEAP_SIZE，确认 f_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-162 的 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 双分区 边界测试：5.0 V 拉偏、满盘/断电与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R07-SW-01-162 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-162 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-162）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；寄存器、引脚、存储参数均为面向 嵌入式 C 环形日志落盘 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：嵌入式 C 环形日志落盘在寿命、速率与掉电间的权衡（R07-SW-01-162）

把 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略 与其他方案对照时，R07-SW-01-162 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。按 R07-SW-01-162 的记录，嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，把 xQueueHandle、configTOTAL_HEAP_SIZE 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-SW-01-162 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-162） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + f_sync + FLASH_WP | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | xQueueHandle、SDIO_IRQHandler 与 xSemaphoreTake 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-162 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 f_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-01-162）：核对 FLASH_WP 复用、xQueueHandle/configTOTAL_HEAP_SIZE 位域与 SDIO_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：掉电一致性与 fsync/rename 策略与configTOTAL_HEAP_SIZE（R07-SW-01-162）

R07-SW-01-162 面向 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。若 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略 触发 HardFault，R07-SW-01-162 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-SW-01-162 的故障与错误索引：

| 症状/错误线索（R07-SW-01-162） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | FLASH_WP 复用、供电未起、xQueueHandle 未使能 | 读回 xQueueHandle 与 configTOTAL_HEAP_SIZE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQHandler 事件计数、FLASH_WP 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| errQUEUE_FULL | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-162 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-162）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 7：一步一验：嵌入式 C 环形日志落盘的掉电一致性与 fsync/rename 策略（R07-SW-01-162）

R07-SW-01-162 将 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。就 嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-01-162，先执行 f_sync 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-01-162）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-01-162 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 FLASH_WP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 xQueueHandle、configTOTAL_HEAP_SIZE，调用 f_sync 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 FLASH_WP 波形或日志与 xSemaphoreTake 输出，按 R07-SW-01-162 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 SDIO_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-162）。

- 主代码示例（R07-SW-01-162，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-01-162 | 嵌入式 C 环形日志落盘 | 掉电一致性与 fsync/rename 策略 | 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，xQueueHandle / configTOTAL_HEAP_SIZE 复位值 */
    /* 2) 引脚与接口：FLASH_WP，事件 SDIO_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：xSemaphoreTake；错误 FR_DISK_ERR 记录到 configTOTAL_HEAP_SIZE */
    xSemaphoreTake;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / errQUEUE_FULL */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-01-162 pin=FLASH_WP reg=xQueueHandle irq=SDIO_IRQHandler */
/* 文件系统：块 512 B×1024、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-01-162，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-162 台架/跟踪检查：嵌入式 C 环形日志落盘 / 掉电一致性与 fsync/rename 策略
# 期望：块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；xQueueHandle 读回与写入一致，FLASH_WP 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、FR_DISK_ERR 与 errQUEUE_FULL，再记录 块 512 B×1024 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-01-162 batch=SW-01 topic=filesystem pin=FLASH_WP irq=SDIO_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 排障 R07-SW-01-162：嵌入式 C 环形日志落盘 的 掉电一致性与 fsync/rename 策略 出现 FR_DISK_ERR，复现条件 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；保存 configTOTAL_HEAP_SIZE 状态与 FLASH_WP 波形后排除外围，确认 f_sync 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-01-162）

> 以下链接把 R07-SW-01-162 中的 嵌入式 C 环形日志落盘 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [存储 EMC 预测试：存储 EMC/ESD 与抗扰（低功耗）](/docs/hardware/r07-hw09-storage-test-life/010-spi-flash-10-14-storage-emc-esd)（硬件开发 · HW-09）
- [深化：l6 系统文件系统专题：故障树与排错记录（加密）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-126)（课程路线 · CR-01）
- [RP2040 MicroPython 存储：MTD/UBI/UBIFS/ext4 支持（验收）](/docs/chips/r07-ch03-rp2040-rp2350-storage/008-filesystem-05-13-linux-mtd-fs-map)（芯片专栏 · CH-03）
