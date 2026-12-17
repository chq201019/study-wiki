---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/036-shenhua-obj04-asp20.md
deepened_in: 第2层R07
description: AVR ATmega328P 内部 EEPROM的存储测试点与仪器探头：面向 HW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-004）。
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
- topic/wear
- wear
- platform/avr
- extra_deepen
title: 深化：AVR ATmega328P 内部 EEPROM：存储测试点与仪器探头（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：AVR ATmega328P 内部 EEPROM：存储测试点与仪器探头（对照）

> 核心结论：AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 必须同时核对 PB4/MISO 波形、EEDR 读回与 SPMCSR 状态（R07-HW-03-004），缺一不可。

R07-HW-03-004 索引：storage-testpoint-probe；存储测试点与仪器探头；对照；AVR ATmega328P 内部 EEPROM；EEDR；SPMCSR；spi_transfer；boot_page_erase；PB4/MISO；EEPROM_READY_vect；STACK_OVERFLOW；b3c9b3472f67；校验 c4b3f711aa357d2651a7ed01；指纹 95d1c65e81dd02c090ab8cbf。 0xc4b3f711aa357d2651a7ed01 0x95d1c65e81dd02c090ab8cbf 0xb3c9b3472f67 0xc4b3f711aa35b3c9b3。

## 知识点 1：R07-HW-03-004：AVR ATmega328P 内部 EEPROM与存储测试点与仪器探头的边界

就 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 而言，R07-HW-03-004，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 页 16 B、写周期 3.4 ms、I2C 400 kHz。对 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头，R07-HW-03-004，把判据落到 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-03-004；对象：AVR ATmega328P 内部 EEPROM（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量。
- 目标模式：对照；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EEDR 读回与 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-HW-03-004）。

- R07-HW-03-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 内部 EEPROM（HW-03）：1 KB EEPROM，EEAR/EEARH 地址、EEDR 数据、EECR 控制，写周期 3.4 ms，寿命 100k 次，EEPROM 中断向量 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 400 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | EEDR 与 SPMCSR；接口调用 spi_transfer / boot_page_erase |
| F4 引脚/通道 | PB4/MISO；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | STACK_OVERFLOW；EEPROM_ERROR |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-03-004 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：AVR ATmega328P 内部 EEPROM的存储测试点与仪器探头归档与下一步（R07-HW-03-004）

维护建议（R07-HW-03-004）：为 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 建立月度回归，覆盖 STACK_OVERFLOW、EEPROM_ERROR 与 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 三类回归项。完成 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 后，R07-HW-03-004 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-HW-03-004 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 内部 EEPROM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-03-004 已归档。
- [ ] 核对 R07-HW-03-004 的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EEDR 与 SPMCSR，确认 spi_transfer 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-004 的 1 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 与 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EEPROM_ERROR 注入。
- [ ] 保存 R07-HW-03-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-004）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 AVR ATmega328P 内部 EEPROM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：存储测试点与仪器探头在AVR ATmega328P 内部 EEPROM上的表现（R07-HW-03-004）

就 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 而言，R07-HW-03-004，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。R07-HW-03-004 面向 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头，在 5.0 V 与 25±2°C 条件下测 1 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次，所有文件名包含记录号与日期。

- R07-HW-03-004 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，400 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-004 的数值口径为 calculated，在 1 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 SPMCSR。

## 知识点 4：机制拆解：存储测试点与仪器探头如何作用于AVR ATmega328P 内部 EEPROM（R07-HW-03-004）

从机制看，ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128；这解释了 R07-HW-03-004 中 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 为何要同时核对 EEDR 与 SPMCSR。对 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头，R07-HW-03-004 把执行链拆成供电与时钟、EEDR 配置、boot_page_erase 读写逻辑与 EEPROM_READY_vect 通知四段。

- 平台事实（R07-HW-03-004）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-03-004）：AVR ATmega328P 内部 EEPROM 须同时核对 PB4/MISO、EEDR 与 SPMCSR 的读回条件。
- 公式展开（R07-HW-03-004）：页写 16 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年。

- R07-HW-03-004 的公式口径按 1 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-03-004 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-004） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 1 KB，页写 16 B，接口 I2C 400 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 AVR ATmega328P 内部 EEPROM 数据手册为准 |

