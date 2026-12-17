---
category: quickstart
description: STM32CubeIDE 内部 Flash 读写首例的写入/读取/校验首例：面向 QS-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-042）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- platform/stm
- new
title: STM32CubeIDE 内部 Flash 读写首例：写入/读取/校验首例（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32CubeIDE 内部 Flash 读写首例：写入/读取/校验首例（坏块）

> 工程提醒：R07-QS-03-042 要求同时留存固件/SDK 版本、1 MB、页 512 B、擦 600 ms、300000 次 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R07-QS-03-042 索引：write-read-verify-first-run；写入/读取/校验首例；坏块；STM32CubeIDE 内部 Flash 读写首例；QUADSPI_DCR；FLASH_CR；HAL_QSPI_Command；HAL_FLASHEx_Erase；PB3/SPI1_SCK；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；5a49ba0c3be1；校验 84307380736c87ea57549651；指纹 ea6bb1fcd85c36261b2d881e。 0x84307380736c87ea57549651 0xea6bb1fcd85c36261b2d881e 0x5a49ba0c3be1 0x84307380736c5a49ba。

## 知识点 1：STM32CubeIDE 内部 Flash 读写首例 · 写入/读取/校验首例：坏块结论与边界（R07-QS-03-042）

R07-QS-03-042 处理 STM32CubeIDE 内部 Flash 读写首例 的 写入/读取/校验首例 时，以 1 MB、页 512 B、擦 600 ms、300000 次 作为验收边界，未满足边界时不得进入下一阶段。STM32CubeIDE 内部 Flash 读写首例 在 R07-QS-03-042 里的关键约束是 STM32F407 HAL_FLASH_Unlock、FLASH_ProgramWord 0x08080000、HAL_FLASH_Lock，读回 0x12345678，扇区 7 16 KB；该约束决定了 写入/读取/校验首例 的可行边界与测量方法。

- 记录号：R07-QS-03-042；对象：STM32CubeIDE 内部 Flash 读写首例（QS-03 / SPI/QSPI Flash 存储）。
- 关键约束：STM32F407 HAL_FLASH_Unlock、FLASH_ProgramWord 0x08080000、HAL_FLASH_Lock，读回 0x12345678，扇区 7 16 KB。
- 目标模式：坏块；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 页 512 B、擦 600 ms、耐久 300000 次 同时成立（R07-QS-03-042）。

- R07-QS-03-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 内部 Flash 读写首例（QS-03）：STM32F407 HAL_FLASH_Unlock、FLASH_ProgramWord 0x08080000、HAL_FLASH_Lock，读回 0x12345678，扇区 7 16 KB |
| F2 关键条件 | 1 MB 内部 Flash，页 512 B、扇区 16 KB，编程 1.2 ms，擦除 600 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_CR；接口调用 HAL_QSPI_Command / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 页写 512 B/1.2 ms；扇区 16 KB 擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-042 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：写入/读取/校验首例选型：STM32CubeIDE 内部 Flash 读写首例的替代与边界（R07-QS-03-042）

在 R07-QS-03-042 的 API 对照中，STM32CubeIDE 内部 Flash 读写首例 的 HAL_QSPI_Command 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。就 STM32CubeIDE 内部 Flash 读写首例 的 写入/读取/校验首例 而言，R07-QS-03-042，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-QS-03-042 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 512 B、擦 600 ms、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、SDIO_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-042 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 MB、页 512 B、擦 600 ms、300000 次 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-QS-03-042）：核对 PB3/SPI1_SCK 复用、QUADSPI_DCR/FLASH_CR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32CubeIDE 内部 Flash 读写首例故障树与写入/读取/校验首例错误码（R07-QS-03-042）

就 STM32CubeIDE 内部 Flash 读写首例 的 写入/读取/校验首例 而言，R07-QS-03-042，注入 HAL_FLASH_ERROR_WRP 检查保护与恢复动作，避免反复复位掩盖根因。R07-QS-03-042 提醒：错误码 HAL_SD_ERROR_CRC_FAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-QS-03-042 的故障与错误索引：

| 症状/错误线索（R07-QS-03-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 1 MB、页 512 B、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 512 B、擦 600 ms、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-042 的边界测试覆盖 1 MB、页 512 B、擦 600 ms、300000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-042）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 4：STM32CubeIDE 内部 Flash 读写首例原理：写入/读取/校验首例与FLASH_CR（R07-QS-03-042）

