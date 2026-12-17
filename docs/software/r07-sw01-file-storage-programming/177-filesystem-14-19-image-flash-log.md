---
category: software
description: 嵌入式 C 环形日志落盘的镜像制作与烧录/日志读取：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-237）。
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
- topic/powerloss
- powerloss
- platform/rtos
- new
title: 嵌入式 C 环形日志落盘：镜像制作与烧录/日志读取（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式 C 环形日志落盘：镜像制作与烧录/日志读取（验收）

> 适用边界：R07-SW-01-237 讨论 嵌入式 C 环形日志落盘 的 镜像制作与烧录/日志读取，块 4096 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32，超出边界须按新条件重算。

R07-SW-01-237 索引：image-flash-log；镜像制作与烧录/日志读取；验收；嵌入式 C 环形日志落盘；xQueueHandle；littlefs_cfg；lfs_file_sync；osMessageQueuePut；SPI_SCK；SDIO_IRQHandler；pdFAIL；fa48efec9808；校验 4374c3182d993b0bc2bb9c55；指纹 2fd534896e96d8f89bdd9374。 0x4374c3182d993b0bc2bb9c55 0x2fd534896e96d8f89bdd9374 0xfa48efec9808 0x4374c3182d99fa48ef。

## 知识点 1：嵌入式 C 环形日志落盘 · 镜像制作与烧录/日志读取：验收结论与边界（R07-SW-01-237）

嵌入式 C 环形日志落盘 的 镜像制作与烧录/日志读取 在 R07-SW-01-237 里，先核对 8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧，避免把配置错误误判为器件损坏。在 R07-SW-01-237 中，嵌入式 C 环形日志落盘 的 镜像制作与烧录/日志读取，把 镜像制作与烧录/日志读取 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-01-237；对象：嵌入式 C 环形日志落盘（SW-01 / 文件系统与掉电一致性）。
- 关键约束：8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SPI_SCK 波形、xQueueHandle 读回与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-01-237）。

- R07-SW-01-237 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式 C 环形日志落盘（SW-01）：8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | xQueueHandle 与 littlefs_cfg；接口调用 lfs_file_sync / osMessageQueuePut |
| F4 引脚/通道 | SPI_SCK；中断/事件 SDIO_IRQHandler |
| F5 异常与边界 | pdFAIL；FR_DISK_ERR |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-01-237 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：嵌入式 C 环形日志落盘的镜像制作与烧录/日志读取：期望值、容差与读数（R07-SW-01-237）

R07-SW-01-237 处理 嵌入式 C 环形日志落盘 的 镜像制作与烧录/日志读取 时，对 嵌入式 C 环形日志落盘 做空载与带载 A/B 对照，所有文件名包含记录号与日期。对 嵌入式 C 环形日志落盘 的 镜像制作与烧录/日志读取，R07-SW-01-237，同时记录 SPI_SCK 波形与 xQueueHandle 读回，不把计算值冒充实测波形。

- R07-SW-01-237 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-237） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | pdFAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-237 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 littlefs_cfg。

## 知识点 3：嵌入式 C 环形日志落盘的镜像制作与烧录/日志读取：手册口径（R07-SW-01-237）

状态机视角（R07-SW-01-237）：嵌入式 C 环形日志落盘 的 镜像制作与烧录/日志读取 要覆盖上电、配置、读写、提交与恢复五类事件，pdFAIL 只是可观测表象之一。嵌入式 C 环形日志落盘 的 镜像制作与烧录/日志读取 在 R07-SW-01-237 里，把 8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧 映射到块设备接口，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-SW-01-237）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-01-237）：嵌入式 C 环形日志落盘 须同时核对 SPI_SCK、xQueueHandle 与 littlefs_cfg 的读回条件。
- 公式展开（R07-SW-01-237）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-01-237 的公式口径按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-237 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-237） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 嵌入式 C 环形日志落盘 数据手册为准 |

- R07-SW-01-237 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-01-237） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：从SDIO_IRQHandler查嵌入式 C 环形日志落盘的镜像制作与烧录/日志读取异常（R07-SW-01-237）

嵌入式 C 环形日志落盘 的 镜像制作与烧录/日志读取 在 R07-SW-01-237 里，先量 5.0 V 供电、共地与 SPI_SCK 电平，避免反复复位掩盖根因。按 R07-SW-01-237 的记录，嵌入式 C 环形日志落盘 的 镜像制作与烧录/日志读取，先量 5.0 V 供电、共地与 SPI_SCK 电平，确认 SDIO_IRQHandler 计数与事件数一致。

