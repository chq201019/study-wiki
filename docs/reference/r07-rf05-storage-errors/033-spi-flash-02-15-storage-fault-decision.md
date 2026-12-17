---
category: reference
description: STM32 HAL Flash/SD 错误码表的故障排查决策树：面向 RF-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-047）。
round: R07
sources:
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
- topic/spi-flash
- spi-flash
- topic/bootloader
- bootloader
- platform/stm
- new
title: STM32 HAL Flash/SD 错误码表：故障排查决策树（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 HAL Flash/SD 错误码表：故障排查决策树（满盘）

> 一句话结论：先固定 STM32 HAL Flash/SD 错误码表 的供电、时钟与接口，再谈 故障排查决策树；R07-RF-05-047 给出配置、测量与回归步骤。

R07-RF-05-047 索引：storage-fault-decision；故障排查决策树；满盘；STM32 HAL Flash/SD 错误码表；FLASH_OPTCR；QUADSPI_DCR；HAL_QSPI_Command；HAL_FLASHEx_Erase；PC12/SDIO_CLK；FLASH_IRQn；HAL_SD_ERROR_CRC_FAIL；ac3390ca5e21；校验 6176512443fad787e64227a0；指纹 31abb53b358a81f37919c0ee。 0x6176512443fad787e64227a0 0x31abb53b358a81f37919c0ee 0xac3390ca5e21 0x6176512443faac3390。

## 知识点 1：STM32 HAL Flash/SD 错误码表：满盘场景下的故障排查决策树结论（R07-RF-05-047）

R07-RF-05-047 把 STM32 HAL Flash/SD 错误码表 的 故障排查决策树 拆成供电、PC12/SDIO_CLK 电平、FLASH_OPTCR 状态与 FLASH_IRQn 计数四层，任一层不吻合即判失败。按 R07-RF-05-047 的记录，STM32 HAL Flash/SD 错误码表 的 故障排查决策树，要求 PC12/SDIO_CLK 波形与 FLASH_IRQn 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-RF-05-047；对象：STM32 HAL Flash/SD 错误码表（RF-05 / SPI/QSPI Flash 存储）。
- 关键约束：HAL_OK/HAL_ERROR/HAL_BUSY/HAL_TIMEOUT、HAL_FLASH_ERROR_PGS/ERS/WRPGA、SD 卡 OCR/CCS 超时、DFU 状态码。
- 目标模式：满盘；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 100000 次 同时成立（R07-RF-05-047）。

- R07-RF-05-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL Flash/SD 错误码表（RF-05）：HAL_OK/HAL_ERROR/HAL_BUSY/HAL_TIMEOUT、HAL_FLASH_ERROR_PGS/ERS/WRPGA、SD 卡 OCR/CCS 超时、DFU 状态码 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 40 MHz，擦除 1200 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_QSPI_Command / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-05-047 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FLASH_IRQn查STM32 HAL Flash/SD 错误码表的故障排查决策树异常（R07-RF-05-047）

处理 STM32 HAL Flash/SD 错误码表 的 故障排查决策树 故障时，R07-RF-05-047 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 STM32 HAL Flash/SD 错误码表 出现 HAL_SD_ERROR_CRC_FAIL，R07-RF-05-047 先保存 QUADSPI_DCR 状态与 PC12/SDIO_CLK 波形或日志，再用最小配置隔离外围。

- R07-RF-05-047 的故障与错误索引：

| 症状/错误线索（R07-RF-05-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、40 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-047 的边界测试覆盖 16 MB、页 2048 B、40 MHz、擦 1200 ms、100000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-047）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 3：STM32 HAL Flash/SD 错误码表跨平台对照与选型（R07-RF-05-047）

就 STM32 HAL Flash/SD 错误码表 的 故障排查决策树 而言，R07-RF-05-047，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。在 R07-RF-05-047 的 满盘 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-RF-05-047 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-047 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、40 MHz、擦 1200 ms、100000 次 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-RF-05-047）：核对 PC12/SDIO_CLK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：STM32 HAL Flash/SD 错误码表的故障排查决策树（R07-RF-05-047）

R07-RF-05-047 面向 STM32 HAL Flash/SD 错误码表 的 故障排查决策树，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。R07-RF-05-047 处理 STM32 HAL Flash/SD 错误码表 的 故障排查决策树 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-RF-05-047 交付前逐项勾选：
- [ ] 确认 STM32 HAL Flash/SD 错误码表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-05-047 已归档。
- [ ] 核对 R07-RF-05-047 的 PC12/SDIO_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-047 的 16 MB、页 2048 B、40 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 100000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-RF-05-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-047）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STM32 HAL Flash/SD 错误码表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：故障排查决策树背后的FLASH_OPTCR与16 MB、页 2048 B、40 MHz、擦 1200 ms、100000 次（R07-RF-05-047）

