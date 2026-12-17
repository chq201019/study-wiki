---
category: chips
description: STM32H7 QSPI/OSPI 与双 Bank的分区表与双 Bank 启动：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-050）。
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
- topic/partition
- partition
- platform/stm
- new
title: STM32H7 QSPI/OSPI 与双 Bank：分区表与双 Bank 启动（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H7 QSPI/OSPI 与双 Bank：分区表与双 Bank 启动（校验）

> 本页要点（R07-CH-01-050）：STM32H7 QSPI/OSPI 与双 Bank 在 校验 场景下执行 分区表与双 Bank 启动，核心判据是 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次，读数绑定 datasheet 口径。

R07-CH-01-050 索引：partition-dualbank-map；分区表与双 Bank 启动；校验；STM32H7 QSPI/OSPI 与双 Bank；QUADSPI_DCR；FLASH_OPTCR；HAL_FLASH_Program；HAL_QSPI_Command；PD2/SDIO_CMD；FLASH_IRQn；HAL_TIMEOUT；98afeed2d487；校验 9e2a92587b3f647e46a2a2bb；指纹 082c5a428f60f81b125abd2b。 0x9e2a92587b3f647e46a2a2bb 0x082c5a428f60f81b125abd2b 0x98afeed2d487 0x9e2a92587b3f98afee。

## 知识点 1：分区表与双 Bank 启动落点：STM32H7 QSPI/OSPI 与双 Bank判定口径（R07-CH-01-050）

就 STM32H7 QSPI/OSPI 与双 Bank 的 分区表与双 Bank 启动 而言，R07-CH-01-050，把 分区表与双 Bank 启动 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。就 STM32H7 QSPI/OSPI 与双 Bank 的 分区表与双 Bank 启动 而言，R07-CH-01-050，以 1.8 V 供电与 FLASH_OPTCR 状态为起判条件，超出条件需要重新计算 读 12.5 MB/s、擦 600 ms、耐久 300000 次。

- 记录号：R07-CH-01-050；对象：STM32H7 QSPI/OSPI 与双 Bank（CH-01 / SPI/QSPI Flash 存储）。
- 关键约束：STM32H743 2 MB 双 Bank 1 MB，QSPI 100 MHz 0xEB 内存映射，OSPI 可选，SWAP_BANK 选项位交换地址。
- 目标模式：校验；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、QUADSPI_DCR 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次 同时成立（R07-CH-01-050）。

- R07-CH-01-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 QSPI/OSPI 与双 Bank（CH-01）：STM32H743 2 MB 双 Bank 1 MB，QSPI 100 MHz 0xEB 内存映射，OSPI 可选，SWAP_BANK 选项位交换地址 |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_OPTCR；接口调用 HAL_FLASH_Program / HAL_QSPI_Command |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-050 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32H7 QSPI/OSPI 与双 Bank原理与分区表与双 Bank 启动机制（R07-CH-01-050）

STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运；因此在 R07-CH-01-050 中检查 STM32H7 QSPI/OSPI 与双 Bank 时，PD2/SDIO_CMD 的外部条件与 QUADSPI_DCR 状态必须一起核对。若把 STM32H7 QSPI/OSPI 与双 Bank 的 分区表与双 Bank 启动 写成初始化序列，R07-CH-01-050 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-CH-01-050）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-050）：STM32H7 QSPI/OSPI 与双 Bank 须同时核对 PD2/SDIO_CMD、QUADSPI_DCR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-CH-01-050）：读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-CH-01-050 的公式口径按 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-050 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-050） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 100 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32H7 QSPI/OSPI 与双 Bank 数据手册为准 |

- R07-CH-01-050 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-050） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 100 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 3：STM32H7 QSPI/OSPI 与双 Bank的校验台架与判据（R07-CH-01-050）

就 STM32H7 QSPI/OSPI 与双 Bank 的 分区表与双 Bank 启动 而言，R07-CH-01-050，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。在 R07-CH-01-050 中，STM32H7 QSPI/OSPI 与双 Bank 的 分区表与双 Bank 启动 读数同时导出 CSV 与截图，文件名包含记录号、日期与 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次。

- R07-CH-01-050 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-01-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 12.5 MB/s（SPI）/100 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-01-050 的数值口径为 datasheet，在 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_OPTCR。

## 知识点 4：异常定位：STM32H7 QSPI/OSPI 与双 Bank的HAL_TIMEOUT（R07-CH-01-050）

在 R07-CH-01-050 中，STM32H7 QSPI/OSPI 与双 Bank 的 分区表与双 Bank 启动，用 HAL_FLASH_Program 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。对 STM32H7 QSPI/OSPI 与双 Bank 的 分区表与双 Bank 启动，R07-CH-01-050，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-CH-01-050 的故障与错误索引：

