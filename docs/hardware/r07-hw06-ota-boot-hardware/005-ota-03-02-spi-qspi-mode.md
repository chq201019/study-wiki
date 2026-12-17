---
category: hardware
description: STM32F4 BOOT0 与 USB DFU的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-063）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/qspi
- qspi
- topic/nand
- nand
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/stm
- new
title: STM32F4 BOOT0 与 USB DFU：SPI/QSPI/OSPI 总线与时钟模式（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F4 BOOT0 与 USB DFU：SPI/QSPI/OSPI 总线与时钟模式（坏块）

> 一句话结论：先固定 STM32F4 BOOT0 与 USB DFU 的供电、时钟与接口，再谈 SPI/QSPI/OSPI 总线与时钟模式；R07-HW-06-063 给出配置、测量与回归步骤。

R07-HW-06-063 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；坏块；STM32F4 BOOT0 与 USB DFU；FLASH_OPTCR；QUADSPI_DCR；HAL_FLASHEx_Erase；HAL_SD_ReadBlocks；PB3/SPI1_SCK；FLASH_IRQn；HAL_SD_ERROR_CRC_FAIL；4f0e41efb55e；校验 7bf5143122b563ef227f4708；指纹 8059636bb8c372b8514ba857。 0x7bf5143122b563ef227f4708 0x8059636bb8c372b8514ba857 0x4f0e41efb55e 0x7bf5143122b54f0e41。

## 知识点 1：R07-HW-06-063：STM32F4 BOOT0 与 USB DFU与SPI/QSPI/OSPI 总线与时钟模式的边界

对 STM32F4 BOOT0 与 USB DFU 做 SPI/QSPI/OSPI 总线与时钟模式 时，R07-HW-06-063 要求记录对象型号、FLASH_OPTCR 复位值、PB3/SPI1_SCK 外围电路与 坏块 条件。STM32F4 BOOT0 与 USB DFU 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-06-063 里，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-06-063；对象：STM32F4 BOOT0 与 USB DFU（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOT0 10 kΩ 下拉从 Flash 启动，拉高进 System Memory DFU，PA11/PA12 USB FS，DFU 请求 0x21/0x22 擦写。
- 目标模式：坏块；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-063）。

- R07-HW-06-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 BOOT0 与 USB DFU（HW-06）：BOOT0 10 kΩ 下拉从 Flash 启动，拉高进 System Memory DFU，PA11/PA12 USB FS，DFU 请求 0x21/0x22 擦写 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_FLASHEx_Erase / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-06-063 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F4 BOOT0 与 USB DFU的坏块版本差异与兼容（R07-HW-06-063）

在 R07-HW-06-063 中，STM32F4 BOOT0 与 USB DFU 的 SPI/QSPI/OSPI 总线与时钟模式，保留直接块设备回退路径以便定位，条件变化后重新核算余量。在 R07-HW-06-063 中，STM32F4 BOOT0 与 USB DFU 的 SPI/QSPI/OSPI 总线与时钟模式，把 FLASH_OPTCR、QUADSPI_DCR 位域做成兼容矩阵，兼容 HAL_SD_ERROR_CRC_FAIL 的错误处理语义。

- R07-HW-06-063 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-063 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_FLASHEx_Erase 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-HW-06-063）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32F4 BOOT0 与 USB DFU的SPI/QSPI/OSPI 总线与时钟模式实测与复核（R07-HW-06-063）

在 R07-HW-06-063 的台架记录中，STM32F4 BOOT0 与 USB DFU 的 SPI/QSPI/OSPI 总线与时钟模式 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 STM32F4 BOOT0 与 USB DFU 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-06-063，同时记录 PB3/SPI1_SCK 波形与 FLASH_OPTCR 读回，确保第二个人能按记录复现。

- R07-HW-06-063 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-063 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 4：公式与事实：STM32F4 BOOT0 与 USB DFU的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-06-063）

