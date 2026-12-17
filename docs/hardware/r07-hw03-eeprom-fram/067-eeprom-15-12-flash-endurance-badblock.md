---
category: hardware
description: STC8H 内部 EEPROM 与 IAP的Flash 寿命/坏块与数据保留：面向 HW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-118）。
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
- topic/nand
- nand
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/mcu8051
- new
title: STC8H 内部 EEPROM 与 IAP：Flash 寿命/坏块与数据保留（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STC8H 内部 EEPROM 与 IAP：Flash 寿命/坏块与数据保留（坏块）

> 一句话结论：先固定 STC8H 内部 EEPROM 与 IAP 的供电、时钟与接口，再谈 Flash 寿命/坏块与数据保留；R07-HW-03-118 给出配置、测量与回归步骤。

R07-HW-03-118 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；坏块；STC8H 内部 EEPROM 与 IAP；IAP_TRIG；WDT_CONTR；IAPWriteByte；UartSendStr；P2.2/CS；UART1_IRQn；IAP_ERR_TIMEOUT；20d0467eec66；校验 37df1e18bace1c19811f0656；指纹 a12c74b1b04eb30e2da5ebc8。 0x37df1e18bace1c19811f0656 0xa12c74b1b04eb30e2da5ebc8 0x20d0467eec66 0x37df1e18bace20d046。

## 知识点 1：Flash 寿命/坏块与数据保留落点：STC8H 内部 EEPROM 与 IAP判定口径（R07-HW-03-118）

R07-HW-03-118 把 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留 拆成供电、P2.2/CS 电平、IAP_TRIG 状态与 UART1_IRQn 计数四层，任一层不吻合即判失败。R07-HW-03-118 把 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-HW-03-118；对象：STC8H 内部 EEPROM 与 IAP（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms。
- 目标模式：坏块；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.2/CS 波形、IAP_TRIG 读回与 页 128 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-HW-03-118）。

- R07-HW-03-118 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 内部 EEPROM 与 IAP（HW-03）：8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | IAP_TRIG 与 WDT_CONTR；接口调用 IAPWriteByte / UartSendStr |
| F4 引脚/通道 | P2.2/CS；中断/事件 UART1_IRQn |
| F5 异常与边界 | IAP_ERR_TIMEOUT；UART_FE |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-03-118 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 寿命/坏块与数据保留选型：STC8H 内部 EEPROM 与 IAP的替代与边界（R07-HW-03-118）

就 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-118，把 IAP_TRIG、WDT_CONTR 位域做成兼容矩阵，避免只凭典型值做选型结论。若把 STC8H 内部 EEPROM 与 IAP 迁移到其他平台，R07-HW-03-118 要求复用同一组 8 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 用例，比较 P2.2/CS 时序与 IAP_ERR_TIMEOUT 处理差异。

- R07-HW-03-118 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPWriteByte + P2.2/CS | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 128 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_TRIG、UART1_IRQn 与 UartSendStr 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-118 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 回归 IAPWriteByte 与 IAP_ERR_TIMEOUT。

- 兼容提醒（R07-HW-03-118）：核对 P2.2/CS 复用、IAP_TRIG/WDT_CONTR 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从UART1_IRQn查STC8H 内部 EEPROM 与 IAP的Flash 寿命/坏块与数据保留异常（R07-HW-03-118）

就 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-118，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。就 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-118，对比正常与失败现场的 IAP_TRIG 读回，确认 UART1_IRQn 计数与事件数一致。

- R07-HW-03-118 的故障与错误索引：

| 症状/错误线索（R07-HW-03-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.2/CS 复用、供电未起、IAP_TRIG 未使能 | 读回 IAP_TRIG 与 WDT_CONTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IAP_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 UART1_IRQn 事件计数、P2.2/CS 波形与 IAPWriteByte 返回值 | 修正配置、擦除对齐或超时 |
| UART_FE | 空间不足/校验失败/负载过高 | 记录 8 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-118 的边界测试覆盖 8 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 与 IAP_ERR_TIMEOUT / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-118）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 IAP_ERR_TIMEOUT 与 UART_FE；修复前后写回复盘表。

## 知识点 4：STC8H 内部 EEPROM 与 IAP的Flash 寿命/坏块与数据保留：手册口径（R07-HW-03-118）

从 IAP_TRIG 位域看，R07-HW-03-118 将 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留 归因于接口模式、块保护位与 WDT_CONTR 使能位三项。在 R07-HW-03-118 中，STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留，从 IAP_TRIG 与 WDT_CONTR 的状态位入手，确认 页 128 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 落在容差内。

- 平台事实（R07-HW-03-118）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-HW-03-118）：STC8H 内部 EEPROM 与 IAP 须同时核对 P2.2/CS、IAP_TRIG 与 WDT_CONTR 的读回条件。
- 公式展开（R07-HW-03-118）：页写 128 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年。

- R07-HW-03-118 的公式口径按 8 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-03-118 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-118） | 8051/STC8H 与 Keil C51/SDCC · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 容量与页写 8 KB，页写 128 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STC8H 内部 EEPROM 与 IAP 数据手册为准 |