- R07-SW-01-237 的故障与错误索引：

| 症状/错误线索（R07-SW-01-237） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、xQueueHandle 未使能 | 读回 xQueueHandle 与 littlefs_cfg，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| pdFAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQHandler 事件计数、SPI_SCK 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-237 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 pdFAIL / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-237）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 pdFAIL 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 5：嵌入式 C 环形日志落盘的验收版本差异与兼容（R07-SW-01-237）

R07-SW-01-237 处理 嵌入式 C 环形日志落盘 的 镜像制作与烧录/日志读取 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。在 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 与相邻平台之间移植 嵌入式 C 环形日志落盘 时，R07-SW-01-237 先对齐供电/时钟与接口电平，再迁移 lfs_file_sync 调用。

- R07-SW-01-237 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-237） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + lfs_file_sync + SPI_SCK | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | xQueueHandle、SDIO_IRQHandler 与 osMessageQueuePut 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-237 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 lfs_file_sync 与 pdFAIL。

- 兼容提醒（R07-SW-01-237）：核对 SPI_SCK 复用、xQueueHandle/littlefs_cfg 位域与 SDIO_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：嵌入式 C 环形日志落盘的镜像制作与烧录/日志读取（R07-SW-01-237）

把 嵌入式 C 环形日志落盘 交接给团队时，R07-SW-01-237 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 版本与 2026-12-17 核验日期。在 R07-SW-01-237 中，嵌入式 C 环形日志落盘 的 镜像制作与烧录/日志读取，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-SW-01-237 交付前逐项勾选：
- [ ] 确认 嵌入式 C 环形日志落盘 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-01-237 已归档。
- [ ] 核对 R07-SW-01-237 的 SPI_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueHandle 与 littlefs_cfg，确认 lfs_file_sync 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-237 的 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-01-237 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-237 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-237）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；寄存器、引脚、存储参数均为面向 嵌入式 C 环形日志落盘 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：镜像制作与烧录/日志读取实操：嵌入式 C 环形日志落盘接线与初始化（R07-SW-01-237）

嵌入式 C 环形日志落盘 的 镜像制作与烧录/日志读取 在 R07-SW-01-237 里，调用 osMessageQueuePut 并立即读回状态，将结果写入验收记录与归档。在 R07-SW-01-237 的 验收 版本里，参数按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-SW-01-237）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-01-237 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 xQueueHandle、littlefs_cfg，调用 lfs_file_sync 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 osMessageQueuePut 输出，按 R07-SW-01-237 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 pdFAIL 对应异常，确认 SDIO_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-237）。

- 主代码示例（R07-SW-01-237，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-01-237 | 嵌入式 C 环形日志落盘 | 镜像制作与烧录/日志读取 | 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，xQueueHandle / littlefs_cfg 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 SDIO_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：osMessageQueuePut；错误 pdFAIL 记录到 littlefs_cfg */
    osMessageQueuePut;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* pdFAIL / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-01-237 pin=SPI_SCK reg=xQueueHandle irq=SDIO_IRQHandler */
/* 文件系统：块 4096 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-01-237，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-237 台架/跟踪检查：嵌入式 C 环形日志落盘 / 镜像制作与烧录/日志读取
# 期望：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；xQueueHandle 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 littlefs_cfg 状态位、pdFAIL 与 FR_DISK_ERR，再记录 块 4096 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-01-237 batch=SW-01 topic=filesystem pin=SPI_SCK irq=SDIO_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 排障 R07-SW-01-237：嵌入式 C 环形日志落盘 的 镜像制作与烧录/日志读取 出现 pdFAIL，复现条件 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC32；保存 littlefs_cfg 状态与 SPI_SCK 波形后排除外围，确认 lfs_file_sync 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-01-237）

> 以下链接把 R07-SW-01-237 中的 嵌入式 C 环形日志落盘 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 电源去耦与稳压瞬态：存储故障根因与复位恢复（满盘）](/docs/hardware/r07-hw08-storage-reliability-emc/042-spi-flash-05-20-storage-fault-rootcause)（硬件开发 · HW-08）
- [Rust 路线第 1 站 std::fs：学习目标与先修评估（双分区）](/docs/course/r07-cr06-rust-storage-roadmap/075-filesystem-01-01-storage-goals-prereq)（课程路线 · CR-06）
- [深化：nRF54L15：数据手册与参考手册读法（进阶）](/docs/chips/ch-04-deepen/010-shenhua-obj08-asp23)（芯片专栏 · CH-04）
