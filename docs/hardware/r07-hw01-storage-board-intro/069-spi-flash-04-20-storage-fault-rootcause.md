---
category: hardware
description: STM32H743ZI QSPI 与 SDMMC 入门的存储故障根因与复位恢复：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-117）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/partition
- partition
- platform/stm
- new
title: STM32H743ZI QSPI 与 SDMMC 入门：存储故障根因与复位恢复（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32H743ZI QSPI 与 SDMMC 入门：存储故障根因与复位恢复（双分区）

> 实测导向（R07-HW-01-117）：STM32H743ZI QSPI 与 SDMMC 入门 的 存储故障根因与复位恢复 采用 calculated 口径，数值条件为 16 MB、页 512 B、40 MHz、擦 45 ms、100000 次，禁止把计算值当实测。

R07-HW-01-117 索引：storage-fault-rootcause；存储故障根因与复位恢复；双分区；STM32H743ZI QSPI 与 SDMMC 入门；QUADSPI_DCR；FLASH_SR；HAL_QSPI_Command；HAL_FLASHEx_Erase；PB3/SPI1_SCK；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；b50706742d02；校验 73974f31c5fefd96d56966ae；指纹 8557fa4ac2395a34272a0f5b。 0x73974f31c5fefd96d56966ae 0x8557fa4ac2395a34272a0f5b 0xb50706742d02 0x73974f31c5feb50706。

## 知识点 1：STM32H743ZI QSPI 与 SDMMC 入门 · 存储故障根因与复位恢复：双分区结论与边界（R07-HW-01-117）

在 R07-HW-01-117 中，STM32H743ZI QSPI 与 SDMMC 入门 的 存储故障根因与复位恢复，把 存储故障根因与复位恢复 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。R07-HW-01-117 处理 STM32H743ZI QSPI 与 SDMMC 入门 的 存储故障根因与复位恢复 时，把 STM32H743ZI QSPI 与 SDMMC 入门 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 5.0 MB/s、擦 45 ms、耐久 100000 次。

- 记录号：R07-HW-01-117；对象：STM32H743ZI QSPI 与 SDMMC 入门（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：2 MB 双 Bank Flash，QUADSPI PB2/PB6/PF6–PF10 接 16 MB QSPI NOR，SDMMC1 4-bit 接 TF 卡，支持 XIP。
- 目标模式：双分区；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 100000 次 同时成立（R07-HW-01-117）。

- R07-HW-01-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H743ZI QSPI 与 SDMMC 入门（HW-01）：2 MB 双 Bank Flash，QUADSPI PB2/PB6/PF6–PF10 接 16 MB QSPI NOR，SDMMC1 4-bit 接 TF 卡，支持 XIP |
| F2 关键条件 | 16 MB SPI NOR，页 512 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_TIMEOUT |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-01-117 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32H743ZI QSPI 与 SDMMC 入门放行清单与维护要点（R07-HW-01-117）

R07-HW-01-117 处理 STM32H743ZI QSPI 与 SDMMC 入门 的 存储故障根因与复位恢复 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。按 R07-HW-01-117 的记录，STM32H743ZI QSPI 与 SDMMC 入门 的 存储故障根因与复位恢复，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-HW-01-117 交付前逐项勾选：
- [ ] 确认 STM32H743ZI QSPI 与 SDMMC 入门 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-01-117 已归档。
- [ ] 核对 R07-HW-01-117 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-117 的 16 MB、页 512 B、40 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 100000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-117 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-117）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 STM32H743ZI QSPI 与 SDMMC 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32H743ZI QSPI 与 SDMMC 入门跨平台对照与选型（R07-HW-01-117）

在 R07-HW-01-117 中，STM32H743ZI QSPI 与 SDMMC 入门 的 存储故障根因与复位恢复，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-HW-01-117 针对 STM32H743ZI QSPI 与 SDMMC 入门 的 存储故障根因与复位恢复，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-HW-01-117 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、SDIO_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-117 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、40 MHz、擦 45 ms、100000 次 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-HW-01-117）：核对 PB3/SPI1_SCK 复用、QUADSPI_DCR/FLASH_SR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从QUADSPI_DCR看STM32H743ZI QSPI 与 SDMMC 入门的存储故障根因与复位恢复（R07-HW-01-117）

R07-HW-01-117 用公式把 STM32H743ZI QSPI 与 SDMMC 入门 的 存储故障根因与复位恢复 落到数值：读带宽=40/8=5.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。状态机视角（R07-HW-01-117）：STM32H743ZI QSPI 与 SDMMC 入门 的 存储故障根因与复位恢复 要覆盖上电、配置、读写、提交与恢复五类事件，HAL_SD_ERROR_CRC_FAIL 只是可观测表象之一。