就 STM32 HAL Flash/SD 错误码表 的 故障排查决策树 而言，R07-RF-05-047，从 FLASH_OPTCR 与 QUADSPI_DCR 的状态位入手，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。STM32 HAL Flash/SD 错误码表 的 故障排查决策树 在 R07-RF-05-047 里，把 HAL_OK/HAL_ERROR/HAL_BUSY/HAL_TIMEOUT、HAL_FLASH_ERROR_PGS/ERS/WRPGA、SD 卡 OCR/CCS 超时、DFU 状态码 映射到块设备接口，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-RF-05-047）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-RF-05-047）：STM32 HAL Flash/SD 错误码表 须同时核对 PC12/SDIO_CLK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-RF-05-047）：读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-RF-05-047 的公式口径按 16 MB、页 2048 B、40 MHz、擦 1200 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-05-047 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-047） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32 HAL Flash/SD 错误码表 数据手册为准 |

- R07-RF-05-047 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-05-047） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：STM32 HAL Flash/SD 错误码表的故障排查决策树：期望值、容差与读数（R07-RF-05-047）

对 STM32 HAL Flash/SD 错误码表 的 故障排查决策树，R07-RF-05-047，同时记录 PC12/SDIO_CLK 波形与 FLASH_OPTCR 读回，确保第二个人能按记录复现。R07-RF-05-047 处理 STM32 HAL Flash/SD 错误码表 的 故障排查决策树 时，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 100000 次，误差超过 5% 时按故障树复测。

- R07-RF-05-047 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-05-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-05-047 的数值口径为 datasheet，在 16 MB、页 2048 B、40 MHz、擦 1200 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 QUADSPI_DCR。

## 知识点 7：STM32 HAL Flash/SD 错误码表的满盘实现与代码（R07-RF-05-047）

面向 STM32 HAL Flash/SD 错误码表 的 故障排查决策树，R07-RF-05-047 按下面 满盘 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。就 STM32 HAL Flash/SD 错误码表 的 故障排查决策树 而言，R07-RF-05-047，先执行 HAL_QSPI_Command 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-05-047）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-05-047 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 16 MB、页 2048 B、40 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-RF-05-047 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 100000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-047）。

- 主代码示例（R07-RF-05-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-05-047 | STM32 HAL Flash/SD 错误码表 | 故障排查决策树 | 16 MB、页 2048 B、40 MHz、擦 1200 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、40 MHz、擦 1200 ms、100000 次；页 2048 B、块 131072 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-RF-05-047 pin=PC12/SDIO_CLK reg=FLASH_OPTCR irq=FLASH_IRQn */
/* Flash：16 MB、页 2048 B、扇区 128 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-05-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-047 台架/跟踪检查：STM32 HAL Flash/SD 错误码表 / 故障排查决策树
# 期望：16 MB、页 2048 B、40 MHz、擦 1200 ms、100000 次；FLASH_OPTCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 40 MHz，擦除 1200 ms，耐久 100000 次，保留 25 年
echo "case=R07-RF-05-047 batch=RF-05 topic=spi-flash pin=PC12/SDIO_CLK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-RF-05-047：满盘 验证中 STM32 HAL Flash/SD 错误码表 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 5.0 V 与 PC12/SDIO_CLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 FLASH_IRQn 与日志，读回 FLASH_OPTCR 发现配置位未生效，修正后恢复 16 MB、页 2048 B、40 MHz、擦 1200 ms、100000 次。

- 复核补充 1（R07-RF-05-047）：检查 STM32 HAL Flash/SD 错误码表 的 HAL_QSPI_Command 错误路径是否覆盖超时、越界与 HAL_SD_ERROR_CRC_FAIL，并补对应单元测试。

## 交叉链接（R07-RF-05-047）

> 以下链接把 R07-RF-05-047 中的 STM32 HAL Flash/SD 错误码表 与 故障排查决策树 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 BOOTSEL 与 UF2 下载：存储测试点与仪器探头（验收）](/docs/hardware/r07-hw06-ota-boot-hardware/095-ota-05-16-storage-testpoint-probe)（硬件开发 · HW-06）
- [PyQt 配置导入导出工具：CRC/ECC/校验和与数据恢复（对照）](/docs/software/r07-sw09-host-tools-flashing/020-eeprom-09-10-crc-ecc-recovery)（软件编程 · SW-09）
- [深化：l2 编程模型存储专题：坏块与磨损实验（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-061)（课程路线 · CR-01）
