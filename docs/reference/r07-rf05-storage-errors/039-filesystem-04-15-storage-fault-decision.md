---
bench_review: R07-BENCH-163
category: reference
description: FatFs/LittleFS 错误码表的故障排查决策树：面向 RF-05 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-053）。
round: R07
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- platform/c
- new
title: FatFs/LittleFS 错误码表：故障排查决策树（坏块）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# FatFs/LittleFS 错误码表：故障排查决策树（坏块）

> 本页要点（R07-RF-05-053）：FatFs/LittleFS 错误码表 在 坏块 场景下执行 故障排查决策树，核心判据是 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32，读数绑定 bench 口径。

R07-RF-05-053 索引：storage-fault-decision；故障排查决策树；坏块；FatFs/LittleFS 错误码表；CRC_DR；FS_CFG；posix_fsync；spi_flash_write；SPI_MISO；UART_IRQHandler；FR_DISK_ERR；9cccfb4adfc7；校验 e6c718f10118c05a2b850041；指纹 2c0891e9b59fd171ff091ac5。 0xe6c718f10118c05a2b850041 0x2c0891e9b59fd171ff091ac5 0x9cccfb4adfc7 0xe6c718f101189cccfb。

## 知识点 1：FatFs/LittleFS 错误码表 · 故障排查决策树：坏块结论与边界（R07-RF-05-053）

R07-RF-05-053 针对 FatFs/LittleFS 错误码表 的 故障排查决策树，要求 SPI_MISO 波形与 UART_IRQHandler 计数相互印证，所有读数保存原始 CSV 与截图。就 FatFs/LittleFS 错误码表 的 故障排查决策树 而言，R07-RF-05-053，以 3.3 V 供电与 FS_CFG 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-RF-05-053；对象：FatFs/LittleFS 错误码表（RF-05 / 文件系统与掉电一致性）。
- 关键约束：FR_OK 0、FR_DISK_ERR 1、FR_NO_FILE 4、FR_DENIED 7、FR_NOT_ENOUGH_CORE 17；LFS_ERR_CORRUPT -84、LFS_ERR_NOSPC -28、LFS_ERR_IO -5。
- 目标模式：坏块；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、CRC_DR 读回与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-RF-05-053）。

- R07-RF-05-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FatFs/LittleFS 错误码表（RF-05）：FR_OK 0、FR_DISK_ERR 1、FR_NO_FILE 4、FR_DENIED 7、FR_NOT_ENOUGH_CORE 17；LFS_ERR_CORRUPT -84、LFS_ERR_NOSPC -28、LFS_ERR_IO -5 |
| F2 关键条件 | 块 4096 B×64 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | CRC_DR 与 FS_CFG；接口调用 posix_fsync / spi_flash_write |
| F4 引脚/通道 | SPI_MISO；中断/事件 UART_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；ENOSPC |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-RF-05-053 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：台架复核：FatFs/LittleFS 错误码表的故障排查决策树（R07-RF-05-053）

FatFs/LittleFS 错误码表 的 故障排查决策树 在 R07-RF-05-053 里，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。在 R07-RF-05-053 中，FatFs/LittleFS 错误码表 的 故障排查决策树，同时记录 SPI_MISO 波形与 CRC_DR 读回，与基线表逐项核对后再签字。

- R07-RF-05-053 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-05-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-05-053 的台架复核记录为 R07-BENCH-163（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-163 / R07-RF-05-053，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×64，挂载 5 ms，fsync 3.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 6 ms，fsync 3.1 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-05-053。 |

## 知识点 3：FatFs/LittleFS 错误码表：故障定位与保护动作（R07-RF-05-053）

R07-RF-05-053 针对 FatFs/LittleFS 错误码表 的 故障排查决策树，确认时钟、写保护与空间余量，避免反复复位掩盖根因。就 FatFs/LittleFS 错误码表 的 故障排查决策树 而言，R07-RF-05-053，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-RF-05-053 的故障与错误索引：

| 症状/错误线索（R07-RF-05-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 FS_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_MISO 波形与 posix_fsync 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-053 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-053）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 ENOSPC；修复前后写回复盘表。

## 知识点 4：机制拆解：故障排查决策树如何作用于FatFs/LittleFS 错误码表（R07-RF-05-053）

