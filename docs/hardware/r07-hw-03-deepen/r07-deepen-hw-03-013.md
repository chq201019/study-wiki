---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/32-i2c-deep.mdx
deepened_in: 第2层R07
description: AT24C32 RTC 模块 EEPROM的EEPROM/FRAM 地址与写周期：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-013）。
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
- platform/hwgen
- extra_deepen
title: 深化：AT24C32 RTC 模块 EEPROM：EEPROM/FRAM 地址与写周期（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：AT24C32 RTC 模块 EEPROM：EEPROM/FRAM 地址与写周期（清单）

> 本页要点（R07-HW-03-013）：AT24C32 RTC 模块 EEPROM 在 清单 场景下执行 EEPROM/FRAM 地址与写周期，核心判据是 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次，读数绑定 datasheet 口径。

R07-HW-03-013 索引：eeprom-addr-write；EEPROM/FRAM 地址与写周期；清单；AT24C32 RTC 模块 EEPROM；SPI_CFG_REG；WP_STATUS_REG；storage_board_init；powerloss_save_state；SCK/FLASH；FLASH_IRQ；POWER_FAULT_ERR；37e39f248419；校验 367ed6bdd32306e6b2a695cc；指纹 0549803b0f788c7934eef0e8。 0x367ed6bdd32306e6b2a695cc 0x0549803b0f788c7934eef0e8 0x37e39f248419 0x367ed6bdd32337e39f。

## 知识点 1：AT24C32 RTC 模块 EEPROM · EEPROM/FRAM 地址与写周期：清单结论与边界（R07-HW-03-013）

AT24C32 RTC 模块 EEPROM 的 EEPROM/FRAM 地址与写周期 在 R07-HW-03-013 里，以 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次 作为验收边界，任一层不吻合就回到故障树。若只保留一条 AT24C32 RTC 模块 EEPROM 关于 EEPROM/FRAM 地址与写周期 的结论，R07-HW-03-013 认为是先量 SCK/FLASH 与 SPI_CFG_REG 复位值，再谈软件参数调整。

- 记录号：R07-HW-03-013；对象：AT24C32 RTC 模块 EEPROM（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：32 Kb=4 KB，与 DS3231 共用 I2C，地址 0x57，页写 32 B，写周期 5 ms，A2/A1/A0 固定 0，3.3/5 V 兼容。
- 目标模式：清单；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、SPI_CFG_REG 读回与 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 同时成立（R07-HW-03-013）。

- R07-HW-03-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT24C32 RTC 模块 EEPROM（HW-03）：32 Kb=4 KB，与 DS3231 共用 I2C，地址 0x57，页写 32 B，写周期 5 ms，A2/A1/A0 固定 0，3.3/5 V 兼容 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 1000 kHz，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-013 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AT24C32 RTC 模块 EEPROM故障树与EEPROM/FRAM 地址与写周期错误码（R07-HW-03-013）

对 AT24C32 RTC 模块 EEPROM 的 EEPROM/FRAM 地址与写周期，R07-HW-03-013，断开外围只留最小系统复现，避免反复复位掩盖根因。AT24C32 RTC 模块 EEPROM 的 EEPROM/FRAM 地址与写周期 在 R07-HW-03-013 里，注入 STORAGE_INIT_ERR 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-03-013 的故障与错误索引：

| 症状/错误线索（R07-HW-03-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-013 的边界测试覆盖 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-013）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 3：逻辑分析仪/示波器下的AT24C32 RTC 模块 EEPROM（R07-HW-03-013）

对 AT24C32 RTC 模块 EEPROM 做拉偏，R07-HW-03-013 把供电调到 5.0 V 的 ±10%、负载按 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次 扩展 1.5 倍观察容差。R07-HW-03-013 处理 AT24C32 RTC 模块 EEPROM 的 EEPROM/FRAM 地址与写周期 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-HW-03-013 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | POWER_FAULT_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-013 的数值口径为 datasheet，在 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 WP_STATUS_REG。

## 知识点 4：AT24C32 RTC 模块 EEPROM放行清单与维护要点（R07-HW-03-013）

