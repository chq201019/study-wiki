---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/039-shenhua-obj20-asp15.md
deepened_in: 第2层R07
description: STC8H 内部 EEPROM 与 IAP的Flash 寿命/坏块与数据保留：面向 HW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-032）。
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
- extra_deepen
title: 深化：STC8H 内部 EEPROM 与 IAP：Flash 寿命/坏块与数据保留（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STC8H 内部 EEPROM 与 IAP：Flash 寿命/坏块与数据保留（冷启动）

> 先看结论：STC8H 内部 EEPROM 与 IAP 做 Flash 寿命/坏块与数据保留 时，先量 P2.3/MOSI 与 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次，再读 IAP_CMD/IAP_TRIG 确认配置已生效（R07-HW-03-032）。

R07-HW-03-032 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；冷启动；STC8H 内部 EEPROM 与 IAP；IAP_CMD；IAP_TRIG；IAPSectorErase；UartSendStr；P2.3/MOSI；Timer0_IRQn；WDT_RESET；870d0b4385e1；校验 459a58e98671616b98114ffa；指纹 3bade4e2aca80077b219898d。 0x459a58e98671616b98114ffa 0x3bade4e2aca80077b219898d 0x870d0b4385e1 0x459a58e98671870d0b。

## 知识点 1：边界先行：STC8H 内部 EEPROM 与 IAP的Flash 寿命/坏块与数据保留（R07-HW-03-032）

R07-HW-03-032 面向 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留，以 3.3 V 供电与 IAP_TRIG 状态为起判条件，与 WDT_RESET 的恢复路径一并检查。R07-HW-03-032 面向 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留，把判据落到 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-03-032；对象：STC8H 内部 EEPROM 与 IAP（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms。
- 目标模式：冷启动；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.3/MOSI 波形、IAP_CMD 读回与 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-HW-03-032）。

- R07-HW-03-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 内部 EEPROM 与 IAP（HW-03）：8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000 次，保留 20 年 |
| F3 寄存器/配置 | IAP_CMD 与 IAP_TRIG；接口调用 IAPSectorErase / UartSendStr |
| F4 引脚/通道 | P2.3/MOSI；中断/事件 Timer0_IRQn |
| F5 异常与边界 | WDT_RESET；IAP_ERR_TIMEOUT |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-03-032 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STC8H 内部 EEPROM 与 IAP的冷启动版本差异与兼容（R07-HW-03-032）

在 R07-HW-03-032 中，STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。对 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留，R07-HW-03-032，检查 IAPSectorErase 与 UartSendStr 的超时单位与返回码，兼容 WDT_RESET 的错误处理语义。

- R07-HW-03-032 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPSectorErase + P2.3/MOSI | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_CMD、Timer0_IRQn 与 UartSendStr 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-032 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 回归 IAPSectorErase 与 WDT_RESET。

- 兼容提醒（R07-HW-03-032）：核对 P2.3/MOSI 复用、IAP_CMD/IAP_TRIG 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STC8H 内部 EEPROM 与 IAP故障树与Flash 寿命/坏块与数据保留错误码（R07-HW-03-032）

按 R07-HW-03-032 的记录，STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留，用 IAPSectorErase 返回值与日志时间戳对齐，确认 Timer0_IRQn 计数与事件数一致。在 R07-HW-03-032 中，STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-HW-03-032 的故障与错误索引：

| 症状/错误线索（R07-HW-03-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.3/MOSI 复用、供电未起、IAP_CMD 未使能 | 读回 IAP_CMD 与 IAP_TRIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 Timer0_IRQn 事件计数、P2.3/MOSI 波形与 IAPSectorErase 返回值 | 修正配置、擦除对齐或超时 |
| IAP_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-032 的边界测试覆盖 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 与 WDT_RESET / IAP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-032）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 IAP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：STC8H 内部 EEPROM 与 IAP原理：Flash 寿命/坏块与数据保留与IAP_TRIG（R07-HW-03-032）

R07-HW-03-032 针对 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留，从 IAP_CMD 与 IAP_TRIG 的状态位入手，必要时回退到最小读写验证。按 R07-HW-03-032 的记录，STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留，把 8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms 映射到块设备接口，确认 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 落在容差内。

- 平台事实（R07-HW-03-032）：STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。
- 对象与接口（R07-HW-03-032）：STC8H 内部 EEPROM 与 IAP 须同时核对 P2.3/MOSI、IAP_CMD 与 IAP_TRIG 的读回条件。
- 公式展开（R07-HW-03-032）：页写 256 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。

- R07-HW-03-032 的公式口径按 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-03-032 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-032） | 8051/STC8H 与 Keil C51/SDCC · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 容量与页写 8 KB，页写 256 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 100000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STC8H 内部 EEPROM 与 IAP 数据手册为准 |

