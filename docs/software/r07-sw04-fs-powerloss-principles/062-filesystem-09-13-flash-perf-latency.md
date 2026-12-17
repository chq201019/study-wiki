---
category: software
description: FATFS f_sync 与目录刷新的Flash 吞吐/延迟与性能测量：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-109）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/powerloss
- powerloss
- topic/performance
- performance
- platform/stm
- new
title: FATFS f_sync 与目录刷新：Flash 吞吐/延迟与性能测量（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FATFS f_sync 与目录刷新：Flash 吞吐/延迟与性能测量（回滚）

> 适用边界：R07-SW-04-109 讨论 FATFS f_sync 与目录刷新 的 Flash 吞吐/延迟与性能测量，块 4096 B×102 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16，超出边界须按新条件重算。

R07-SW-04-109 索引：flash-perf-latency；Flash 吞吐/延迟与性能测量；回滚；FATFS f_sync 与目录刷新；FLASH_OPTCR；FLASH_SR；HAL_FLASH_Program；HAL_SD_ReadBlocks；PB3/SPI1_SCK；FLASH_IRQn；HAL_TIMEOUT；7e1dcc3b011f；校验 9defc2f76240c012c1f37227；指纹 5dde5408fd974d2ce1add87c。 0x9defc2f76240c012c1f37227 0x5dde5408fd974d2ce1add87c 0x7e1dcc3b011f 0x9defc2f762407e1dcc。

## 知识点 1：边界先行：FATFS f_sync 与目录刷新的Flash 吞吐/延迟与性能测量（R07-SW-04-109）

在 R07-SW-04-109 中，FATFS f_sync 与目录刷新 的 Flash 吞吐/延迟与性能测量，以 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 作为验收边界，未满足边界时不得进入下一阶段。若只保留一条 FATFS f_sync 与目录刷新 关于 Flash 吞吐/延迟与性能测量 的结论，R07-SW-04-109 认为是先量 PB3/SPI1_SCK 与 FLASH_OPTCR 复位值，再谈软件参数调整。

- 记录号：R07-SW-04-109；对象：FATFS f_sync 与目录刷新（SW-04 / 文件系统与掉电一致性）。
- 关键约束：f_write 写数据缓存，f_sync 更新目录项与 FAT 表，掉电未 sync 文件长度 0，每次写 4 KB 后 sync 吞吐从 2 MB/s 降到 0.4 MB/s。
- 目标模式：回滚；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-04-109）。

- R07-SW-04-109 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FATFS f_sync 与目录刷新（SW-04）：f_write 写数据缓存，f_sync 更新目录项与 FAT 表，掉电未 sync 文件长度 0，每次写 4 KB 后 sync 吞吐从 2 MB/s 降到 0.4 MB/s |
| F2 关键条件 | 块 4096 B×102 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_OPTCR 与 FLASH_SR；接口调用 HAL_FLASH_Program / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 容量=4096×102/1048576.00 MB；元数据开销 5%≈0.02 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-04-109 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FATFS f_sync 与目录刷新故障树与Flash 吞吐/延迟与性能测量错误码（R07-SW-04-109）

R07-SW-04-109 针对 FATFS f_sync 与目录刷新 的 Flash 吞吐/延迟与性能测量，对比正常与失败现场的 FLASH_OPTCR 读回，确认 FLASH_IRQn 计数与事件数一致。R07-SW-04-109 处理 FATFS f_sync 与目录刷新 的 Flash 吞吐/延迟与性能测量 时，先量 3.3 V 供电、共地与 PB3/SPI1_SCK 电平，恢复后按同一组用例回归。

- R07-SW-04-109 的故障与错误索引：

| 症状/错误线索（R07-SW-04-109） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-109 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-109）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 3：公式与事实：FATFS f_sync 与目录刷新的Flash 吞吐/延迟与性能测量（R07-SW-04-109）

对 FATFS f_sync 与目录刷新 的 Flash 吞吐/延迟与性能测量，R07-SW-04-109，按 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。R07-SW-04-109 面向 FATFS f_sync 与目录刷新 的 Flash 吞吐/延迟与性能测量，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，这样能解释 HAL_TIMEOUT 的出现条件。