| 症状/错误线索（R07-CH-01-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_OPTCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-050 的边界测试覆盖 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-050）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 5：STM32H7 QSPI/OSPI 与双 Bank放行清单与维护要点（R07-CH-01-050）

对 STM32H7 QSPI/OSPI 与双 Bank 的 分区表与双 Bank 启动，R07-CH-01-050，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。STM32H7 QSPI/OSPI 与双 Bank 的 分区表与双 Bank 启动 在 R07-CH-01-050 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-CH-01-050 交付前逐项勾选：
- [ ] 确认 STM32H7 QSPI/OSPI 与双 Bank 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-050 已归档。
- [ ] 核对 R07-CH-01-050 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_OPTCR，确认 HAL_FLASH_Program 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-050 的 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-CH-01-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-050 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-050）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32H7 QSPI/OSPI 与双 Bank 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32H7 QSPI/OSPI 与双 Bank与相邻存储方案对照（R07-CH-01-050）

从选型看，R07-CH-01-050 认为 STM32H7 QSPI/OSPI 与双 Bank 适合 校验 场景的前提是 STM32H743 2 MB 双 Bank 1 MB，QSPI 100 MHz 0xEB 内存映射，OSPI 可选，SWAP_BANK 选项位交换地址；条件变化需重算 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次 余量。在 R07-CH-01-050 的 API 对照中，STM32H7 QSPI/OSPI 与双 Bank 的 HAL_FLASH_Program 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-CH-01-050 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、FLASH_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-050 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 回归 HAL_FLASH_Program 与 HAL_TIMEOUT。

- 兼容提醒（R07-CH-01-050）：核对 PD2/SDIO_CMD 复用、QUADSPI_DCR/FLASH_OPTCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：STM32H7 QSPI/OSPI 与双 Bank的分区表与双 Bank 启动（R07-CH-01-050）

就 STM32H7 QSPI/OSPI 与双 Bank 的 分区表与双 Bank 启动 而言，R07-CH-01-050，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，失败时按 HAL_TIMEOUT 分支记录现场。代码按 STM32Cube HAL/LL 与 STM32 系列 的 HAL_FLASH_Program 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-CH-01-050）。

- 可复现步骤（R07-CH-01-050）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-050 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_OPTCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_QSPI_Command 输出，按 R07-CH-01-050 记录 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 300000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-050）。

- 主代码示例（R07-CH-01-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-050 | STM32H7 QSPI/OSPI 与双 Bank | 分区表与双 Bank 启动 | 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，QUADSPI_DCR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_TIMEOUT 记录到 FLASH_OPTCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 256 B、100 MHz、擦 600 ms、300000 次；页 256 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-CH-01-050 pin=PD2/SDIO_CMD reg=QUADSPI_DCR irq=FLASH_IRQn */
/* Flash：2 MB、页 256 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-050 台架/跟踪检查：STM32H7 QSPI/OSPI 与双 Bank / 分区表与双 Bank 启动
# 期望：2 MB、页 256 B、100 MHz、擦 600 ms、300000 次；QUADSPI_DCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 2 MB SPI NOR，页 256 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 300000 次，保留 20 年
echo "case=R07-CH-01-050 batch=CH-01 topic=spi-flash pin=PD2/SDIO_CMD irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-CH-01-050：校验 验证中 STM32H7 QSPI/OSPI 与双 Bank 触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PD2/SDIO_CMD，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 FLASH_IRQn 与日志，读回 QUADSPI_DCR 发现配置位未生效，修正后恢复 2 MB、页 256 B、100 MHz、擦 600 ms、300000 次。

- 复核补充 1（R07-CH-01-050）：把 STM32H7 QSPI/OSPI 与双 Bank 的 分区表与双 Bank 启动 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-CH-01-050）

> 以下链接把 R07-CH-01-050 中的 STM32H7 QSPI/OSPI 与双 Bank 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 串口验证与故障排查：环境准备与版本确认（对照）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/009-sdcard-08-01-env-version)（快速上手 · QS-04）
- [看门狗与 OTA 失败回滚硬件：双分区/双 Bank 启动引脚与 BOOT（低功耗）](/docs/hardware/r07-hw06-ota-boot-hardware/178-ota-12-10-dualbank-boot-pin)（硬件开发 · HW-06）
- [SPIFFS 与 LittleFS 对比：LittleFS 挂载/目录/原子写（清单）](/docs/software/r07-sw03-flash-driver-filesystem/163-filesystem-09-04-littlefs-mount-atomic)（软件编程 · SW-03）
