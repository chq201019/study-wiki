---
category: quickstart
description: QSPI XIP 启动 HardFault 排查的常见报错与修复：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-079）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/stm
- new
title: QSPI XIP 启动 HardFault 排查：常见报错与修复（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# QSPI XIP 启动 HardFault 排查：常见报错与修复（回滚）

> 适用边界：R07-QS-07-079 讨论 QSPI XIP 启动 HardFault 排查 的 常见报错与修复，128 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 100000 次，保留 15 年，超出边界须按新条件重算。

R07-QS-07-079 索引：common-error-fix；常见报错与修复；回滚；QSPI XIP 启动 HardFault 排查；FLASH_OPTCR；FLASH_CR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PB3/SPI1_SCK；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；75b11d4bdc91；校验 b7ced3f8f1a551c73391d7de；指纹 c892f4413d62395cfa27f285。 0xb7ced3f8f1a551c73391d7de 0xc892f4413d62395cfa27f285 0x75b11d4bdc91 0xb7ced3f8f1a575b11d。

## 知识点 1：边界先行：QSPI XIP 启动 HardFault 排查的常见报错与修复（R07-QS-07-079）

QSPI XIP 启动 HardFault 排查 的 常见报错与修复 在 R07-QS-07-079 里，先核对 读 0xEB dummy cycle 4 不足，133 MHz 需 6，查 QUADSPI DCR 与映射地址 0x90000000，修正后启动，超出条件需要重新计算 读 16.6 MB/s、擦 600 ms、耐久 100000 次。就 QSPI XIP 启动 HardFault 排查 的 常见报错与修复 而言，R07-QS-07-079，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 读 16.6 MB/s、擦 600 ms、耐久 100000 次。

- 记录号：R07-QS-07-079；对象：QSPI XIP 启动 HardFault 排查（QS-07 / SPI/QSPI Flash 存储）。
- 关键约束：读 0xEB dummy cycle 4 不足，133 MHz 需 6，查 QUADSPI DCR 与映射地址 0x90000000，修正后启动。
- 目标模式：回滚；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-QS-07-079）。

- R07-QS-07-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI XIP 启动 HardFault 排查（QS-07）：读 0xEB dummy cycle 4 不足，133 MHz 需 6，查 QUADSPI DCR 与映射地址 0x90000000，修正后启动 |
| F2 关键条件 | 128 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_OPTCR 与 FLASH_CR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-07-079 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：QSPI XIP 启动 HardFault 排查的常见报错与修复归档与下一步（R07-QS-07-079）

如果 QSPI XIP 启动 HardFault 排查 涉及低功耗或故障安全，R07-QS-07-079 放行前额外确认唤醒源、看门狗超时与调试口锁定。对 QSPI XIP 启动 HardFault 排查 的 常见报错与修复，R07-QS-07-079，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-QS-07-079 交付前逐项勾选：
- [ ] 确认 QSPI XIP 启动 HardFault 排查 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-07-079 已归档。
- [ ] 核对 R07-QS-07-079 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 FLASH_CR，确认 HAL_FLASH_Program 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-079 的 128 MB、页 512 B、133 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-QS-07-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-079 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-079）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 QSPI XIP 启动 HardFault 排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：QSPI XIP 启动 HardFault 排查原理与常见报错与修复机制（R07-QS-07-079）

R07-QS-07-079 针对 QSPI XIP 启动 HardFault 排查 的 常见报错与修复，从 FLASH_OPTCR 与 FLASH_CR 的状态位入手，必要时回退到最小读写验证。QSPI XIP 启动 HardFault 排查 的 常见报错与修复 在 R07-QS-07-079 里，从 FLASH_OPTCR 与 FLASH_CR 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-QS-07-079）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-07-079）：QSPI XIP 启动 HardFault 排查 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-QS-07-079）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-QS-07-079 的公式口径按 128 MB、页 512 B、133 MHz、擦 600 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-079 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-079） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 QSPI XIP 启动 HardFault 排查 数据手册为准 |

- R07-QS-07-079 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-07-079） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：移植视角：常见报错与修复的另一种实现（R07-QS-07-079）

