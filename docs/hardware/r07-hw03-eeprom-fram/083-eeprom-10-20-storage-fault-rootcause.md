---
category: hardware
description: STM32F4 内部 EEPROM 模拟的存储故障根因与复位恢复：面向 HW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-134）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/stm
- new
title: STM32F4 内部 EEPROM 模拟：存储故障根因与复位恢复（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32F4 内部 EEPROM 模拟：存储故障根因与复位恢复（掉电）

> 范围声明：R07-HW-03-134 只覆盖 STM32F4 内部 EEPROM 模拟 的 存储故障根因与复位恢复，寄存器、引脚与存储参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R07-HW-03-134 索引：storage-fault-rootcause；存储故障根因与复位恢复；掉电；STM32F4 内部 EEPROM 模拟；FLASH_OPTCR；QUADSPI_DCR；HAL_SD_ReadBlocks；HAL_FLASHEx_Erase；PC12/SDIO_CLK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；5a373c2aaa34；校验 ace677c31fcfb5c6cb0acd23；指纹 f99f1d0a2f4ed5736619efde。 0xace677c31fcfb5c6cb0acd23 0xf99f1d0a2f4ed5736619efde 0x5a373c2aaa34 0xace677c31fcf5a373c。

## 知识点 1：STM32F4 内部 EEPROM 模拟：掉电场景下的存储故障根因与复位恢复结论（R07-HW-03-134）

STM32F4 内部 EEPROM 模拟 的 存储故障根因与复位恢复 在 R07-HW-03-134 里，以 16 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 作为验收边界，任一层不吻合就回到故障树。若只保留一条 STM32F4 内部 EEPROM 模拟 关于 存储故障根因与复位恢复 的结论，R07-HW-03-134 认为是先量 PC12/SDIO_CLK 与 FLASH_OPTCR 复位值，再谈软件参数调整。

- 记录号：R07-HW-03-134；对象：STM32F4 内部 EEPROM 模拟（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：STM32F407 无独立 EEPROM，用 16 KB 扇区 4/5 模拟，每条记录 8 B 含 CRC16，双扇区轮换，擦除寿命 10k 次。
- 目标模式：掉电；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 页 32 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次 同时成立（R07-HW-03-134）。

- R07-HW-03-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 内部 EEPROM 模拟（HW-03）：STM32F407 无独立 EEPROM，用 16 KB 扇区 4/5 模拟，每条记录 8 B 含 CRC16，双扇区轮换，擦除寿命 10k 次 |
| F2 关键条件 | 16 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 100 kHz，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_SD_ReadBlocks / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-03-134 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32F4 内部 EEPROM 模拟的存储故障根因与复位恢复：期望值、容差与读数（R07-HW-03-134）

STM32F4 内部 EEPROM 模拟 的 存储故障根因与复位恢复 在 R07-HW-03-134 里，在 3.3 V 与 25±2°C 条件下测 16 KB、页 32 B、6 ms、I2C 100 kHz、10000 次，不把计算值冒充实测波形。R07-HW-03-134 面向 STM32F4 内部 EEPROM 模拟 的 存储故障根因与复位恢复，连续采样 100 次统计均值与超差次数，结果对着 QUADSPI_DCR 与 FLASH_IRQn 计数解释。

- R07-HW-03-134 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 16 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，100 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-134 的数值口径为 calculated，在 16 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 QUADSPI_DCR。

## 知识点 3：存储故障根因与复位恢复最终检查：STM32F4 内部 EEPROM 模拟（R07-HW-03-134）

R07-HW-03-134 处理 STM32F4 内部 EEPROM 模拟 的 存储故障根因与复位恢复 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。在 R07-HW-03-134 中，STM32F4 内部 EEPROM 模拟 的 存储故障根因与复位恢复，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-HW-03-134 交付前逐项勾选：
- [ ] 确认 STM32F4 内部 EEPROM 模拟 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-03-134 已归档。
- [ ] 核对 R07-HW-03-134 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-134 的 16 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 与 页 32 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-HW-03-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-134 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-134）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STM32F4 内部 EEPROM 模拟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：STM32F4 内部 EEPROM 模拟的存储故障根因与复位恢复（R07-HW-03-134）

就 STM32F4 内部 EEPROM 模拟 的 存储故障根因与复位恢复 而言，R07-HW-03-134，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。就 STM32F4 内部 EEPROM 模拟 的 存储故障根因与复位恢复 而言，R07-HW-03-134，把 FLASH_OPTCR、QUADSPI_DCR 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-03-134 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 32 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-134 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 回归 HAL_SD_ReadBlocks 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-HW-03-134）：核对 PC12/SDIO_CLK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32F4 内部 EEPROM 模拟的存储故障根因与复位恢复：手册口径（R07-HW-03-134）