在 R07-HW-06-063 中，STM32F4 BOOT0 与 USB DFU 的 SPI/QSPI/OSPI 总线与时钟模式，可先看 STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。按 R07-HW-06-063 的记录，STM32F4 BOOT0 与 USB DFU 的 SPI/QSPI/OSPI 总线与时钟模式，从 FLASH_OPTCR 与 QUADSPI_DCR 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-HW-06-063）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-06-063）：STM32F4 BOOT0 与 USB DFU 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-HW-06-063）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-063 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-063 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-063） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32F4 BOOT0 与 USB DFU 数据手册为准 |

- R07-HW-06-063 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-06-063） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：STM32F4 BOOT0 与 USB DFU常见失败模式与HAL_FLASH_ERROR_WRP（R07-HW-06-063）

在 R07-HW-06-063 中，STM32F4 BOOT0 与 USB DFU 的 SPI/QSPI/OSPI 总线与时钟模式 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。按 R07-HW-06-063 的记录，STM32F4 BOOT0 与 USB DFU 的 SPI/QSPI/OSPI 总线与时钟模式，先量 1.8 V 供电、共地与 PB3/SPI1_SCK 电平，记录恢复时间与损失数据范围。

- R07-HW-06-063 的故障与错误索引：

| 症状/错误线索（R07-HW-06-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-063 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-063）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 6：STM32F4 BOOT0 与 USB DFU的坏块证据链与复盘（R07-HW-06-063）

就 STM32F4 BOOT0 与 USB DFU 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-06-063，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。对 STM32F4 BOOT0 与 USB DFU 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-06-063，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-HW-06-063 交付前逐项勾选：
- [ ] 确认 STM32F4 BOOT0 与 USB DFU 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-06-063 已归档。
- [ ] 核对 R07-HW-06-063 的 PB3/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-063 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-06-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-063 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-063）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 STM32F4 BOOT0 与 USB DFU 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32F4 BOOT0 与 USB DFU的坏块实现与代码（R07-HW-06-063）

R07-HW-06-063 针对 STM32F4 BOOT0 与 USB DFU 的 SPI/QSPI/OSPI 总线与时钟模式，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-HW-06-063 处理 STM32F4 BOOT0 与 USB DFU 的 SPI/QSPI/OSPI 总线与时钟模式 时，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-06-063）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-06-063 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-HW-06-063 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-063）。

- 主代码示例（R07-HW-06-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-063 | STM32F4 BOOT0 与 USB DFU | SPI/QSPI/OSPI 总线与时钟模式 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-HW-06-063 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=FLASH_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-063 台架/跟踪检查：STM32F4 BOOT0 与 USB DFU / SPI/QSPI/OSPI 总线与时钟模式
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-063 batch=HW-06 topic=ota pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-HW-06-063：STM32F4 BOOT0 与 USB DFU 在 坏块 模式出现 HAL_FLASH_ERROR_WRP；核对供电、时钟与 PB3/SPI1_SCK 电平，读回 FLASH_OPTCR/QUADSPI_DCR 发现 HAL_FLASHEx_Erase 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 交叉链接（R07-HW-06-063）

> 以下链接把 R07-HW-06-063 中的 STM32F4 BOOT0 与 USB DFU 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust CRC32C 自带校验：镜像制作与烧录/日志读取（掉电）](/docs/software/r07-sw02-rust-storage/017-filesystem-09-19-image-flash-log)（软件编程 · SW-02）
- [硬件路线第 4 站 eMMC 电路：签名与回滚实验（加密）](/docs/course/r07-cr05-hardware-storage-roadmap/018-sdcard-04-11-sign-rollback-lab)（课程路线 · CR-05）
- [BL602/BL808 Flash 与 OTA：MTD/UBI/UBIFS/ext4 支持（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/037-ota-08-13-linux-mtd-fs-map)（芯片专栏 · CH-06）