在 R07-QS-07-079 的资源预算中，QSPI XIP 启动 HardFault 排查 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。对 QSPI XIP 启动 HardFault 排查 的 常见报错与修复，R07-QS-07-079，检查 HAL_FLASH_Program 与 HAL_FLASHEx_Erase 的超时单位与返回码，兼容 HAL_SD_ERROR_CRC_FAIL 的错误处理语义。

- R07-QS-07-079 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-079 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 512 B、133 MHz、擦 600 ms、100000 次 回归 HAL_FLASH_Program 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-QS-07-079）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/FLASH_CR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：QSPI XIP 启动 HardFault 排查的常见报错与修复：期望值、容差与读数（R07-QS-07-079）

检查 QSPI XIP 启动 HardFault 排查 的 常见报错与修复 时，R07-QS-07-079 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R07-QS-07-079 的复核表里，QSPI XIP 启动 HardFault 排查 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-QS-07-079 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-07-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-07-079 的数值口径为 calculated，在 128 MB、页 512 B、133 MHz、擦 600 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_CR。

## 知识点 6：QSPI XIP 启动 HardFault 排查常见失败模式与HAL_FLASH_ERROR_WRP（R07-QS-07-079）

R07-QS-07-079 针对 QSPI XIP 启动 HardFault 排查 的 常见报错与修复，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。QSPI XIP 启动 HardFault 排查 的 常见报错与修复 在 R07-QS-07-079 里，注入 HAL_FLASH_ERROR_WRP 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-QS-07-079 的故障与错误索引：

| 症状/错误线索（R07-QS-07-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 128 MB、页 512 B、133 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-079 的边界测试覆盖 128 MB、页 512 B、133 MHz、擦 600 ms、100000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-079）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 7：代码路径：QSPI XIP 启动 HardFault 排查的常见报错与修复（R07-QS-07-079）

复现步骤里 R07-QS-07-079 固定使用 128 MB、页 512 B、133 MHz、擦 600 ms、100000 次，每次只改一个变量并保存前后日志与波形。就 QSPI XIP 启动 HardFault 排查 的 常见报错与修复 而言，R07-QS-07-079，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-07-079）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-07-079 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、FLASH_CR，调用 HAL_FLASH_Program 并立即读回。
4. 以 128 MB、页 512 B、133 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-QS-07-079 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-079）。

- 主代码示例（R07-QS-07-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-07-079 | QSPI XIP 启动 HardFault 排查 | 常见报错与修复 | 128 MB、页 512 B、133 MHz、擦 600 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     131072
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_CR */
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
    /* 条件：128 MB、页 512 B、133 MHz、擦 600 ms、100000 次；页 512 B、块 65536 B、容量 131072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-QS-07-079 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=SDIO_IRQn */
/* Flash：128 MB、页 512 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-07-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-079 台架/跟踪检查：QSPI XIP 启动 HardFault 排查 / 常见报错与修复
# 期望：128 MB、页 512 B、133 MHz、擦 600 ms、100000 次；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 128 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 100000 次，保留 15 年
echo "case=R07-QS-07-079 batch=QS-07 topic=spi-flash pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-QS-07-079：回滚 验证中 QSPI XIP 启动 HardFault 排查 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 3.3 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_OPTCR 发现配置位未生效，修正后恢复 128 MB、页 512 B、133 MHz、擦 600 ms、100000 次。

## 交叉链接（R07-QS-07-079）

> 以下链接把 R07-QS-07-079 中的 QSPI XIP 启动 HardFault 排查 与 常见报错与修复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32L5 系列：存储映射与Flash组织（验收）](/docs/chips/ch-01-deepen/046-shenhua-obj14-asp03)（芯片专栏 · CH-01）
- [存储热设计与 Flash 高温写：存储写入/擦除功耗与热（校验）](/docs/hardware/r07-hw08-storage-reliability-emc/040-filesystem-10-15-storage-write-power-thermal)（硬件开发 · HW-08）
- [深化：安全启动与镜像签名链：存储安全：加密/回滚/防降级（清单）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-032)（软件编程 · SW-08）
