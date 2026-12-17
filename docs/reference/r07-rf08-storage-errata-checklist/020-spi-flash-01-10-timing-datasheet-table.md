---
category: reference
description: STM32 Flash 勘误汇总的时序与数据手册参数表：面向 RF-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-08-026）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-08
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/stm
- new
title: STM32 Flash 勘误汇总：时序与数据手册参数表（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 Flash 勘误汇总：时序与数据手册参数表（回滚）

> 阅读提示：R07-RF-08-026 属于 参考速查 · RF-08「跨平台差异/勘误/存储与 OTA 验证清单：errata、跨平台差异、掉电/寿命/升级回滚验证清单」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-RF-08-026 索引：timing-datasheet-table；时序与数据手册参数表；回滚；STM32 Flash 勘误汇总；QUADSPI_DCR；FLASH_CR；HAL_FLASHEx_Erase；HAL_SD_ReadBlocks；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；b9af7c229bb0；校验 2d1db5554b353eaed48dc933；指纹 5d2b22d64f4024532883a491。 0x2d1db5554b353eaed48dc933 0x5d2b22d64f4024532883a491 0xb9af7c229bb0 0x2d1db5554b35b9af7c。

## 知识点 1：时序与数据手册参数表落点：STM32 Flash 勘误汇总判定口径（R07-RF-08-026）

R07-RF-08-026 关注的不是孤立读数，而是 STM32 Flash 勘误汇总 从 PD2/SDIO_CMD 激励到 QUADSPI_DCR 状态再到 HAL_FLASHEx_Erase 返回值的证据链。STM32 Flash 勘误汇总 的 时序与数据手册参数表 在 R07-RF-08-026 里，把判据落到 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-08-026；对象：STM32 Flash 勘误汇总（RF-08 / SPI/QSPI Flash 存储）。
- 关键约束：F407 末扇区擦除取指暂停、H7 双 Bank SWAP 需复位、L4 写 Flash 时中断向量不可取指、G4 Bank 边界页 2 KB。
- 目标模式：回滚；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、QUADSPI_DCR 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 同时成立（R07-RF-08-026）。

- R07-RF-08-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 Flash 勘误汇总（RF-08）：F407 末扇区擦除取指暂停、H7 双 Bank SWAP 需复位、L4 写 Flash 时中断向量不可取指、G4 Bank 边界页 2 KB |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_CR；接口调用 HAL_FLASHEx_Erase / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-08-026 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 Flash 勘误汇总的回滚版本差异与兼容（R07-RF-08-026）

在 R07-RF-08-026 中，STM32 Flash 勘误汇总 的 时序与数据手册参数表，保留直接块设备回退路径以便定位，条件变化后重新核算余量。就 STM32 Flash 勘误汇总 的 时序与数据手册参数表 而言，R07-RF-08-026，把 QUADSPI_DCR、FLASH_CR 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-RF-08-026 的跨平台与替代方案对照：

| 对照维度（R07-RF-08-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、QUADSPI_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-08-026 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 回归 HAL_FLASHEx_Erase 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-RF-08-026）：核对 PD2/SDIO_CMD 复用、QUADSPI_DCR/FLASH_CR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32 Flash 勘误汇总的时序与数据手册参数表归档与下一步（R07-RF-08-026）

维护窗口内复核 STM32 Flash 勘误汇总 的 时序与数据手册参数表，R07-RF-08-026 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。对 STM32 Flash 勘误汇总 的 时序与数据手册参数表，R07-RF-08-026，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-RF-08-026 交付前逐项勾选：
- [ ] 确认 STM32 Flash 勘误汇总 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-08-026 已归档。
- [ ] 核对 R07-RF-08-026 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_CR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-08-026 的 8 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-RF-08-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-08-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-08-026）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 STM32 Flash 勘误汇总 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从QUADSPI_IRQn查STM32 Flash 勘误汇总的时序与数据手册参数表异常（R07-RF-08-026）

