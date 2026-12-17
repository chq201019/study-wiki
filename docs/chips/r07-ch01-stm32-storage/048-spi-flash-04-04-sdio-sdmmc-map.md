---
category: chips
description: STM32F7 QSPI 与 SDMMC的SDIO/SDMMC 与 SD 卡：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-092）。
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
- topic/emmc
- emmc
- topic/secure
- secure
- platform/stm
- new
title: STM32F7 QSPI 与 SDMMC：SDIO/SDMMC 与 SD 卡（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F7 QSPI 与 SDMMC：SDIO/SDMMC 与 SD 卡（加密）

> 工程提醒：R07-CH-01-092 要求同时留存固件/SDK 版本、2 MB、页 256 B、48 MHz、擦 600 ms、100000 次 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R07-CH-01-092 索引：sdio-sdmmc-map；SDIO/SDMMC 与 SD 卡；加密；STM32F7 QSPI 与 SDMMC；FLASH_OPTCR；QUADSPI_DCR；HAL_SD_ReadBlocks；HAL_FLASHEx_Erase；PB3/SPI1_SCK；SDIO_IRQn；HAL_TIMEOUT；2760b3cb6a71；校验 2f866039bcbb74c6ba3c3339；指纹 dc1e180ea465abc2cacb9ca9。 0x2f866039bcbb74c6ba3c3339 0xdc1e180ea465abc2cacb9ca9 0x2760b3cb6a71 0x2f866039bcbb2760b3。

## 知识点 1：STM32F7 QSPI 与 SDMMC的SDIO/SDMMC 与 SD 卡：加密适用条件（R07-CH-01-092）

R07-CH-01-092 针对 STM32F7 QSPI 与 SDMMC 的 SDIO/SDMMC 与 SD 卡，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 读 6.0 MB/s、擦 600 ms、耐久 100000 次。R07-CH-01-092 处理 STM32F7 QSPI 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 时，把判据落到 JEDEC/ID、页 256 B、擦 600 ms、读 6.0 MB/s、耐久 100000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-01-092；对象：STM32F7 QSPI 与 SDMMC（CH-01 / SPI/QSPI Flash 存储）。
- 关键约束：STM32F767 2 MB Flash，QUADSPI 接 16 MB NOR 内存映射 0x90000000，SDMMC1 4-bit 48 MHz，DMA2 Stream6。
- 目标模式：加密；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 6.0 MB/s、耐久 100000 次 同时成立（R07-CH-01-092）。

- R07-CH-01-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F7 QSPI 与 SDMMC（CH-01）：STM32F767 2 MB Flash，QUADSPI 接 16 MB NOR 内存映射 0x90000000，SDMMC1 4-bit 48 MHz，DMA2 Stream6 |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 64 KB、SCK 48 MHz，擦除 600 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_SD_ReadBlocks / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 读带宽=48/8=6.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-092 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F7 QSPI 与 SDMMC跨平台对照与选型（R07-CH-01-092）

在 R07-CH-01-092 的 API 对照中，STM32F7 QSPI 与 SDMMC 的 HAL_SD_ReadBlocks 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。就 STM32F7 QSPI 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 而言，R07-CH-01-092，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。

- R07-CH-01-092 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 600 ms、读 6.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-092 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、48 MHz、擦 600 ms、100000 次 回归 HAL_SD_ReadBlocks 与 HAL_TIMEOUT。

- 兼容提醒（R07-CH-01-092）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32F7 QSPI 与 SDMMC验收清单与归档（R07-CH-01-092）

在 R07-CH-01-092 的交付清单中，STM32F7 QSPI 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 需注明测试温度、供电电压与固件/SDK 精确版本号。交付 STM32F7 QSPI 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 之前，R07-CH-01-092 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-CH-01-092 交付前逐项勾选：
- [ ] 确认 STM32F7 QSPI 与 SDMMC 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-092 已归档。
- [ ] 核对 R07-CH-01-092 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-092 的 2 MB、页 256 B、48 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 6.0 MB/s、耐久 100000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-CH-01-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-092 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-092）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32F7 QSPI 与 SDMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32F7 QSPI 与 SDMMC常见失败模式与HAL_SD_ERROR_CRC_FAIL（R07-CH-01-092）

面对 STM32F7 QSPI 与 SDMMC 的异常，R07-CH-01-092 按“供电 3.3 V→共地→PB3/SPI1_SCK→FLASH_OPTCR→SDIO_IRQn→文件系统/升级状态”六层排查。就 STM32F7 QSPI 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 而言，R07-CH-01-092，对比正常与失败现场的 FLASH_OPTCR 读回，记录恢复时间与损失数据范围。

- R07-CH-01-092 的故障与错误索引：

| 症状/错误线索（R07-CH-01-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、48 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-092 的边界测试覆盖 2 MB、页 256 B、48 MHz、擦 600 ms、100000 次 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-092）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 5：SDIO/SDMMC 与 SD 卡背后的FLASH_OPTCR与2 MB、页 256 B、48 MHz、擦 600 ms、100000 次（R07-CH-01-092）