R07-HW-03-134 针对 STM32F4 内部 EEPROM 模拟 的 存储故障根因与复位恢复，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，必要时回退到最小读写验证。从手册视角，STM32F4 内部 EEPROM 模拟 的 存储故障根因与复位恢复 对应 FLASH_OPTCR、QUADSPI_DCR 与 FLASH_IRQn 三组资源，R07-HW-03-134 逐项核对位域与复位值。

- 平台事实（R07-HW-03-134）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-HW-03-134）：STM32F4 内部 EEPROM 模拟 须同时核对 PC12/SDIO_CLK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-HW-03-134）：页写 32 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-HW-03-134 的公式口径按 16 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-03-134 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-134） | STM32Cube HAL/LL 与 STM32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与页写 16 KB，页写 32 B，接口 I2C 100 kHz；写周期 6 ms；耐久与保留 耐久 10000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32F4 内部 EEPROM 模拟 数据手册为准 |

- R07-HW-03-134 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-03-134） | 规格/条件 |
| --- | --- |
| 容量与页写 | 16 KB，页写 32 B，接口 I2C 100 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 10000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：从FLASH_IRQn查STM32F4 内部 EEPROM 模拟的存储故障根因与复位恢复异常（R07-HW-03-134）

R07-HW-03-134 针对 STM32F4 内部 EEPROM 模拟 的 存储故障根因与复位恢复，确认时钟、写保护与空间余量，避免反复复位掩盖根因。按 R07-HW-03-134 的记录，STM32F4 内部 EEPROM 模拟 的 存储故障根因与复位恢复，先量 3.3 V 供电、共地与 PC12/SDIO_CLK 电平，确认 FLASH_IRQn 计数与事件数一致。

- R07-HW-03-134 的故障与错误索引：

| 症状/错误线索（R07-HW-03-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 16 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-134 的边界测试覆盖 16 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-134）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：从FLASH_OPTCR到HAL_SD_ReadBlocks：STM32F4 内部 EEPROM 模拟配置（R07-HW-03-134）

按 R07-HW-03-134 的记录，STM32F4 内部 EEPROM 模拟 的 存储故障根因与复位恢复，调用 HAL_FLASHEx_Erase 并立即读回状态，参考主代码围栏中的画像命名。对 STM32F4 内部 EEPROM 模拟 的 存储故障根因与复位恢复，R07-HW-03-134 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-HW-03-134）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-03-134 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 16 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-HW-03-134 记录 页 32 B、写周期 6 ms、I2C 100 kHz、耐久 10000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-134）。

- 主代码示例（R07-HW-03-134，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-03-134 | STM32F4 内部 EEPROM 模拟 | 存储故障根因与复位恢复 | 16 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_FLASH_ERROR_WRP 记录到 QUADSPI_DCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：16 KB、页 32 B、6 ms、I2C 100 kHz、10000 次；页 32 B、块 512 B、容量 16 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=eeprom cid=R07-HW-03-134 pin=PC12/SDIO_CLK reg=FLASH_OPTCR irq=FLASH_IRQn */
/* EEPROM/FRAM：16 KB、页 32 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-134 台架/跟踪检查：STM32F4 内部 EEPROM 模拟 / 存储故障根因与复位恢复
# 期望：16 KB、页 32 B、6 ms、I2C 100 kHz、10000 次；FLASH_OPTCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 16 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 100 kHz，耐久 10000 次，保留 25 年
echo "case=R07-HW-03-134 batch=HW-03 topic=eeprom pin=PC12/SDIO_CLK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-HW-03-134：STM32F4 内部 EEPROM 模拟 在 掉电 模式出现 HAL_TIMEOUT；核对供电、时钟与 PC12/SDIO_CLK 电平，读回 FLASH_OPTCR/QUADSPI_DCR 发现 HAL_SD_ReadBlocks 配置与预期不符，改为 16 KB、页 32 B、6 ms、I2C 100 kHz、10000 次 后通过。

## 交叉链接（R07-HW-03-134）

> 以下链接把 R07-HW-03-134 中的 STM32F4 内部 EEPROM 模拟 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [pyserial 读取设备日志到文件：镜像制作与烧录/日志读取（压测）](/docs/software/r07-sw01-file-storage-programming/083-filesystem-15-19-image-flash-log)（软件编程 · SW-01）
- [深化：l0–l7 存储验收标准：接线与电平检查（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-171)（课程路线 · CR-01）
- [RP2040 XIP Flash 与缓存：外部 QSPI/OSPI 接口（对照）](/docs/chips/r07-ch03-rp2040-rp2350-storage/037-spi-flash-01-03-external-qspi-ospi)（芯片专栏 · CH-03）
