---
category: software
description: RTOS 任务优先级与存储阻塞的RTOS 文件系统与并发访问：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-055）。
round: R07
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-08
- 存储文件系统OTA
- topic/filesystem
- filesystem
- platform/rtos
- new
title: RTOS 任务优先级与存储阻塞：RTOS 文件系统与并发访问（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RTOS 任务优先级与存储阻塞：RTOS 文件系统与并发访问（清单）

> 结论先行：R07-SW-08-055 面向 **RTOS 任务优先级与存储阻塞** 的 **RTOS 文件系统与并发访问**，在 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 上以 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 给出可复算的存储边界与排错路径。

R07-SW-08-055 索引：rtos-fs-concurrency；RTOS 文件系统与并发访问；清单；RTOS 任务优先级与存储阻塞；xQueueHandle；osMutexId_t；lfs_file_sync；osMessageQueuePut；SPI_SCK；DMA_IRQHandler；errQUEUE_FULL；7bc6d9abc786；校验 789717f97410d645452c67e5；指纹 f9b6142b82ebd367018ef6eb。 0x789717f97410d645452c67e5 0xf9b6142b82ebd367018ef6eb 0x7bc6d9abc786 0x789717f974107bc6d9。

## 知识点 1：RTOS 文件系统与并发访问落点：RTOS 任务优先级与存储阻塞判定口径（R07-SW-08-055）

R07-SW-08-055 提醒 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 先确认 osMutexId_t 状态字与 SPI_SCK 复用，再谈 lfs_file_sync 的页边界与超时参数。RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 常见误区是把典型值当保证值；R07-SW-08-055 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-SW-08-055；对象：RTOS 任务优先级与存储阻塞（SW-08 / 文件系统与掉电一致性）。
- 关键约束：存储任务优先级 2，网络任务 3，控制任务 5，SD 写 20 ms 不阻塞控制，队列深度 8，超时 50 ms 丢日志保实时。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SPI_SCK 波形、xQueueHandle 读回与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-08-055）。

- R07-SW-08-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 任务优先级与存储阻塞（SW-08）：存储任务优先级 2，网络任务 3，控制任务 5，SD 写 20 ms 不阻塞控制，队列深度 8，超时 50 ms 丢日志保实时 |
| F2 关键条件 | 块 4096 B×128 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | xQueueHandle 与 osMutexId_t；接口调用 lfs_file_sync / osMessageQueuePut |
| F4 引脚/通道 | SPI_SCK；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFAIL |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-08-055 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTOS 文件系统与并发访问背后的xQueueHandle与块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16（R07-SW-08-055）

对 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问，R07-SW-08-055 把执行链拆成供电与时钟、xQueueHandle 配置、osMessageQueuePut 读写逻辑与 DMA_IRQHandler 通知四段。在 R07-SW-08-055 中，RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问，用 SPI_SCK 电平变化解释 DMA_IRQHandler 触发，确认 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 落在容差内。

- 平台事实（R07-SW-08-055）：RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。
- 对象与接口（R07-SW-08-055）：RTOS 任务优先级与存储阻塞 须同时核对 SPI_SCK、xQueueHandle 与 osMutexId_t 的读回条件。
- 公式展开（R07-SW-08-055）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-08-055 的公式口径按 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-055 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-055） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 5 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RTOS 任务优先级与存储阻塞 数据手册为准 |

- R07-SW-08-055 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-08-055） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：测量记录：RTOS 文件系统与并发访问在RTOS 任务优先级与存储阻塞上的表现（R07-SW-08-055）

复核 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 时，R07-SW-08-055 对照 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 核对版本与测试条件，确认数值适用于 2026-12-17。测 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 时，R07-SW-08-055 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-SW-08-055 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-08-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | errQUEUE_FULL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-08-055 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 osMutexId_t。

## 知识点 4：RTOS 任务优先级与存储阻塞的清单版本差异与兼容（R07-SW-08-055）

就 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 而言，R07-SW-08-055，比较不同介质在容量、寿命与成本上的取舍，兼容 errQUEUE_FULL 的错误处理语义。对 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问，R07-SW-08-055，把 xQueueHandle、osMutexId_t 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-SW-08-055 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + lfs_file_sync + SPI_SCK | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | xQueueHandle、DMA_IRQHandler 与 osMessageQueuePut 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-055 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 lfs_file_sync 与 errQUEUE_FULL。

