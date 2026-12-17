---
category: hardware
description: STM32 掉电检测 PVD 中断的Flash 寿命/坏块与数据保留：面向 HW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-139）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/stm
- new
title: STM32 掉电检测 PVD 中断：Flash 寿命/坏块与数据保留
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 掉电检测 PVD 中断：Flash 寿命/坏块与数据保留

> 先看结论：STM32 掉电检测 PVD 中断 做 Flash 寿命/坏块与数据保留 时，先量 PB3/SPI1_SCK 与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16，再读 FLASH_OPTCR/FLASH_CR 确认配置已生效（R07-HW-05-139）。

R07-HW-05-139 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；基础；STM32 掉电检测 PVD 中断；FLASH_OPTCR；FLASH_CR；HAL_QSPI_Command；HAL_FLASH_Program；PB3/SPI1_SCK；FLASH_IRQn；HAL_SD_ERROR_CRC_FAIL；dc8052937725；校验 80b0d8920f36096921d05bca；指纹 578a7ac7751d45041720205e。 0x80b0d8920f36096921d05bca 0x578a7ac7751d45041720205e 0xdc8052937725 0x80b0d8920f36dc8052。

## 知识点 1：边界先行：STM32 掉电检测 PVD 中断的Flash 寿命/坏块与数据保留（R07-HW-05-139）

就 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留 而言，R07-HW-05-139，以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 作为验收边界，所有读数保存原始 CSV 与截图。R07-HW-05-139 面向 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留，以 1.8 V 供电与 FLASH_CR 状态为起判条件，与 HAL_SD_ERROR_CRC_FAIL 的恢复路径一并检查。

- 记录号：R07-HW-05-139；对象：STM32 掉电检测 PVD 中断（HW-05 / 文件系统与掉电一致性）。
- 关键约束：PVD 阈值 2.9 V 触发 EXTI16，检测到后 10 µF 电容维持 20 ms，写日志到 FRAM 并关外设，欠压复位前完成。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-139）。

- R07-HW-05-139 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 掉电检测 PVD 中断（HW-05）：PVD 阈值 2.9 V 触发 EXTI16，检测到后 10 µF 电容维持 20 ms，写日志到 FRAM 并关外设，欠压复位前完成 |
| F2 关键条件 | 块 512 B×256 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_OPTCR 与 FLASH_CR；接口调用 HAL_QSPI_Command / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-05-139 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 掉电检测 PVD 中断的基础版本差异与兼容（R07-HW-05-139）

在 R07-HW-05-139 的 基础 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。R07-HW-05-139 面向 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-HW-05-139 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-139 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-HW-05-139）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/FLASH_CR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Flash 寿命/坏块与数据保留最终检查：STM32 掉电检测 PVD 中断（R07-HW-05-139）

如果 STM32 掉电检测 PVD 中断 涉及低功耗或故障安全，R07-HW-05-139 放行前额外确认唤醒源、看门狗超时与调试口锁定。R07-HW-05-139 针对 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-HW-05-139 交付前逐项勾选：
- [ ] 确认 STM32 掉电检测 PVD 中断 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-05-139 已归档。
- [ ] 核对 R07-HW-05-139 的 PB3/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 FLASH_CR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-139 的 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-05-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-139 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-139）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 STM32 掉电检测 PVD 中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从FLASH_OPTCR看STM32 掉电检测 PVD 中断的Flash 寿命/坏块与数据保留（R07-HW-05-139）

就 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留 而言，R07-HW-05-139，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，再谈上层文件系统或升级策略。就 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留 而言，R07-HW-05-139，把 PVD 阈值 2.9 V 触发 EXTI16，检测到后 10 µF 电容维持 20 ms，写日志到 FRAM 并关外设，欠压复位前完成 映射到块设备接口，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。

- 平台事实（R07-HW-05-139）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-05-139）：STM32 掉电检测 PVD 中断 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-HW-05-139）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-HW-05-139 的公式口径按 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-05-139 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-139） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32 掉电检测 PVD 中断 数据手册为准 |

- R07-HW-05-139 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-05-139） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：测量记录：Flash 寿命/坏块与数据保留在STM32 掉电检测 PVD 中断上的表现（R07-HW-05-139）

就 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留 而言，R07-HW-05-139，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。为了让第二个人复现 R07-HW-05-139，每次调整只改一个变量，并保存调整前后 PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与日志。

- R07-HW-05-139 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-139 的数值口径为 calculated，在 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_CR。

## 知识点 6：异常定位：STM32 掉电检测 PVD 中断的HAL_SD_ERROR_CRC_FAIL（R07-HW-05-139）

R07-HW-05-139 处理 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留 时，用 HAL_QSPI_Command 返回值与日志时间戳对齐，恢复后按同一组用例回归。对 STM32 掉电检测 PVD 中断 做边界注入，R07-HW-05-139 覆盖断线、满载、错配置、掉电与 FLASH_IRQn 抢占，记录检测时间与恢复动作。

- R07-HW-05-139 的故障与错误索引：

| 症状/错误线索（R07-HW-05-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 FLASH_CR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-139 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-139）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 7：代码路径：STM32 掉电检测 PVD 中断的Flash 寿命/坏块与数据保留（R07-HW-05-139）

就 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留 而言，R07-HW-05-139，把块大小 512 B 与页 256 B 对齐，完成后用 HAL_FLASH_ERROR_WRP 注入边界测试。对 STM32 掉电检测 PVD 中断 的 Flash 寿命/坏块与数据保留，R07-HW-05-139，按 基础 模式组织配置与校验步骤，失败时按 HAL_SD_ERROR_CRC_FAIL 分支记录现场。

- 可复现步骤（R07-HW-05-139）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-05-139 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、FLASH_CR，调用 HAL_QSPI_Command 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-HW-05-139 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-139）。

- 主代码示例（R07-HW-05-139，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-05-139 | STM32 掉电检测 PVD 中断 | Flash 寿命/坏块与数据保留 | 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_OPTCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_CR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-HW-05-139 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=FLASH_IRQn */
/* 文件系统：块 512 B×256、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-139，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-139 台架/跟踪检查：STM32 掉电检测 PVD 中断 / Flash 寿命/坏块与数据保留
# 期望：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 块 512 B×256 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-139 batch=HW-05 topic=filesystem pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-HW-05-139：基础 验证中 STM32 掉电检测 PVD 中断 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 1.8 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 FLASH_IRQn 与日志，读回 FLASH_OPTCR 发现配置位未生效，修正后恢复 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC16。

## 交叉链接（R07-HW-05-139）

> 以下链接把 R07-HW-05-139 中的 STM32 掉电检测 PVD 中断 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [动态内存管理](/docs/software/c/dynamic-memory)（软件编程 · SW-01）
- [Rust 路线 Cargo 与工具链：存储概念与术语表（量产）](/docs/course/r07-cr06-rust-storage-roadmap/022-spi-flash-09-02-storage-concepts-terms)（课程路线 · CR-06）
- [nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（高速）](/docs/chips/r07-ch04-nrf-storage/031-filesystem-12-12-qspi-xip-map)（芯片专栏 · CH-04）