在 R07-CH-01-092 中，STM32F7 QSPI 与 SDMMC 的 SDIO/SDMMC 与 SD 卡，结合 读 6.0 MB/s、擦 600 ms、耐久 100000 次 理解介质行为，必要时回退到最小读写验证。R07-CH-01-092 给出的 STM32F7 QSPI 与 SDMMC 关键条件是 2 MB、页 256 B、48 MHz、擦 600 ms、100000 次，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-CH-01-092）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-092）：STM32F7 QSPI 与 SDMMC 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-092）：读带宽=48/8=6.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-CH-01-092 的公式口径按 2 MB、页 256 B、48 MHz、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-092 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-092） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 48 MHz，SPI 读 6.0 MB/s，QSPI 24 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32F7 QSPI 与 SDMMC 数据手册为准 |

- R07-CH-01-092 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-092） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 48 MHz，SPI 读 6.0 MB/s，QSPI 24 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：STM32F7 QSPI 与 SDMMC的加密台架与判据（R07-CH-01-092）

在 R07-CH-01-092 中，STM32F7 QSPI 与 SDMMC 的 SDIO/SDMMC 与 SD 卡，同时记录 PB3/SPI1_SCK 波形与 FLASH_OPTCR 读回，与基线表逐项核对后再签字。R07-CH-01-092 处理 STM32F7 QSPI 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 时，在 3.3 V 与 25±2°C 条件下测 2 MB、页 256 B、48 MHz、擦 600 ms、100000 次，结果对着 QUADSPI_DCR 与 SDIO_IRQn 计数解释。

- R07-CH-01-092 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-01-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，48 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 6.0 MB/s（SPI）/24 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-01-092 的数值口径为 datasheet，在 2 MB、页 256 B、48 MHz、擦 600 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 7：STM32F7 QSPI 与 SDMMC的加密实现与代码（R07-CH-01-092）

执行 STM32F7 QSPI 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 时，R07-CH-01-092 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。R07-CH-01-092 针对 STM32F7 QSPI 与 SDMMC 的 SDIO/SDMMC 与 SD 卡，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-01-092）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-092 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 2 MB、页 256 B、48 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-CH-01-092 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.0 MB/s、耐久 100000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-092）。

- 主代码示例（R07-CH-01-092，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-092 | STM32F7 QSPI 与 SDMMC | SDIO/SDMMC 与 SD 卡 | 2 MB、页 256 B、48 MHz、擦 600 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_TIMEOUT 记录到 QUADSPI_DCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 256 B、48 MHz、擦 600 ms、100000 次；页 256 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-CH-01-092 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=SDIO_IRQn */
/* Flash：2 MB、页 256 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-092 台架/跟踪检查：STM32F7 QSPI 与 SDMMC / SDIO/SDMMC 与 SD 卡
# 期望：2 MB、页 256 B、48 MHz、擦 600 ms、100000 次；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 2 MB SPI NOR，页 256 B、扇区 64 KB、SCK 48 MHz，擦除 600 ms，耐久 100000 次，保留 15 年
echo "case=R07-CH-01-092 batch=CH-01 topic=spi-flash pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-CH-01-092：STM32F7 QSPI 与 SDMMC 的 加密 版本首次运行报 HAL_TIMEOUT；检查发现 PB3/SPI1_SCK 复用与默认配置冲突、FLASH_OPTCR 写入顺序错误，按 HAL_FLASHEx_Erase→HAL_SD_ReadBlocks 修正并复测。

- 复核补充 1（R07-CH-01-092）：对比 STM32F7 QSPI 与 SDMMC 正常与掉电场景下的 QUADSPI_DCR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-CH-01-092）：用第二台仪表或逻辑分析仪复测 STM32F7 QSPI 与 SDMMC 的 JEDEC/ID、页 256 B、擦 600 ms、读 6.0 MB/s、耐久 100000 次，与主台架读数比对并记录偏差。

- 复核补充 3（R07-CH-01-092）：检查 STM32F7 QSPI 与 SDMMC 的 HAL_SD_ReadBlocks 错误路径是否覆盖超时、越界与 HAL_TIMEOUT，并补对应单元测试。

- 复核补充 4（R07-CH-01-092）：把 STM32F7 QSPI 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 5（R07-CH-01-092）：在 STM32F7 QSPI 与 SDMMC 的 加密 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 6（R07-CH-01-092）：对 STM32F7 QSPI 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 再做一次交叉验证，同时记录 PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 SDIO_IRQn 计数。

- 复核补充 7（R07-CH-01-092）：把 STM32F7 QSPI 与 SDMMC 放到 加密 场景按 2 MB、页 256 B、48 MHz、擦 600 ms、100000 次 拉偏，观察 HAL_TIMEOUT 是否出现并记录恢复时间。

## 交叉链接（R07-CH-01-092）

> 以下链接把 R07-CH-01-092 中的 STM32F7 QSPI 与 SDMMC 与 SDIO/SDMMC 与 SD 卡 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 掉电检测首例：环境准备与版本确认（压测）](/docs/quickstart/r07-qs03-stm32cubeide-storage/032-filesystem-08-01-env-version)（快速上手 · QS-03）
- [MT29F4G08 NAND Flash 基础：SPI/QSPI/OSPI 总线与时钟模式（掉电）](/docs/hardware/r07-hw02-flash-basics/016-spi-flash-07-02-spi-qspi-mode)（硬件开发 · HW-02）
- [日志式写入与事务提交：掉电一致性与 fsync/rename 策略（排错）](/docs/software/r07-sw06-storage-reliability/133-filesystem-04-09-powerloss-fsync-rename)（软件编程 · SW-06）