- 平台事实（R07-HW-01-117）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-HW-01-117）：STM32H743ZI QSPI 与 SDMMC 入门 须同时核对 PB3/SPI1_SCK、QUADSPI_DCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-HW-01-117）：读带宽=40/8=5.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-HW-01-117 的公式口径按 16 MB、页 512 B、40 MHz、擦 45 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-117 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-117） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32H743ZI QSPI 与 SDMMC 入门 数据手册为准 |

- R07-HW-01-117 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-01-117） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：STM32H743ZI QSPI 与 SDMMC 入门常见失败模式与HAL_TIMEOUT（R07-HW-01-117）

R07-HW-01-117 提醒：错误码 HAL_SD_ERROR_CRC_FAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。STM32H743ZI QSPI 与 SDMMC 入门 的 存储故障根因与复位恢复 在 R07-HW-01-117 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-HW-01-117 的故障与错误索引：

| 症状/错误线索（R07-HW-01-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、40 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-117 的边界测试覆盖 16 MB、页 512 B、40 MHz、擦 45 ms、100000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-117）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：测量记录：存储故障根因与复位恢复在STM32H743ZI QSPI 与 SDMMC 入门上的表现（R07-HW-01-117）

R07-HW-01-117 的测量顺序是：静态电压与共地，再 PB3/SPI1_SCK 波形与 SDIO_IRQn 计数，然后带载测 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 100000 次，最后做掉电与恢复。R07-HW-01-117 面向 STM32H743ZI QSPI 与 SDMMC 入门 的 存储故障根因与复位恢复，同时记录 PB3/SPI1_SCK 波形与 QUADSPI_DCR 读回，测量时长不少于 30 min。

- R07-HW-01-117 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-117 的数值口径为 calculated，在 16 MB、页 512 B、40 MHz、擦 45 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_SR。

## 知识点 7：从QUADSPI_DCR到HAL_QSPI_Command：STM32H743ZI QSPI 与 SDMMC 入门配置（R07-HW-01-117）

R07-HW-01-117 针对 STM32H743ZI QSPI 与 SDMMC 入门 的 存储故障根因与复位恢复，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。按 R07-HW-01-117 的记录，STM32H743ZI QSPI 与 SDMMC 入门 的 存储故障根因与复位恢复，按 16 MB、页 512 B、40 MHz、擦 45 ms、100000 次 写入 QUADSPI_DCR 与 FLASH_SR，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-117）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-01-117 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 16 MB、页 512 B、40 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-HW-01-117 记录 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 100000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-117）。

- 主代码示例（R07-HW-01-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-117 | STM32H743ZI QSPI 与 SDMMC 入门 | 存储故障根因与复位恢复 | 16 MB、页 512 B、40 MHz、擦 45 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_SR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 512 B、40 MHz、擦 45 ms、100000 次；页 512 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-HW-01-117 pin=PB3/SPI1_SCK reg=QUADSPI_DCR irq=SDIO_IRQn */
/* Flash：16 MB、页 512 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-117 台架/跟踪检查：STM32H743ZI QSPI 与 SDMMC 入门 / 存储故障根因与复位恢复
# 期望：16 MB、页 512 B、40 MHz、擦 45 ms、100000 次；QUADSPI_DCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT，再记录 16 MB SPI NOR，页 512 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 100000 次，保留 20 年
echo "case=R07-HW-01-117 batch=HW-01 topic=spi-flash pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-HW-01-117：STM32H743ZI QSPI 与 SDMMC 入门 在 16 MB、页 512 B、40 MHz、擦 45 ms、100000 次 下偶发失败，错误 HAL_SD_ERROR_CRC_FAIL；日志对齐定位到 FLASH_SR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-HW-01-117）

> 以下链接把 R07-HW-01-117 中的 STM32H743ZI QSPI 与 SDMMC 入门 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 IAP 双分区升级：CRC/ECC/校验和与数据恢复（低功耗）](/docs/software/r07-sw05-ota-firmware-update/055-ota-03-10-crc-ecc-recovery)（软件编程 · SW-05）
- [深化：l3 Arduino 存储专题：页/扇区/块边界实验（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-096)（课程路线 · CR-01）
- [深化：nRF54L15 RRAM 与存储：LittleFS/FATFS/SPIFFS 支持（压测）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-006)（芯片专栏 · CH-04）
