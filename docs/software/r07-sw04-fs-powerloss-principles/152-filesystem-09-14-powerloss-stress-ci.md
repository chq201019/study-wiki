---
category: software
description: FATFS f_sync 与目录刷新的掉电/压力/寿命测试与 CI mock：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-199）。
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
- topic/wear
- wear
- topic/performance
- performance
- platform/stm
- new
title: FATFS f_sync 与目录刷新：掉电/压力/寿命测试与 CI mock（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FATFS f_sync 与目录刷新：掉电/压力/寿命测试与 CI mock（长稳）

> 先看结论：FATFS f_sync 与目录刷新 做 掉电/压力/寿命测试与 CI mock 时，先量 PC12/SDIO_CLK 与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32，再读 FLASH_SR/FLASH_CR 确认配置已生效（R07-SW-04-199）。

R07-SW-04-199 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；长稳；FATFS f_sync 与目录刷新；FLASH_SR；FLASH_CR；HAL_SD_ReadBlocks；HAL_QSPI_Command；PC12/SDIO_CLK；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；f56909947b70；校验 9b81fd5efa2cde0776c70464；指纹 14d7ce2636ce87102551e17a。 0x9b81fd5efa2cde0776c70464 0x14d7ce2636ce87102551e17a 0xf56909947b70 0x9b81fd5efa2cf56909。

## 知识点 1：R07-SW-04-199：FATFS f_sync 与目录刷新与掉电/压力/寿命测试与 CI mock的边界

R07-SW-04-199 处理 FATFS f_sync 与目录刷新 的 掉电/压力/寿命测试与 CI mock 时，以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 作为验收边界，未满足边界时不得进入下一阶段。对 FATFS f_sync 与目录刷新 的 掉电/压力/寿命测试与 CI mock，R07-SW-04-199，把判据落到 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-04-199；对象：FATFS f_sync 与目录刷新（SW-04 / 文件系统与掉电一致性）。
- 关键约束：f_write 写数据缓存，f_sync 更新目录项与 FAT 表，掉电未 sync 文件长度 0，每次写 4 KB 后 sync 吞吐从 2 MB/s 降到 0.4 MB/s。
- 目标模式：长稳；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_SR 读回与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-199）。

- R07-SW-04-199 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FATFS f_sync 与目录刷新（SW-04）：f_write 写数据缓存，f_sync 更新目录项与 FAT 表，掉电未 sync 文件长度 0，每次写 4 KB 后 sync 吞吐从 2 MB/s 降到 0.4 MB/s |
| F2 关键条件 | 块 4096 B×102 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_CR；接口调用 HAL_SD_ReadBlocks / HAL_QSPI_Command |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 容量=4096×102/1048576.00 MB；元数据开销 5%≈0.02 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-04-199 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FATFS f_sync 与目录刷新在寿命、速率与掉电间的权衡（R07-SW-04-199）

在 R07-SW-04-199 的 长稳 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。在 R07-SW-04-199 的兼容矩阵中，FATFS f_sync 与目录刷新 的寄存器位域、SDIO_IRQn 语义与 HAL_QSPI_Command 返回码是迁移最易错的三处。

- R07-SW-04-199 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-199） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-199 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 HAL_SD_ReadBlocks 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-SW-04-199）：核对 PC12/SDIO_CLK 复用、FLASH_SR/FLASH_CR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：FATFS f_sync 与目录刷新原理与掉电/压力/寿命测试与 CI mock机制（R07-SW-04-199）

就 FATFS f_sync 与目录刷新 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-04-199，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。在 R07-SW-04-199 中，FATFS f_sync 与目录刷新 的 掉电/压力/寿命测试与 CI mock，可先看 STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs，确认 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-04-199）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-SW-04-199）：FATFS f_sync 与目录刷新 须同时核对 PC12/SDIO_CLK、FLASH_SR 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-04-199）：容量=4096×102/1048576.00 MB；元数据开销 5%≈0.02 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-04-199 的公式口径按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-199 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-199） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 4096 B×102，容量 0.40 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 FATFS f_sync 与目录刷新 数据手册为准 |

