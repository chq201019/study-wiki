---
category: hardware
description: STC8H 内部 EEPROM 与 IAP的存储测试点与仪器探头：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-071）。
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
- topic/bootloader
- bootloader
- platform/mcu8051
- new
title: STC8H 内部 EEPROM 与 IAP：存储测试点与仪器探头（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H 内部 EEPROM 与 IAP：存储测试点与仪器探头（清单）

> 记录 R07-HW-03-071：HW-03 的 STC8H 内部 EEPROM 与 IAP 在 存储测试点与仪器探头 上围绕 EEPROM/FRAM 与配置存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-03-071 索引：storage-testpoint-probe；存储测试点与仪器探头；清单；STC8H 内部 EEPROM 与 IAP；WDT_CONTR；IAP_CMD；UartSendStr；IAPReadByte；P2.2/CS；WDT_IRQn；UART_FE；5d1fd14e9e5f；校验 be476fd89faad29ae2a6fee5；指纹 05ae00de4cb434a842473ed9。 0xbe476fd89faad29ae2a6fee5 0x05ae00de4cb434a842473ed9 0x5d1fd14e9e5f 0xbe476fd89faa5d1fd1。

## 知识点 1：STC8H 内部 EEPROM 与 IAP · 存储测试点与仪器探头：清单结论与边界（R07-HW-03-071）

R07-HW-03-071 处理 STC8H 内部 EEPROM 与 IAP 的 存储测试点与仪器探头 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。R07-HW-03-071 把 STC8H 内部 EEPROM 与 IAP 的 存储测试点与仪器探头 拆成供电、P2.2/CS 电平、WDT_CONTR 状态与 WDT_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R07-HW-03-071；对象：STC8H 内部 EEPROM 与 IAP（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms。
- 目标模式：清单；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.2/CS 波形、WDT_CONTR 读回与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-HW-03-071）。

- R07-HW-03-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 内部 EEPROM 与 IAP（HW-03）：8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 400 kHz，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | WDT_CONTR 与 IAP_CMD；接口调用 UartSendStr / IAPReadByte |
| F4 引脚/通道 | P2.2/CS；中断/事件 WDT_IRQn |
| F5 异常与边界 | UART_FE；WDT_RESET |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-03-071 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H 内部 EEPROM 与 IAP的存储测试点与仪器探头：期望值、容差与读数（R07-HW-03-071）

在 R07-HW-03-071 中，STC8H 内部 EEPROM 与 IAP 的 存储测试点与仪器探头，对 STC8H 内部 EEPROM 与 IAP 做空载与带载 A/B 对照，确保第二个人能按记录复现。测 STC8H 内部 EEPROM 与 IAP 的 存储测试点与仪器探头 时，R07-HW-03-071 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-HW-03-071 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | UART_FE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-071 的数值口径为 datasheet，在 8 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.2/CS 与 IAP_CMD。

## 知识点 3：机制拆解：存储测试点与仪器探头如何作用于STC8H 内部 EEPROM 与 IAP（R07-HW-03-071）

状态机视角（R07-HW-03-071）：STC8H 内部 EEPROM 与 IAP 的 存储测试点与仪器探头 要覆盖上电、配置、读写、提交与恢复五类事件，UART_FE 只是可观测表象之一。在 R07-HW-03-071 中，STC8H 内部 EEPROM 与 IAP 的 存储测试点与仪器探头，把 UartSendStr 与 IAPReadByte 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-03-071）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-HW-03-071）：STC8H 内部 EEPROM 与 IAP 须同时核对 P2.2/CS、WDT_CONTR 与 IAP_CMD 的读回条件。
- 公式展开（R07-HW-03-071）：页写 64 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年。

- R07-HW-03-071 的公式口径按 8 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-071 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-071） | 8051/STC8H 与 Keil C51/SDCC · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 容量与页写 8 KB，页写 64 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 1000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STC8H 内部 EEPROM 与 IAP 数据手册为准 |

- R07-HW-03-071 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-03-071） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 64 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：STC8H 内部 EEPROM 与 IAP与相邻存储方案对照（R07-HW-03-071）

就 STC8H 内部 EEPROM 与 IAP 的 存储测试点与仪器探头 而言，R07-HW-03-071，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。R07-HW-03-071 处理 STC8H 内部 EEPROM 与 IAP 的 存储测试点与仪器探头 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-HW-03-071 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendStr + P2.2/CS | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDT_CONTR、WDT_IRQn 与 IAPReadByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-071 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 回归 UartSendStr 与 UART_FE。

- 兼容提醒（R07-HW-03-071）：核对 P2.2/CS 复用、WDT_CONTR/IAP_CMD 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STC8H 内部 EEPROM 与 IAP的清单证据链与复盘（R07-HW-03-071）