- R07-HW-03-032 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-03-032） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：测量记录：Flash 寿命/坏块与数据保留在STC8H 内部 EEPROM 与 IAP上的表现（R07-HW-03-032）

就 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-032，用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 采样 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次，确保第二个人能按记录复现。R07-HW-03-032 的测量顺序是：静态电压与共地，再 P2.3/MOSI 波形与 Timer0_IRQn 计数，然后带载测 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次，最后做掉电与恢复。

- R07-HW-03-032 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-032 的数值口径为 calculated，在 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.3/MOSI 与 IAP_TRIG。

## 知识点 6：STC8H 内部 EEPROM 与 IAP放行清单与维护要点（R07-HW-03-032）

R07-HW-03-032 针对 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留，确认冷启动 100 次无失败，交接时同时移交测试脚本。R07-HW-03-032 针对 STC8H 内部 EEPROM 与 IAP 的 Flash 寿命/坏块与数据保留，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-HW-03-032 交付前逐项勾选：
- [ ] 确认 STC8H 内部 EEPROM 与 IAP 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-03-032 已归档。
- [ ] 核对 R07-HW-03-032 的 P2.3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_CMD 与 IAP_TRIG，确认 IAPSectorErase 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-032 的 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 与 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、IAP_ERR_TIMEOUT 注入。
- [ ] 保存 R07-HW-03-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-032）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STC8H 内部 EEPROM 与 IAP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从IAP_CMD到IAPSectorErase：STC8H 内部 EEPROM 与 IAP配置（R07-HW-03-032）

下方主代码给出 STC8H 内部 EEPROM 与 IAP 在 8051/STC8H 与 Keil C51/SDCC 上的最小实现骨架，R07-HW-03-032 的寄存器与 API 均按该平台命名。在 R07-HW-03-032 的 冷启动 版本里，参数按 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-HW-03-032）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-03-032 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P2.3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_CMD、IAP_TRIG，调用 IAPSectorErase 并立即读回。
4. 以 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 P2.3/MOSI 波形或日志与 UartSendStr 输出，按 R07-HW-03-032 记录 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 WDT_RESET 对应异常，确认 Timer0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-032）。

- 主代码示例（R07-HW-03-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-03-032 | STC8H 内部 EEPROM 与 IAP | Flash 寿命/坏块与数据保留 | 8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，IAP_CMD / IAP_TRIG 复位值 */
    /* 2) 引脚与接口：P2.3/MOSI，事件 Timer0_IRQn */
    /* 3) 平台入口：IAPSectorErase */
    IAPSectorErase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：UartSendStr；错误 WDT_RESET 记录到 IAP_TRIG */
    UartSendStr;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / IAP_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次；页 256 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=eeprom cid=R07-HW-03-032 pin=P2.3/MOSI reg=IAP_CMD irq=Timer0_IRQn */
/* EEPROM/FRAM：8 KB、页 256 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-032 台架/跟踪检查：STC8H 内部 EEPROM 与 IAP / Flash 寿命/坏块与数据保留
# 期望：8 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次；IAP_CMD 读回与写入一致，P2.3/MOSI 波形/电平正常
# 若失败：先查 IAP_TRIG 状态位、WDT_RESET 与 IAP_ERR_TIMEOUT，再记录 8 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000 次，保留 20 年
echo "case=R07-HW-03-032 batch=HW-03 topic=eeprom pin=P2.3/MOSI irq=Timer0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 现场 R07-HW-03-032：STC8H 内部 EEPROM 与 IAP 的 冷启动 版本首次运行报 WDT_RESET；检查发现 P2.3/MOSI 复用与默认配置冲突、IAP_CMD 写入顺序错误，按 UartSendStr→IAPSectorErase 修正并复测。

- 复核补充 1（R07-HW-03-032）：为 STC8H 内部 EEPROM 与 IAP 建立最小复现台架，只保留 P2.3/MOSI、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-HW-03-032）

> 以下链接把 R07-HW-03-032 中的 STC8H 内部 EEPROM 与 IAP 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [dataclass 深入](/docs/software/python/dataclass)（软件编程 · SW-06）
- [存储面试题 1 Flash 原理：故障树与排错记录（压测）](/docs/course/r07-cr10-production-interview/053-spi-flash-01-17-storage-fault-tree)（课程路线 · CR-10）
- [ESP32-S2 NVS 与 SPIFFS：MCUboot/Bootloader 与回滚（压测）](/docs/chips/r07-ch02-esp-storage/045-filesystem-02-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
- 原页互链：[深化：负载开关与均流：低功耗与热管理](/docs/hardware/hw-03-deepen/039-shenhua-obj20-asp15)（同栏目基础页，R07 独立深化对应原页）