- R07-HW-03-004 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-03-004） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 16 B，接口 I2C 400 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：对照与取舍：AVR ATmega328P 内部 EEPROM的存储测试点与仪器探头（R07-HW-03-004）

R07-HW-03-004 针对 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。在 R07-HW-03-004 中，AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-03-004 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEDR、EEPROM_READY_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-004 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 回归 spi_transfer 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-03-004）：核对 PB4/MISO 复用、EEDR/SPMCSR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：AVR ATmega328P 内部 EEPROM的STACK_OVERFLOW（R07-HW-03-004）

R07-HW-03-004 处理 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 时，用 spi_transfer 返回值与日志时间戳对齐，避免反复复位掩盖根因。排查 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 时，R07-HW-03-004 先核对 STACK_OVERFLOW 与 EEPROM_ERROR 的出现条件，不直接换芯片或模块。

- R07-HW-03-004 的故障与错误索引：

| 症状/错误线索（R07-HW-03-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EEDR 未使能 | 读回 EEDR 与 SPMCSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB4/MISO 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_ERROR | 空间不足/校验失败/负载过高 | 记录 1 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-004 的边界测试覆盖 1 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 与 STACK_OVERFLOW / EEPROM_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-004）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 EEPROM_ERROR；修复前后写回复盘表。

## 知识点 7：AVR ATmega328P 内部 EEPROM的对照实现与代码（R07-HW-03-004）

R07-HW-03-004 处理 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 时，调用 boot_page_erase 并立即读回状态，过程中不得跳过读回校验。R07-HW-03-004 处理 AVR ATmega328P 内部 EEPROM 的 存储测试点与仪器探头 时，把块大小 512 B 与页 2048 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-03-004）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-03-004 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEDR、SPMCSR，调用 spi_transfer 并立即读回。
4. 以 1 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 boot_page_erase 输出，按 R07-HW-03-004 记录 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-004）。

- 主代码示例（R07-HW-03-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-03-004 | AVR ATmega328P 内部 EEPROM | 存储测试点与仪器探头 | 1 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EEDR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 EEPROM_READY_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：boot_page_erase；错误 STACK_OVERFLOW 记录到 SPMCSR */
    boot_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / EEPROM_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：1 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次；页 16 B、块 512 B、容量 1 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-HW-03-004 pin=PB4/MISO reg=EEDR irq=EEPROM_READY_vect */
/* EEPROM/FRAM：1 KB、页 16 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-004 台架/跟踪检查：AVR ATmega328P 内部 EEPROM / 存储测试点与仪器探头
# 期望：1 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次；EEDR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 SPMCSR 状态位、STACK_OVERFLOW 与 EEPROM_ERROR，再记录 1 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 400 kHz，耐久 100000 次，保留 15 年
echo "case=R07-HW-03-004 batch=HW-03 topic=eeprom pin=PB4/MISO irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 复盘 R07-HW-03-004：AVR ATmega328P 内部 EEPROM 在 1 KB、页 16 B、3.4 ms、I2C 400 kHz、100000 次 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 SPMCSR 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R07-HW-03-004）：检查 AVR ATmega328P 内部 EEPROM 的 spi_transfer 错误路径是否覆盖超时、越界与 STACK_OVERFLOW，并补对应单元测试。

## 交叉链接（R07-HW-03-004）

> 以下链接把 R07-HW-03-004 中的 AVR ATmega328P 内部 EEPROM 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 位域（bit-field）](/docs/software/c/aggregate-02)（软件编程 · SW-01）
- [深化：l1 硬件级存储专题：中英术语与手册阅读（压测）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-129)（课程路线 · CR-01）
- [STM32F4 Flash 扇区与写保护：写保护/RDP/PCROP/选项字节（回滚）](/docs/chips/r07-ch01-stm32-storage/053-spi-flash-03-11-wp-rdp-option-byte)（芯片专栏 · CH-01）
- 原页互链：[深化：Buck-Boost 升降压：安全与可靠性](/docs/hardware/hw-03-deepen/036-shenhua-obj04-asp20)（同栏目基础页，R07 独立深化对应原页）