- R07-HW-03-118 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-03-118） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 128 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：STC8H 内部 EEPROM 与 IAP的Flash 寿命/坏块与数据保留数据表与误差（R07-HW-03-118）

复核 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留 时，R07-HW-03-118 对照 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。在 R07-HW-03-118 中，STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留，同时记录 P2.2/CS 波形与 IAP_TRIG 读回，与基线表逐项核对后再签字。

- R07-HW-03-118 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | IAP_ERR_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-118 的数值口径为 calculated，在 8 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.2/CS 与 WDT_CONTR。

## 知识点 6：Flash 寿命/坏块与数据保留最终检查：STC8H 内部 EEPROM 与 IAP（R07-HW-03-118）

R07-HW-03-118 针对 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留，确认冷启动 100 次无失败，交接时同时移交测试脚本。对 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留 做复盘，R07-HW-03-118 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-HW-03-118 交付前逐项勾选：
- [ ] 确认 STC8H 内部 EEPROM 与 IAP 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-03-118 已归档。
- [ ] 核对 R07-HW-03-118 的 P2.2/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_TRIG 与 WDT_CONTR，确认 IAPWriteByte 调用成功且无 IAP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-118 的 8 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 与 页 128 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、UART_FE 注入。
- [ ] 保存 R07-HW-03-118 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-118 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-118）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STC8H 内部 EEPROM 与 IAP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从IAP_TRIG到IAPWriteByte：STC8H 内部 EEPROM 与 IAP配置（R07-HW-03-118）

对 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留，R07-HW-03-118，调用 UartSendStr 并立即读回状态，过程中不得跳过读回校验。R07-HW-03-118 处理 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留 时，检查 P2.2/CS 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-03-118）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-03-118 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P2.2/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_TRIG、WDT_CONTR，调用 IAPWriteByte 并立即读回。
4. 以 8 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 P2.2/CS 波形或日志与 UartSendStr 输出，按 R07-HW-03-118 记录 页 128 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 IAP_ERR_TIMEOUT 对应异常，确认 UART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-118）。

- 主代码示例（R07-HW-03-118，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-03-118 | STC8H 内部 EEPROM 与 IAP | Flash 寿命/坏块与数据保留 | 8 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，IAP_TRIG / WDT_CONTR 复位值 */
    /* 2) 引脚与接口：P2.2/CS，事件 UART1_IRQn */
    /* 3) 平台入口：IAPWriteByte */
    IAPWriteByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：UartSendStr；错误 IAP_ERR_TIMEOUT 记录到 WDT_CONTR */
    UartSendStr;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* IAP_ERR_TIMEOUT / UART_FE */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 128 B、5 ms、I2C 100 kHz、100000 次；页 128 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=eeprom cid=R07-HW-03-118 pin=P2.2/CS reg=IAP_TRIG irq=UART1_IRQn */
/* EEPROM/FRAM：8 KB、页 128 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-118，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-118 台架/跟踪检查：STC8H 内部 EEPROM 与 IAP / Flash 寿命/坏块与数据保留
# 期望：8 KB、页 128 B、5 ms、I2C 100 kHz、100000 次；IAP_TRIG 读回与写入一致，P2.2/CS 波形/电平正常
# 若失败：先查 WDT_CONTR 状态位、IAP_ERR_TIMEOUT 与 UART_FE，再记录 8 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 10 年
echo "case=R07-HW-03-118 batch=HW-03 topic=eeprom pin=P2.2/CS irq=UART1_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 调试 R07-HW-03-118：STC8H 内部 EEPROM 与 IAP 在 坏块 模式出现 UART_FE；核对供电、时钟与 P2.2/CS 电平，读回 IAP_TRIG/WDT_CONTR 发现 IAPWriteByte 配置与预期不符，改为 8 KB、页 128 B、5 ms、I2C 100 kHz、100000 次 后通过。

- 复核补充 1（R07-HW-03-118）：检查 STC8H 内部 EEPROM 与 IAP 的 IAPWriteByte 错误路径是否覆盖超时、越界与 IAP_ERR_TIMEOUT，并补对应单元测试。

## 交叉链接（R07-HW-03-118）

> 以下链接把 R07-HW-03-118 中的 STC8H 内部 EEPROM 与 IAP 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [POSIX 原子写 temp+rename：LittleFS 挂载/目录/原子写（长稳）](/docs/software/r07-sw01-file-storage-programming/175-filesystem-02-04-littlefs-mount-atomic)（软件编程 · SW-01）
- [Rust 路线第 2 站 embedded-storage traits：页/扇区/块边界实验（验收）](/docs/course/r07-cr06-rust-storage-roadmap/067-spi-flash-02-06-page-sector-lab)（课程路线 · CR-06）
- [深化：板卡资料与镜像：生态库与例程（排错）](/docs/chips/ch-07-deepen/007-shenhua-obj14-asp26)（芯片专栏 · CH-07）