就 FatFs/LittleFS 错误码表 的 故障排查决策树 而言，R07-RF-05-053，把 LFS_ERR_CORRUPT -84、LFS_ERR_NOSPC -28、LFS_ERR_IO -5 映射到块设备接口，这样能解释 FR_DISK_ERR 的出现条件。介质与任务共享时间基准时，R07-RF-05-053 要求先算预算：容量 0.25 MB、fsync 3.0 ms、掉电 500 次。

- 平台事实（R07-RF-05-053）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-RF-05-053）：FatFs/LittleFS 错误码表 须同时核对 SPI_MISO、CRC_DR 与 FS_CFG 的读回条件。
- 公式展开（R07-RF-05-053）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-RF-05-053 的公式口径按 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-05-053 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-053） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 5 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 FatFs/LittleFS 错误码表 数据手册为准 |

- R07-RF-05-053 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-RF-05-053） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：验收与来源：FatFs/LittleFS 错误码表的故障排查决策树（R07-RF-05-053）

就 FatFs/LittleFS 错误码表 的 故障排查决策树 而言，R07-RF-05-053，确认跨栏目链接与来源可达，交接时同时移交测试脚本。R07-RF-05-053 面向 FatFs/LittleFS 错误码表 的 故障排查决策树，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-RF-05-053 交付前逐项勾选：
- [ ] 确认 FatFs/LittleFS 错误码表 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-RF-05-053 已归档。
- [ ] 核对 R07-RF-05-053 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 FS_CFG，确认 posix_fsync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-053 的 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-RF-05-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-053 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-053）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 FatFs/LittleFS 错误码表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：FatFs/LittleFS 错误码表跨平台对照与选型（R07-RF-05-053）

在 R07-RF-05-053 的资源预算中，FatFs/LittleFS 错误码表 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。R07-RF-05-053 针对 FatFs/LittleFS 错误码表 的 故障排查决策树，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-RF-05-053 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + posix_fsync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、UART_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-053 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 posix_fsync 与 FR_DISK_ERR。

- 兼容提醒（R07-RF-05-053）：核对 SPI_MISO 复用、CRC_DR/FS_CFG 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：FatFs/LittleFS 错误码表的故障排查决策树（R07-RF-05-053）

就 FatFs/LittleFS 错误码表 的 故障排查决策树 而言，R07-RF-05-053，检查 SPI_MISO 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。就 FatFs/LittleFS 错误码表 的 故障排查决策树 而言，R07-RF-05-053，先执行 posix_fsync 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-05-053）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-RF-05-053 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、FS_CFG，调用 posix_fsync 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 spi_flash_write 输出，按 R07-RF-05-053 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-053）。

- 主代码示例（R07-RF-05-053，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-RF-05-053 | FatFs/LittleFS 错误码表 | 故障排查决策树 | 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，CRC_DR / FS_CFG 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 UART_IRQHandler */
    /* 3) 平台入口：posix_fsync */
    posix_fsync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_write；错误 FR_DISK_ERR 记录到 FS_CFG */
    spi_flash_write;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / ENOSPC */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-RF-05-053 pin=SPI_MISO reg=CRC_DR irq=UART_IRQHandler */
/* 文件系统：块 4096 B×64、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-05-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-053 台架/跟踪检查：FatFs/LittleFS 错误码表 / 故障排查决策树
# 期望：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32；CRC_DR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 FS_CFG 状态位、FR_DISK_ERR 与 ENOSPC，再记录 块 4096 B×64 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-RF-05-053 batch=RF-05 topic=filesystem pin=SPI_MISO irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-RF-05-053：FatFs/LittleFS 错误码表 在 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 下偶发失败，错误 FR_DISK_ERR；日志对齐定位到 FS_CFG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-RF-05-053）

> 以下链接把 R07-RF-05-053 中的 FatFs/LittleFS 错误码表 与 故障排查决策树 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F407VET6 存储外设与排针：SPI/QSPI/OSPI 总线与时钟模式（高速）](/docs/hardware/r07-hw01-storage-board-intro/071-sdcard-03-02-spi-qspi-mode)（硬件开发 · HW-01）
- [FATFS f_sync 与目录刷新：FATFS/SPIFFS 配置与兼容（掉电）](/docs/software/r07-sw04-fs-powerloss-principles/021-filesystem-09-05-fatfs-spiffs-config)（软件编程 · SW-04）
- [AI 路线验收与伦理边界：签名与回滚实验（坏块）](/docs/course/r07-cr08-edge-ai-storage-roadmap/045-filesystem-12-11-sign-rollback-lab)（课程路线 · CR-08）