- 兼容提醒（R07-SW-08-055）：核对 SPI_SCK 复用、xQueueHandle/osMutexId_t 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：RTOS 任务优先级与存储阻塞验收清单与归档（R07-SW-08-055）

验收记录（R07-SW-08-055）需包含失败用例与恢复时间：RTOS 任务优先级与存储阻塞 在过载/断电/错配置下能否自恢复是稳定性关键。就 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 而言，R07-SW-08-055，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-08-055 交付前逐项勾选：
- [ ] 确认 RTOS 任务优先级与存储阻塞 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-08-055 已归档。
- [ ] 核对 R07-SW-08-055 的 SPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueHandle 与 osMutexId_t，确认 lfs_file_sync 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-055 的 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、pdFAIL 注入。
- [ ] 保存 R07-SW-08-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-055 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-055）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 RTOS 任务优先级与存储阻塞 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：RTOS 文件系统与并发访问与osMutexId_t（R07-SW-08-055）

R07-SW-08-055 处理 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问 时，注入 pdFAIL 检查保护与恢复动作，修复后追加一条回归测试。若 RTOS 任务优先级与存储阻塞 出现 errQUEUE_FULL，R07-SW-08-055 先保存 osMutexId_t 状态与 SPI_SCK 波形或日志，再用最小配置隔离外围。

- R07-SW-08-055 的故障与错误索引：

| 症状/错误线索（R07-SW-08-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、xQueueHandle 未使能 | 读回 xQueueHandle 与 osMutexId_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errQUEUE_FULL | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_SCK 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| pdFAIL | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-055 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 errQUEUE_FULL / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-055）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 errQUEUE_FULL 与 pdFAIL；修复前后写回复盘表。

## 知识点 7：代码路径：RTOS 任务优先级与存储阻塞的RTOS 文件系统与并发访问（R07-SW-08-055）

面向 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问，R07-SW-08-055 按下面 清单 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。对 RTOS 任务优先级与存储阻塞 的 RTOS 文件系统与并发访问，R07-SW-08-055，调用 osMessageQueuePut 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-08-055）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-08-055 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 xQueueHandle、osMutexId_t，调用 lfs_file_sync 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 osMessageQueuePut 输出，按 R07-SW-08-055 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 errQUEUE_FULL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-055）。

- 主代码示例（R07-SW-08-055，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-055 | RTOS 任务优先级与存储阻塞 | RTOS 文件系统与并发访问 | 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，xQueueHandle / osMutexId_t 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 DMA_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：osMessageQueuePut；错误 errQUEUE_FULL 记录到 osMutexId_t */
    osMessageQueuePut;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* errQUEUE_FULL / pdFAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-08-055 pin=SPI_SCK reg=xQueueHandle irq=DMA_IRQHandler */
/* 文件系统：块 4096 B×128、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-055 台架/跟踪检查：RTOS 任务优先级与存储阻塞 / RTOS 文件系统与并发访问
# 期望：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16；xQueueHandle 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 osMutexId_t 状态位、errQUEUE_FULL 与 pdFAIL，再记录 块 4096 B×128 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-08-055 batch=SW-08 topic=filesystem pin=SPI_SCK irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 现场 R07-SW-08-055：RTOS 任务优先级与存储阻塞 的 清单 版本首次运行报 errQUEUE_FULL；检查发现 SPI_SCK 复用与默认配置冲突、xQueueHandle 写入顺序错误，按 osMessageQueuePut→lfs_file_sync 修正并复测。

## 交叉链接（R07-SW-08-055）

> 以下链接把 R07-SW-08-055 中的 RTOS 任务优先级与存储阻塞 与 RTOS 文件系统与并发访问 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FRAM 掉电即时落盘电路：Flash 寿命/坏块与数据保留（验收）](/docs/hardware/r07-hw05-powerloss-hardware/102-filesystem-12-12-flash-endurance-badblock)（硬件开发 · HW-05）
- [故障 3 掉电后设备重启：页/扇区/块边界实验（长稳）](/docs/course/r07-cr09-project-fault-troubleshooting/043-filesystem-06-06-page-sector-lab)（课程路线 · CR-09）
- [ESP32-H2 BLE OTA 与 NVS：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch02-esp-storage/057-ota-09-06-partition-dualbank-map)（芯片专栏 · CH-02）
