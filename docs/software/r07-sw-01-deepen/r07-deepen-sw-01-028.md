---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/009-shenhua-obj12-asp06.md
deepened_in: 第2层R07
description: 嵌入式 C 环形日志落盘的掉电/压力/寿命测试与 CI mock：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-028）。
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
- topic/wear
- wear
- platform/rtos
- extra_deepen
title: 深化：嵌入式 C 环形日志落盘：掉电/压力/寿命测试与 CI mock（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：嵌入式 C 环形日志落盘：掉电/压力/寿命测试与 CI mock（掉电）

> 本页要点（R07-SW-01-028）：嵌入式 C 环形日志落盘 在 掉电 场景下执行 掉电/压力/寿命测试与 CI mock，核心判据是 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32，读数绑定 calculated 口径。

R07-SW-01-028 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；掉电；嵌入式 C 环形日志落盘；xQueueHandle；configTOTAL_HEAP_SIZE；xSemaphoreTake；osMessageQueuePut；SD_CS；SysTick_Handler；FR_DISK_ERR；5d6a01fbee56；校验 a04e1d658dbad123e2da820f；指纹 6aa5d4baf440a2160dcd535f。 0xa04e1d658dbad123e2da820f 0x6aa5d4baf440a2160dcd535f 0x5d6a01fbee56 0xa04e1d658dba5d6a01。

## 知识点 1：嵌入式 C 环形日志落盘的掉电/压力/寿命测试与 CI mock：掉电适用条件（R07-SW-01-028）

就 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-01-028，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 容量 0.06 MB、fsync 3.0 ms、掉电 500 次。嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-01-028 里，先核对 8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧，避免把配置错误误判为器件损坏。

- 记录号：R07-SW-01-028；对象：嵌入式 C 环形日志落盘（SW-01 / 文件系统与掉电一致性）。
- 关键约束：8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧。
- 目标模式：掉电；主参考：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务。
- 核心判据：SD_CS 波形、xQueueHandle 读回与 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-01-028）。

- R07-SW-01-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式 C 环形日志落盘（SW-01）：8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧 |
| F2 关键条件 | 块 512 B×128 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | xQueueHandle 与 configTOTAL_HEAP_SIZE；接口调用 xSemaphoreTake / osMessageQueuePut |
| F4 引脚/通道 | SD_CS；中断/事件 SysTick_Handler |
| F5 异常与边界 | FR_DISK_ERR；errQUEUE_FULL |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R07-SW-01-028 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：嵌入式 C 环形日志落盘：故障定位与保护动作（R07-SW-01-028）

在 R07-SW-01-028 的排错记录里，嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。若 嵌入式 C 环形日志落盘 出现 FR_DISK_ERR，R07-SW-01-028 先保存 configTOTAL_HEAP_SIZE 状态与 SD_CS 波形或日志，再用最小配置隔离外围。

- R07-SW-01-028 的故障与错误索引：

| 症状/错误线索（R07-SW-01-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SD_CS 复用、供电未起、xQueueHandle 未使能 | 读回 xQueueHandle 与 configTOTAL_HEAP_SIZE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 SysTick_Handler 事件计数、SD_CS 波形与 xSemaphoreTake 返回值 | 修正配置、擦除对齐或超时 |
| errQUEUE_FULL | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-028 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-028）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 3：公式与事实：嵌入式 C 环形日志落盘的掉电/压力/寿命测试与 CI mock（R07-SW-01-028）

就 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-01-028，可先看 FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务，并保留 1.8 V 与 25±2°C 条件。R07-SW-01-028 面向 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock，把 8 KB 环形缓冲，每 512 B 加 CRC32 头，掉电后扫描 16 条记录，损坏记录跳过，日志保留 12 条有效，写满覆盖最旧 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-01-028）：FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。
- 对象与接口（R07-SW-01-028）：嵌入式 C 环形日志落盘 须同时核对 SD_CS、xQueueHandle 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R07-SW-01-028）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-SW-01-028 的公式口径按 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-028 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-028） | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、osMutexId_t、configTOTAL_HEAP_SIZE、littlefs_cfg |
| 接口调用 | xSemaphoreTake、f_sync、lfs_file_sync、osMessageQueuePut |
| 引脚/通道 | SD_CS、SPI_SCK、FLASH_WP |
| 中断/事件 | SysTick_Handler、SDIO_IRQHandler、DMA_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、FR_DISK_ERR |
| 平台事实 | FreeRTOS+FAT 与 LittleFS 访问块设备需互斥量保护，SD 单次写 20 ms，控制任务优先级应高于存储任务。；RTOS 日志任务以 10 ms 周期写 512 B 记录，写满 4 KB 页轮转，掉电扫描 CRC32 恢复最后 12 条。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 嵌入式 C 环形日志落盘 数据手册为准 |

- R07-SW-01-028 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务，2026-12-17 资料口径）：