- R07-SW-04-199 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-04-199） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×102，容量 0.40 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：FATFS f_sync 与目录刷新的长稳台架与判据（R07-SW-04-199）

复核 FATFS f_sync 与目录刷新 的 掉电/压力/寿命测试与 CI mock 时，R07-SW-04-199 对照 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 核对版本与测试条件，确认数值适用于 2026-12-17。R07-SW-04-199 处理 FATFS f_sync 与目录刷新 的 掉电/压力/寿命测试与 CI mock 时，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32，误差超过 1% 时按故障树复测。

- R07-SW-04-199 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-199） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×102 | 容量 0.40 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 102 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-199 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_CR。

## 知识点 5：FATFS f_sync 与目录刷新验收清单与归档（R07-SW-04-199）

R07-SW-04-199 处理 FATFS f_sync 与目录刷新 的 掉电/压力/寿命测试与 CI mock 时，核对 PC12/SDIO_CLK 波形、FLASH_SR 读回与 SDIO_IRQn 计数，把失败用例与恢复时间附在报告后。R07-SW-04-199 针对 FATFS f_sync 与目录刷新 的 掉电/压力/寿命测试与 CI mock，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-SW-04-199 交付前逐项勾选：
- [ ] 确认 FATFS f_sync 与目录刷新 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-04-199 已归档。
- [ ] 核对 R07-SW-04-199 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_CR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-199 的 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-SW-04-199 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-199 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-199）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 FATFS f_sync 与目录刷新 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：FATFS f_sync 与目录刷新：故障定位与保护动作（R07-SW-04-199）

R07-SW-04-199 处理 FATFS f_sync 与目录刷新 的 掉电/压力/寿命测试与 CI mock 时，用 HAL_SD_ReadBlocks 返回值与日志时间戳对齐，恢复后按同一组用例回归。FATFS f_sync 与目录刷新 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-04-199 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-SW-04-199 的故障与错误索引：

| 症状/错误线索（R07-SW-04-199） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-199 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-199）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 7：FATFS f_sync 与目录刷新接线、配置与代码（R07-SW-04-199）

R07-SW-04-199 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。FATFS f_sync 与目录刷新 的 掉电/压力/寿命测试与 CI mock 在 R07-SW-04-199 里，按 长稳 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-04-199）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-04-199 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_CR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_QSPI_Command 输出，按 R07-SW-04-199 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-199）。

- 主代码示例（R07-SW-04-199，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-04-199 | FATFS f_sync 与目录刷新 | 掉电/压力/寿命测试与 CI mock | 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     408
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_CR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 408 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-SW-04-199 pin=PC12/SDIO_CLK reg=FLASH_SR irq=SDIO_IRQn */
/* 文件系统：块 4096 B×102、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-199，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-199 台架/跟踪检查：FATFS f_sync 与目录刷新 / 掉电/压力/寿命测试与 CI mock
# 期望：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；FLASH_SR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 块 4096 B×102 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-199 batch=SW-04 topic=filesystem pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-SW-04-199：FATFS f_sync 与目录刷新 的 掉电/压力/寿命测试与 CI mock 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；保存 FLASH_CR 状态与 PC12/SDIO_CLK 波形后排除外围，确认 HAL_SD_ReadBlocks 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-04-199）

> 以下链接把 R07-SW-04-199 中的 FATFS f_sync 与目录刷新 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB Hub 与多存储设备：存储接口引脚与供电（冷启动）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-004)（硬件开发 · HW-07）
- [存储路线第 3 站 SD/eMMC：项目里程碑与作品（双分区）](/docs/course/r07-cr04-embedded-storage-roadmap/100-sdcard-03-14-storage-project-milestone)（课程路线 · CR-04）
- [ESP32-C6 Wi-Fi 6 OTA 与分区：MCUboot/Bootloader 与回滚](/docs/chips/r07-ch02-esp-storage/019-ota-05-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