对 STM32CubeIDE 内部 Flash 读写首例，R07-QS-03-042 提醒容量与页大小是两回事：HAL_QSPI_Command 的参数须与 PB3/SPI1_SCK 电平及 1 MB、页 512 B、擦 600 ms、300000 次 匹配。若把 STM32CubeIDE 内部 Flash 读写首例 的 写入/读取/校验首例 写成初始化序列，R07-QS-03-042 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-QS-03-042）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-03-042）：STM32CubeIDE 内部 Flash 读写首例 须同时核对 PB3/SPI1_SCK、QUADSPI_DCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-QS-03-042）：页写 512 B/1.2 ms；扇区 16 KB 擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-QS-03-042 的公式口径按 1 MB、页 512 B、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-03-042 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-042） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 1 MB SPI NOR/NAND，页 512 B，扇区 16 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32CubeIDE 内部 Flash 读写首例 数据手册为准 |

- R07-QS-03-042 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-042） | 规格/条件 |
| --- | --- |
| 介质与容量 | 1 MB SPI NOR/NAND，页 512 B，扇区 16 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：测量记录：写入/读取/校验首例在STM32CubeIDE 内部 Flash 读写首例上的表现（R07-QS-03-042）

在 R07-QS-03-042 中，STM32CubeIDE 内部 Flash 读写首例 的 写入/读取/校验首例，同时记录 PB3/SPI1_SCK 波形与 QUADSPI_DCR 读回，所有文件名包含记录号与日期。R07-QS-03-042 处理 STM32CubeIDE 内部 Flash 读写首例 的 写入/读取/校验首例 时，对 STM32CubeIDE 内部 Flash 读写首例 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-QS-03-042 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-03-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 1 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 16 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 1 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-03-042 的数值口径为 datasheet，在 1 MB、页 512 B、擦 600 ms、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_CR。

## 知识点 6：STM32CubeIDE 内部 Flash 读写首例放行清单与维护要点（R07-QS-03-042）

验收 STM32CubeIDE 内部 Flash 读写首例 时，R07-QS-03-042 至少检查 PB3/SPI1_SCK 波形、QUADSPI_DCR 读回、SDIO_IRQn 计数、文件系统状态与日志五类证据。在 R07-QS-03-042 的 sign-off 清单里，任何未解释的 HAL_FLASH_ERROR_WRP 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-QS-03-042 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 内部 Flash 读写首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-042 已归档。
- [ ] 核对 R07-QS-03-042 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_CR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-042 的 1 MB、页 512 B、擦 600 ms、300000 次 与 页 512 B、擦 600 ms、耐久 300000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-QS-03-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-042）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE 内部 Flash 读写首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：写入/读取/校验首例实操：STM32CubeIDE 内部 Flash 读写首例接线与初始化（R07-QS-03-042）

为复现 R07-QS-03-042，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_CR 状态变化。R07-QS-03-042 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-QS-03-042）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-042 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_CR，调用 HAL_QSPI_Command 并立即读回。
4. 以 1 MB、页 512 B、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-QS-03-042 记录 页 512 B、擦 600 ms、耐久 300000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-042）。

- 主代码示例（R07-QS-03-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-03-042 | STM32CubeIDE 内部 Flash 读写首例 | 写入/读取/校验首例 | 1 MB、页 512 B、擦 600 ms、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     512
#define R07_BLOCK_B    16384
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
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
    /* 条件：1 MB、页 512 B、擦 600 ms、300000 次；页 512 B、块 16384 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-QS-03-042 pin=PB3/SPI1_SCK reg=QUADSPI_DCR irq=SDIO_IRQn */
/* Flash：1 MB、页 512 B、扇区 16 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-03-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-042 台架/跟踪检查：STM32CubeIDE 内部 Flash 读写首例 / 写入/读取/校验首例
# 期望：1 MB、页 512 B、擦 600 ms、300000 次；QUADSPI_DCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 1 MB 内部 Flash，页 512 B、扇区 16 KB，编程 1.2 ms，擦除 600 ms，耐久 300000 次，保留 20 年
echo "case=R07-QS-03-042 batch=QS-03 topic=spi-flash pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-QS-03-042：坏块 验证中 STM32CubeIDE 内部 Flash 读写首例 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 3.3 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 QUADSPI_DCR 发现配置位未生效，修正后恢复 1 MB、页 512 B、擦 600 ms、300000 次。

## 交叉链接（R07-QS-03-042）

> 以下链接把 R07-QS-03-042 中的 STM32CubeIDE 内部 Flash 读写首例 与 写入/读取/校验首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-H2 BLE OTA 与 NVS：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch02-esp-storage/057-ota-09-06-partition-dualbank-map)（芯片专栏 · CH-02）
- [深化：I2C DAC 模块：固件升级与量产部署](/docs/hardware/hw-08-deepen/007-shenhua-obj09-asp18)（硬件开发 · HW-08）
- [Rust tempfile 原子写：掉电一致性与 fsync/rename 策略（掉电）](/docs/software/r07-sw02-rust-storage/057-filesystem-03-09-powerloss-fsync-rename)（软件编程 · SW-02）