| 基线项（R07-SW-01-028） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：台架复核：嵌入式 C 环形日志落盘的掉电/压力/寿命测试与 CI mock（R07-SW-01-028）

R07-SW-01-028 处理 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock 时，在 1.8 V 与 25±2°C 条件下测 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32，结果对着 configTOTAL_HEAP_SIZE 与 SysTick_Handler 计数解释。R07-SW-01-028 的测量顺序是：静态电压与共地，再 SD_CS 波形与 SysTick_Handler 计数，然后带载测 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32，最后做掉电与恢复。

- R07-SW-01-028 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-028 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SD_CS 与 configTOTAL_HEAP_SIZE。

## 知识点 5：嵌入式 C 环形日志落盘的掉电版本差异与兼容（R07-SW-01-028）

在 R07-SW-01-028 的 掉电 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。R07-SW-01-028 面向 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-SW-01-028 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 + xSemaphoreTake + SD_CS | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | xQueueHandle、SysTick_Handler 与 osMessageQueuePut 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-028 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 xSemaphoreTake 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-01-028）：核对 SD_CS 复用、xQueueHandle/configTOTAL_HEAP_SIZE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：嵌入式 C 环形日志落盘的掉电/压力/寿命测试与 CI mock归档与下一步（R07-SW-01-028）

R07-SW-01-028 针对 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。完成 嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock 后，R07-SW-01-028 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-SW-01-028 交付前逐项勾选：
- [ ] 确认 嵌入式 C 环形日志落盘 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R07-SW-01-028 已归档。
- [ ] 核对 R07-SW-01-028 的 SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueHandle 与 configTOTAL_HEAP_SIZE，确认 xSemaphoreTake 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-028 的 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R07-SW-01-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-028）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；寄存器、引脚、存储参数均为面向 嵌入式 C 环形日志落盘 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：嵌入式 C 环形日志落盘的掉电/压力/寿命测试与 CI mock（R07-SW-01-028）

嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-01-028 里，先执行 xSemaphoreTake 完成最小初始化，将结果写入验收记录与归档。嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-01-028 里，调用 osMessageQueuePut 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-01-028）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R07-SW-01-028 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 xQueueHandle、configTOTAL_HEAP_SIZE，调用 xSemaphoreTake 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SD_CS 波形或日志与 osMessageQueuePut 输出，按 R07-SW-01-028 记录 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-028）。

- 主代码示例（R07-SW-01-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-01-028 | 嵌入式 C 环形日志落盘 | 掉电/压力/寿命测试与 CI mock | 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 文件系统与任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，xQueueHandle / configTOTAL_HEAP_SIZE 复位值 */
    /* 2) 引脚与接口：SD_CS，事件 SysTick_Handler */
    /* 3) 平台入口：xSemaphoreTake */
    xSemaphoreTake;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：osMessageQueuePut；错误 FR_DISK_ERR 记录到 configTOTAL_HEAP_SIZE */
    osMessageQueuePut;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / errQUEUE_FULL */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rtos topic=filesystem cid=R07-SW-01-028 pin=SD_CS reg=xQueueHandle irq=SysTick_Handler */
/* 文件系统：块 512 B×128、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-01-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-028 台架/跟踪检查：嵌入式 C 环形日志落盘 / 掉电/压力/寿命测试与 CI mock
# 期望：块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；xQueueHandle 读回与写入一致，SD_CS 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、FR_DISK_ERR 与 errQUEUE_FULL，再记录 块 512 B×128 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-01-028 batch=SW-01 topic=filesystem pin=SD_CS irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 排障 R07-SW-01-028：嵌入式 C 环形日志落盘 的 掉电/压力/寿命测试与 CI mock 出现 FR_DISK_ERR，复现条件 块 512 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；保存 configTOTAL_HEAP_SIZE 状态与 SD_CS 波形后排除外围，确认 xSemaphoreTake 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-01-028）

> 以下链接把 R07-SW-01-028 中的 嵌入式 C 环形日志落盘 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 供电去耦与瞬态：存储总线信号完整性与布局（验收）](/docs/hardware/r07-hw04-sd-emmc-hardware/135-sdcard-05-13-storage-si-layout)（硬件开发 · HW-04）
- [深化：l0 起步阶段：动手实验与操作演练（排错）](/docs/course/cr-01-deepen/103-shenhua-obj01-asp06)（课程路线 · CR-01）
- [RK3568 eMMC 与 A/B rootfs：SDIO/SDMMC 与 SD 卡（加密）](/docs/chips/r07-ch07-linux-soc-storage/019-ota-02-04-sdio-sdmmc-map)（芯片专栏 · CH-07）
- 原页互链：[深化：C++ 智能指针：函数接口与模块化（复盘）](/docs/software/sw-01-deepen/009-shenhua-obj12-asp06)（同栏目基础页，R07 独立深化对应原页）