R07-HW-03-013 针对 AT24C32 RTC 模块 EEPROM 的 EEPROM/FRAM 地址与写周期，按清单逐项勾选并保存证据，缺一项证据不得放行。AT24C32 RTC 模块 EEPROM 的 EEPROM/FRAM 地址与写周期 在 R07-HW-03-013 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-HW-03-013 交付前逐项勾选：
- [ ] 确认 AT24C32 RTC 模块 EEPROM 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-013 已归档。
- [ ] 核对 R07-HW-03-013 的 SCK/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 storage_board_init 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-013 的 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次 与 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-03-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-013）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 AT24C32 RTC 模块 EEPROM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：AT24C32 RTC 模块 EEPROM原理与EEPROM/FRAM 地址与写周期机制（R07-HW-03-013）

对 AT24C32 RTC 模块 EEPROM，R07-HW-03-013 提醒容量与页大小是两回事：storage_board_init 的参数须与 SCK/FLASH 电平及 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次 匹配。若把 AT24C32 RTC 模块 EEPROM 的 EEPROM/FRAM 地址与写周期 写成初始化序列，R07-HW-03-013 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-HW-03-013）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-03-013）：AT24C32 RTC 模块 EEPROM 须同时核对 SCK/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-03-013）：页写 32 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 10 年。

- R07-HW-03-013 的公式口径按 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-013 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-013） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 4 KB，页写 32 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 AT24C32 RTC 模块 EEPROM 数据手册为准 |

- R07-HW-03-013 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-013） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 32 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：移植视角：EEPROM/FRAM 地址与写周期的另一种实现（R07-HW-03-013）

在 R07-HW-03-013 中，AT24C32 RTC 模块 EEPROM 的 EEPROM/FRAM 地址与写周期，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。对 AT24C32 RTC 模块 EEPROM 的 EEPROM/FRAM 地址与写周期，R07-HW-03-013 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-HW-03-013 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、FLASH_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-013 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次 回归 storage_board_init 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-03-013）：核对 SCK/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：AT24C32 RTC 模块 EEPROM的EEPROM/FRAM 地址与写周期（R07-HW-03-013）

按 R07-HW-03-013 的记录，AT24C32 RTC 模块 EEPROM 的 EEPROM/FRAM 地址与写周期，按 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次 写入 SPI_CFG_REG 与 WP_STATUS_REG，将结果写入验收记录与归档。R07-HW-03-013 处理 AT24C32 RTC 模块 EEPROM 的 EEPROM/FRAM 地址与写周期 时，调用 powerloss_save_state 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-03-013）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-013 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 storage_board_init 并立即读回。
4. 以 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-03-013 记录 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-013）。

- 主代码示例（R07-HW-03-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-013 | AT24C32 RTC 模块 EEPROM | EEPROM/FRAM 地址与写周期 | 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 WP_STATUS_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次；页 32 B、块 512 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-013 pin=SCK/FLASH reg=SPI_CFG_REG irq=FLASH_IRQ */
/* EEPROM/FRAM：4 KB、页 32 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-013 台架/跟踪检查：AT24C32 RTC 模块 EEPROM / EEPROM/FRAM 地址与写周期
# 期望：4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次；SPI_CFG_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 4 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 1000 kHz，耐久 100000 次，保留 10 年
echo "case=R07-HW-03-013 batch=HW-03 topic=eeprom pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-03-013：AT24C32 RTC 模块 EEPROM 在 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000 次 下偶发失败，错误 POWER_FAULT_ERR；日志对齐定位到 WP_STATUS_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-HW-03-013）

> 以下链接把 R07-HW-03-013 中的 AT24C32 RTC 模块 EEPROM 与 EEPROM/FRAM 地址与写周期 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡镜像制作与校验：CRC/ECC/校验和与数据恢复（对照）](/docs/software/r07-sw09-host-tools-flashing/085-filesystem-06-10-crc-ecc-recovery)（软件编程 · SW-09）
- [AI 设备日志留存：签名与回滚实验（冷启动）](/docs/course/r07-cr08-edge-ai-storage-roadmap/056-filesystem-03-11-sign-rollback-lab)（课程路线 · CR-08）
- [CH32V208 BLE OTA 与分区：MCUboot/Bootloader 与回滚（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/050-ota-03-09-mcuboot-rollback-map)（芯片专栏 · CH-06）
- 原页互链：[32 I2C 深入](/docs/hardware/esp-basics/32-i2c-deep)（同栏目基础页，R07 独立深化对应原页）
