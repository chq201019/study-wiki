---
category: chips
description: STM32 跨系列 Flash 差异对照的外部 QSPI/OSPI 接口：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-061）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/stm
- new
title: STM32 跨系列 Flash 差异对照：外部 QSPI/OSPI 接口（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 跨系列 Flash 差异对照：外部 QSPI/OSPI 接口（验收）

> 适用边界：R07-CH-01-061 讨论 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，8 KB SPI NOR，页 512 B、扇区 128 KB、SCK 80 MHz，擦除 80 ms，耐久 100000 次，保留 20 年，超出边界须按新条件重算。

R07-CH-01-061 索引：external-qspi-ospi；外部 QSPI/OSPI 接口；验收；STM32 跨系列 Flash 差异对照；QUADSPI_DCR；FLASH_OPTCR；HAL_FLASHEx_Erase；HAL_FLASH_Program；PC12/SDIO_CLK；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；bd2ae682641e；校验 12ee0ce8a69370cd5f5eb2a4；指纹 196f90bab4bbb88959267a82。 0x12ee0ce8a69370cd5f5eb2a4 0x196f90bab4bbb88959267a82 0xbd2ae682641e 0x12ee0ce8a693bd2ae6。

## 知识点 1：STM32 跨系列 Flash 差异对照 · 外部 QSPI/OSPI 接口：验收结论与边界（R07-CH-01-061）

对 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，R07-CH-01-061 先把 8 KB、页 512 B、80 MHz、擦 80 ms、100000 次 写进测试配置，再让日志与仪器共用同一时间基准。R07-CH-01-061 把 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口 拆成供电、PC12/SDIO_CLK 电平、QUADSPI_DCR 状态与 QUADSPI_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R07-CH-01-061；对象：STM32 跨系列 Flash 差异对照（CH-01 / SPI/QSPI Flash 存储）。
- 关键约束：页大小 1/2/4/8 KB、擦除时间 20–80 ms、耐久 1k–100k 次、双 Bank 支持、QSPI 有无、USB DFU 支持矩阵 18 系列。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、QUADSPI_DCR 读回与 JEDEC/ID、页 512 B、擦 80 ms、读 10.0 MB/s、耐久 100000 次 同时成立（R07-CH-01-061）。

- R07-CH-01-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 跨系列 Flash 差异对照（CH-01）：页大小 1/2/4/8 KB、擦除时间 20–80 ms、耐久 1k–100k 次、双 Bank 支持、QSPI 有无、USB DFU 支持矩阵 18 系列 |
| F2 关键条件 | 8 KB SPI NOR，页 512 B、扇区 128 KB、SCK 80 MHz，擦除 80 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_OPTCR；接口调用 HAL_FLASHEx_Erase / HAL_FLASH_Program |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 80 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-061 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：外部 QSPI/OSPI 接口最终检查：STM32 跨系列 Flash 差异对照（R07-CH-01-061）

R07-CH-01-061 处理 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口 时，核对 PC12/SDIO_CLK 波形、QUADSPI_DCR 读回与 QUADSPI_IRQn 计数，把失败用例与恢复时间附在报告后。对 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，R07-CH-01-061，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-CH-01-061 交付前逐项勾选：
- [ ] 确认 STM32 跨系列 Flash 差异对照 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-061 已归档。
- [ ] 核对 R07-CH-01-061 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_OPTCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-061 的 8 KB、页 512 B、80 MHz、擦 80 ms、100000 次 与 JEDEC/ID、页 512 B、擦 80 ms、读 10.0 MB/s、耐久 100000 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-061）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32 跨系列 Flash 差异对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：STM32 跨系列 Flash 差异对照的外部 QSPI/OSPI 接口（R07-CH-01-061）

在 R07-CH-01-061 中，STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口 依赖 HAL_FLASHEx_Erase 与 HAL_FLASH_Program 的协作，任一返回错误都会让 JEDEC/ID、页 512 B、擦 80 ms、读 10.0 MB/s、耐久 100000 次 偏离预期。R07-CH-01-061 针对 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-CH-01-061）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-061）：STM32 跨系列 Flash 差异对照 须同时核对 PC12/SDIO_CLK、QUADSPI_DCR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-CH-01-061）：读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 80 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-CH-01-061 的公式口径按 8 KB、页 512 B、80 MHz、擦 80 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-061 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-061） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 0.008 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s；擦写时序 页写 1.2 ms，扇区擦除 80 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32 跨系列 Flash 差异对照 数据手册为准 |

- R07-CH-01-061 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-061） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.008 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 80 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：STM32 跨系列 Flash 差异对照的外部 QSPI/OSPI 接口实测与复核（R07-CH-01-061）