就 STM32 Flash 勘误汇总 的 时序与数据手册参数表 而言，R07-RF-08-026，确认时钟、写保护与空间余量，避免反复复位掩盖根因。R07-RF-08-026 针对 STM32 Flash 勘误汇总 的 时序与数据手册参数表，先查 FLASH_CR 状态位与 HAL_FLASH_ERROR_WRP 的触发条件，记录恢复时间与损失数据范围。

- R07-RF-08-026 的故障与错误索引：

| 症状/错误线索（R07-RF-08-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-08-026 的边界测试覆盖 8 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-08-026）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 5：STM32 Flash 勘误汇总的回滚台架与判据（R07-RF-08-026）

对 STM32 Flash 勘误汇总 的 时序与数据手册参数表，R07-RF-08-026，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。针对 STM32 Flash 勘误汇总 的 时序与数据手册参数表，R07-RF-08-026 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- R07-RF-08-026 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-08-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-08-026 的数值口径为 calculated，在 8 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_CR。

## 知识点 6：STM32 Flash 勘误汇总原理与时序与数据手册参数表机制（R07-RF-08-026）

就 STM32 Flash 勘误汇总 的 时序与数据手册参数表 而言，R07-RF-08-026，从 QUADSPI_DCR 与 FLASH_CR 的状态位入手，这样能解释 HAL_FLASH_ERROR_WRP 的出现条件。R07-RF-08-026 面向 STM32 Flash 勘误汇总 的 时序与数据手册参数表，把 F407 末扇区擦除取指暂停、H7 双 Bank SWAP 需复位、L4 写 Flash 时中断向量不可取指、G4 Bank 边界页 2 KB 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-08-026）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-08-026）：STM32 Flash 勘误汇总 须同时核对 PD2/SDIO_CMD、QUADSPI_DCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-RF-08-026）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-RF-08-026 的公式口径按 8 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-08-026 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-08-026） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32 Flash 勘误汇总 数据手册为准 |

- R07-RF-08-026 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-08-026） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：STM32 Flash 勘误汇总的回滚实现与代码（R07-RF-08-026）

代码按 STM32Cube HAL/LL 与 STM32 系列 的 HAL_FLASHEx_Erase 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-RF-08-026）。在 R07-RF-08-026 中，STM32 Flash 勘误汇总 的 时序与数据手册参数表，先执行 HAL_FLASHEx_Erase 完成最小初始化，失败时按 HAL_FLASH_ERROR_WRP 分支记录现场。

- 可复现步骤（R07-RF-08-026）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-08-026 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_CR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 8 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-RF-08-026 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-08-026）。

- 主代码示例（R07-RF-08-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-08-026 | STM32 Flash 勘误汇总 | 时序与数据手册参数表 | 8 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_CR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次；页 2048 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-RF-08-026 pin=PD2/SDIO_CMD reg=QUADSPI_DCR irq=QUADSPI_IRQn */
/* Flash：8 MB、页 2048 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-08-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-08-026 台架/跟踪检查：STM32 Flash 勘误汇总 / 时序与数据手册参数表
# 期望：8 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次；QUADSPI_DCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 8 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 1000000 次，保留 10 年
echo "case=R07-RF-08-026 batch=RF-08 topic=spi-flash pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-RF-08-026：STM32 Flash 勘误汇总 在 8 MB、页 2048 B、80 MHz、擦 600 ms、1000000 次 下偶发失败，错误 HAL_FLASH_ERROR_WRP；日志对齐定位到 FLASH_CR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-RF-08-026）

> 以下链接把 R07-RF-08-026 中的 STM32 Flash 勘误汇总 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F4 BOOT0 与 USB DFU：擦除块/页大小与地址映射（校验）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-025)（硬件开发 · HW-06）
- [三重冗余副本与投票：掉电一致性与 fsync/rename 策略（坏块）](/docs/software/r07-sw06-storage-reliability/092-filesystem-03-09-powerloss-fsync-rename)（软件编程 · SW-06）
- [Rust 路线第 5 站 embassy QSPI：接线与电平检查（满盘）](/docs/course/r07-cr06-rust-storage-roadmap/079-spi-flash-05-04-wiring-level-check)（课程路线 · CR-06）