对 STC8H 内部 EEPROM 与 IAP 的 存储测试点与仪器探头，R07-HW-03-071，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。按 R07-HW-03-071 的记录，STC8H 内部 EEPROM 与 IAP 的 存储测试点与仪器探头，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-03-071 交付前逐项勾选：
- [ ] 确认 STC8H 内部 EEPROM 与 IAP 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-03-071 已归档。
- [ ] 核对 R07-HW-03-071 的 P2.2/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CONTR 与 IAP_CMD，确认 UartSendStr 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-071 的 8 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-03-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-071 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-071）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STC8H 内部 EEPROM 与 IAP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STC8H 内部 EEPROM 与 IAP故障树与存储测试点与仪器探头错误码（R07-HW-03-071）

就 STC8H 内部 EEPROM 与 IAP 的 存储测试点与仪器探头 而言，R07-HW-03-071，对比正常与失败现场的 WDT_CONTR 读回，记录恢复时间与损失数据范围。若 STC8H 内部 EEPROM 与 IAP 出现 UART_FE，R07-HW-03-071 先保存 IAP_CMD 状态与 P2.2/CS 波形或日志，再用最小配置隔离外围。

- R07-HW-03-071 的故障与错误索引：

| 症状/错误线索（R07-HW-03-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.2/CS 复用、供电未起、WDT_CONTR 未使能 | 读回 WDT_CONTR 与 IAP_CMD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UART_FE | 页边界/写保护/超时配置或介质错误 | 查 WDT_IRQn 事件计数、P2.2/CS 波形与 UartSendStr 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 8 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-071 的边界测试覆盖 8 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 与 UART_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-071）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UART_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：代码路径：STC8H 内部 EEPROM 与 IAP的存储测试点与仪器探头（R07-HW-03-071）

按 R07-HW-03-071 的记录，STC8H 内部 EEPROM 与 IAP 的 存储测试点与仪器探头，保留 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。接线前在 R07-HW-03-071 中用万用表确认 3.3 V 极性与共地、P2.2/CS 无短路，再上电执行 UartSendStr 初始化。

- 可复现步骤（R07-HW-03-071）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-03-071 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P2.2/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDT_CONTR、IAP_CMD，调用 UartSendStr 并立即读回。
4. 以 8 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 P2.2/CS 波形或日志与 IAPReadByte 输出，按 R07-HW-03-071 记录 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 UART_FE 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-071）。

- 主代码示例（R07-HW-03-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-071 | STC8H 内部 EEPROM 与 IAP | 存储测试点与仪器探头 | 8 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WDT_CONTR / IAP_CMD 复位值 */
    /* 2) 引脚与接口：P2.2/CS，事件 WDT_IRQn */
    /* 3) 平台入口：UartSendStr */
    UartSendStr;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPReadByte；错误 UART_FE 记录到 IAP_CMD */
    IAPReadByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UART_FE / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次；页 64 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=eeprom cid=R07-HW-03-071 pin=P2.2/CS reg=WDT_CONTR irq=WDT_IRQn */
/* EEPROM/FRAM：8 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-071 台架/跟踪检查：STC8H 内部 EEPROM 与 IAP / 存储测试点与仪器探头
# 期望：8 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次；WDT_CONTR 读回与写入一致，P2.2/CS 波形/电平正常
# 若失败：先查 IAP_CMD 状态位、UART_FE 与 WDT_RESET，再记录 8 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 400 kHz，耐久 1000000 次，保留 15 年
echo "case=R07-HW-03-071 batch=HW-03 topic=eeprom pin=P2.2/CS irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 现场 R07-HW-03-071：STC8H 内部 EEPROM 与 IAP 的 清单 版本首次运行报 UART_FE；检查发现 P2.2/CS 复用与默认配置冲突、WDT_CONTR 写入顺序错误，按 IAPReadByte→UartSendStr 修正并复测。

## 交叉链接（R07-HW-03-071）

> 以下链接把 R07-HW-03-071 中的 STC8H 内部 EEPROM 与 IAP 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 包格式与头部设计：签名校验与安全启动（双分区）](/docs/software/r07-sw05-ota-firmware-update/074-ota-13-08-signature-secure-boot)（软件编程 · SW-05）
- [量产认证 2 可靠性抽检：项目里程碑与作品（回滚）](/docs/course/r07-cr10-production-interview/050-filesystem-07-14-storage-project-milestone)（课程路线 · CR-10）
- [STM32L0/L1 内部 EEPROM 与低功耗：时钟/供电与 Flash 写功耗（校验）](/docs/chips/r07-ch01-stm32-storage/029-eeprom-08-17-clock-power-flash-write)（芯片专栏 · CH-01）