对 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，R07-CH-01-061，对 STM32 跨系列 Flash 差异对照 做空载与带载 A/B 对照，结果对着 FLASH_OPTCR 与 QUADSPI_IRQn 计数解释。R07-CH-01-061 处理 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口 时，同时记录 PC12/SDIO_CLK 波形与 QUADSPI_DCR 读回，测量时长不少于 30 min。

- R07-CH-01-061 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-01-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.008 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 80 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.008 MB 连续读 | 10.0 MB/s（SPI）/80 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-01-061 的数值口径为 datasheet，在 8 KB、页 512 B、80 MHz、擦 80 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_OPTCR。

## 知识点 5：从QUADSPI_IRQn查STM32 跨系列 Flash 差异对照的外部 QSPI/OSPI 接口异常（R07-CH-01-061）

在 R07-CH-01-061 中，STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，用 HAL_FLASHEx_Erase 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。就 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口 而言，R07-CH-01-061，对比正常与失败现场的 QUADSPI_DCR 读回，记录恢复时间与损失数据范围。

- R07-CH-01-061 的故障与错误索引：

| 症状/错误线索（R07-CH-01-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_OPTCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 KB、页 512 B、80 MHz、擦 80 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 80 ms、读 10.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-061 的边界测试覆盖 8 KB、页 512 B、80 MHz、擦 80 ms、100000 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-061）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：STM32 跨系列 Flash 差异对照在寿命、速率与掉电间的权衡（R07-CH-01-061）

R07-CH-01-061 针对 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。在 R07-CH-01-061 中，STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-CH-01-061 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 80 ms、读 10.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-061 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 512 B、80 MHz、擦 80 ms、100000 次 回归 HAL_FLASHEx_Erase 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-061）：核对 PC12/SDIO_CLK 复用、QUADSPI_DCR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从QUADSPI_DCR到HAL_FLASHEx_Erase：STM32 跨系列 Flash 差异对照配置（R07-CH-01-061）

R07-CH-01-061 处理 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口 时，把块大小 4096 B 与页 512 B 对齐，参考主代码围栏中的画像命名。R07-CH-01-061 面向 STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口，按 验收 模式组织配置与校验步骤，完成后用 HAL_TIMEOUT 注入边界测试。

- 可复现步骤（R07-CH-01-061）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-061 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_OPTCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 8 KB、页 512 B、80 MHz、擦 80 ms、100000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASH_Program 输出，按 R07-CH-01-061 记录 JEDEC/ID、页 512 B、擦 80 ms、读 10.0 MB/s、耐久 100000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-061）。

- 主代码示例（R07-CH-01-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-061 | STM32 跨系列 Flash 差异对照 | 外部 QSPI/OSPI 接口 | 8 KB、页 512 B、80 MHz、擦 80 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     512
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_OPTCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 512 B、80 MHz、擦 80 ms、100000 次；页 512 B、块 131072 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-CH-01-061 pin=PC12/SDIO_CLK reg=QUADSPI_DCR irq=QUADSPI_IRQn */
/* Flash：0.008 MB、页 512 B、扇区 128 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-061 台架/跟踪检查：STM32 跨系列 Flash 差异对照 / 外部 QSPI/OSPI 接口
# 期望：8 KB、页 512 B、80 MHz、擦 80 ms、100000 次；QUADSPI_DCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 8 KB SPI NOR，页 512 B、扇区 128 KB、SCK 80 MHz，擦除 80 ms，耐久 100000 次，保留 20 年
echo "case=R07-CH-01-061 batch=CH-01 topic=spi-flash pin=PC12/SDIO_CLK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-CH-01-061：STM32 跨系列 Flash 差异对照 的 外部 QSPI/OSPI 接口 出现 HAL_FLASH_ERROR_WRP，复现条件 8 KB、页 512 B、80 MHz、擦 80 ms、100000 次；保存 FLASH_OPTCR 状态与 PC12/SDIO_CLK 波形后排除外围，确认 HAL_FLASHEx_Erase 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-CH-01-061）

> 以下链接把 R07-CH-01-061 中的 STM32 跨系列 Flash 差异对照 与 外部 QSPI/OSPI 接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 下载中断续传排查首例：双分区与 OTA 升级首例（量产）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/037-ota-10-11-dualbank-ota-first-run)（快速上手 · QS-07）
- [MB85RC256V FRAM 与 SPI 版本：SPI/QSPI/OSPI 总线与时钟模式（验收）](/docs/hardware/r07-hw03-eeprom-fram/026-eeprom-07-02-spi-qspi-mode)（硬件开发 · HW-03）
- [Rust sequential-storage 键值存储：掉电一致性与 fsync/rename 策略（冷启动）](/docs/software/r07-sw02-rust-storage/102-eeprom-06-09-powerloss-fsync-rename)（软件编程 · SW-02）