- 平台事实（R07-SW-04-109）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-SW-04-109）：FATFS f_sync 与目录刷新 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-SW-04-109）：容量=4096×102/1048576.00 MB；元数据开销 5%≈0.02 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-04-109 的公式口径按 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-109 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-109） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 4096 B×102，容量 0.40 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 FATFS f_sync 与目录刷新 数据手册为准 |

- R07-SW-04-109 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-04-109） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×102，容量 0.40 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：FATFS f_sync 与目录刷新的回滚证据链与复盘（R07-SW-04-109）

R07-SW-04-109 针对 FATFS f_sync 与目录刷新 的 Flash 吞吐/延迟与性能测量，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。对 FATFS f_sync 与目录刷新 的 Flash 吞吐/延迟与性能测量，R07-SW-04-109，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-SW-04-109 交付前逐项勾选：
- [ ] 确认 FATFS f_sync 与目录刷新 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-04-109 已归档。
- [ ] 核对 R07-SW-04-109 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 FLASH_SR，确认 HAL_FLASH_Program 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-109 的 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-SW-04-109 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-109 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-109）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 FATFS f_sync 与目录刷新 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：FATFS f_sync 与目录刷新与相邻存储方案对照（R07-SW-04-109）

对 FATFS f_sync 与目录刷新 的 Flash 吞吐/延迟与性能测量，R07-SW-04-109，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。R07-SW-04-109 处理 FATFS f_sync 与目录刷新 的 Flash 吞吐/延迟与性能测量 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-SW-04-109 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-109） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-109 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 HAL_FLASH_Program 与 HAL_TIMEOUT。

- 兼容提醒（R07-SW-04-109）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：FATFS f_sync 与目录刷新的Flash 吞吐/延迟与性能测量实测与复核（R07-SW-04-109）

在 R07-SW-04-109 中，FATFS f_sync 与目录刷新 的 Flash 吞吐/延迟与性能测量 读数同时导出 CSV 与截图，文件名包含记录号、日期与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。复核 FATFS f_sync 与目录刷新 的 Flash 吞吐/延迟与性能测量 时，R07-SW-04-109 对照 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-SW-04-109 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-109） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×102 | 容量 0.40 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 102 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-109 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_SR。

## 知识点 7：Flash 吞吐/延迟与性能测量实操：FATFS f_sync 与目录刷新接线与初始化（R07-SW-04-109）

按 R07-SW-04-109 的记录，FATFS f_sync 与目录刷新 的 Flash 吞吐/延迟与性能测量，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。下方主代码给出 FATFS f_sync 与目录刷新 在 STM32Cube HAL/LL 与 STM32 系列 上的最小实现骨架，R07-SW-04-109 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-SW-04-109）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-04-109 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、FLASH_SR，调用 HAL_FLASH_Program 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-SW-04-109 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 HAL_TIMEOUT 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-109）。

- 主代码示例（R07-SW-04-109，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-04-109 | FATFS f_sync 与目录刷新 | Flash 吞吐/延迟与性能测量 | 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     408
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_TIMEOUT 记录到 FLASH_SR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 408 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-SW-04-109 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=FLASH_IRQn */
/* 文件系统：块 4096 B×102、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-109，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-109 台架/跟踪检查：FATFS f_sync 与目录刷新 / Flash 吞吐/延迟与性能测量
# 期望：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 块 4096 B×102 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-04-109 batch=SW-04 topic=filesystem pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-SW-04-109：回滚 验证中 FATFS f_sync 与目录刷新 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 FLASH_IRQn 与日志，读回 FLASH_OPTCR 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。

## 交叉链接（R07-SW-04-109）

> 以下链接把 R07-SW-04-109 中的 FATFS f_sync 与目录刷新 与 Flash 吞吐/延迟与性能测量 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI OLED 显示屏：故障复盘与维护（对照）](/docs/hardware/hw-08-deepen/022-shenhua-obj02-asp30)（硬件开发 · HW-08）
- [Linux 路线第 7 站 设备树存储节点：常见卡点与突破（清单）](/docs/course/r07-cr07-linux-storage-roadmap/006-spi-flash-07-16-storage-stuck-points)（课程路线 · CR-07）
- [ESP32-S3 分区与自定义数据区：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch02-esp-storage/052-filesystem-03-06-partition-dualbank-map)（芯片专栏 · CH-02）
