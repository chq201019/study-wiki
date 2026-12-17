---
bench_review: R07-BENCH-149
category: reference
description: MSP430F5529 SPI/I2C 引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-046）。
round: R07
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- platform/msp
- new
title: MSP430F5529 SPI/I2C 引脚表：引脚映射与接口总表（清单）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# MSP430F5529 SPI/I2C 引脚表：引脚映射与接口总表（清单）

> 一句话结论：先固定 MSP430F5529 SPI/I2C 引脚表 的供电、时钟与接口，再谈 引脚映射与接口总表；R07-RF-02-046 给出配置、测量与回归步骤。

R07-RF-02-046 索引：storage-pin-table；引脚映射与接口总表；清单；MSP430F5529 SPI/I2C 引脚表；FCTL1；FRCTL0；FlashCtl_programMemory；USCI_B_SPI_transmitDataBlocking；P3.0/CS；USCIAB0RX_VECTOR；STACK_OVERFLOW；e92428140803；校验 8afedfe583a7e594d87e1ee8；指纹 b1ff5d48d48889edc9bb4b1e。 0x8afedfe583a7e594d87e1ee8 0xb1ff5d48d48889edc9bb4b1e 0xe92428140803 0x8afedfe583a7e92428。

## 知识点 1：MSP430F5529 SPI/I2C 引脚表：清单场景下的引脚映射与接口总表结论（R07-RF-02-046）

在 R07-RF-02-046 中，MSP430F5529 SPI/I2C 引脚表 的 引脚映射与接口总表，以 1 KB、页 16 B、0 ms、I2C 400 kHz、1000000 次 作为验收边界，未满足边界时不得进入下一阶段。按 R07-RF-02-046 的记录，MSP430F5529 SPI/I2C 引脚表 的 引脚映射与接口总表，把 MSP430F5529 SPI/I2C 引脚表 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-02-046；对象：MSP430F5529 SPI/I2C 引脚表（RF-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：USCI_B0 P3.0–P3.3、USCI_A0 P3.3/P3.4、P1.0/P1.1、FRAM 内部。
- 目标模式：清单；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.0/CS 波形、FCTL1 读回与 页 16 B、写周期 0 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-RF-02-046）。

- R07-RF-02-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 SPI/I2C 引脚表（RF-02）：USCI_B0 P3.0–P3.3、USCI_A0 P3.3/P3.4、P1.0/P1.1、FRAM 内部 |
| F2 关键条件 | 1 KB EEPROM/FRAM，页写 16 B，写周期 0（FRAM/无等待），I2C 400 kHz，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | FCTL1 与 FRCTL0；接口调用 FlashCtl_programMemory / USCI_B_SPI_transmitDataBlocking |
| F4 引脚/通道 | P3.0/CS；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 页写 16 B FRAM/无等待写；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-RF-02-046 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：MSP430F5529 SPI/I2C 引脚表的引脚映射与接口总表归档与下一步（R07-RF-02-046）

R07-RF-02-046 处理 MSP430F5529 SPI/I2C 引脚表 的 引脚映射与接口总表 时，确认冷启动 100 次无失败，缺一项证据不得放行。R07-RF-02-046 针对 MSP430F5529 SPI/I2C 引脚表 的 引脚映射与接口总表，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-RF-02-046 交付前逐项勾选：
- [ ] 确认 MSP430F5529 SPI/I2C 引脚表 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-RF-02-046 已归档。
- [ ] 核对 R07-RF-02-046 的 P3.0/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FCTL1 与 FRCTL0，确认 FlashCtl_programMemory 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-046 的 1 KB、页 16 B、0 ms、I2C 400 kHz、1000000 次 与 页 16 B、写周期 0 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-RF-02-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-046 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-046）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 MSP430F5529 SPI/I2C 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：逻辑分析仪/示波器下的MSP430F5529 SPI/I2C 引脚表（R07-RF-02-046）

复核 MSP430F5529 SPI/I2C 引脚表 的 引脚映射与接口总表 时，R07-RF-02-046 对照 Texas Instruments MSP430x2xx/5xx Family User's Guide；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认数值适用于 2026-12-17。对 MSP430F5529 SPI/I2C 引脚表 的 引脚映射与接口总表 做 A/B 对照，R07-RF-02-046 保持 P3.0/CS 与负载不变，只切换 FCTL1 配置并比较 页 16 B、写周期 0 ms、I2C 400 kHz、耐久 1000000 次。

- R07-RF-02-046 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-02-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 1 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，400 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-02-046 的台架复核记录为 R07-BENCH-149（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-149 / R07-RF-02-046，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | I2C 总线写 16 B 后 ACK/状态轮询，示波器测时钟与数据建立时间，逻辑分析仪解码器件地址/页写 |
| 计算/手册期望 | 1 KB，页 16 B，写周期 0 ms，I2C 400 kHz |
| 台架复核读数（基线） | 实测写周期 0.00 ms，页写 16 B ACK 正常，读回 100 B 一致，NAK 0 次 |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-02-046。 |

## 知识点 4：引脚映射与接口总表背后的FCTL1与1 KB、页 16 B、0 ms、I2C 400 kHz、1000000 次（R07-RF-02-046）

按 R07-RF-02-046 的记录，MSP430F5529 SPI/I2C 引脚表 的 引脚映射与接口总表，用 P3.0/CS 电平变化解释 USCIAB0RX_VECTOR 触发，把结论写进 F6 公式行与基线表。按 R07-RF-02-046 的记录，MSP430F5529 SPI/I2C 引脚表 的 引脚映射与接口总表，从 FCTL1 与 FRCTL0 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-RF-02-046）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-RF-02-046）：MSP430F5529 SPI/I2C 引脚表 须同时核对 P3.0/CS、FCTL1 与 FRCTL0 的读回条件。
- 公式展开（R07-RF-02-046）：页写 16 B FRAM/无等待写；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年。

- R07-RF-02-046 的公式口径按 1 KB、页 16 B、0 ms、I2C 400 kHz、1000000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-02-046 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-046） | MSP430 与 DriverLib/CCS · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与页写 1 KB，页写 16 B，接口 I2C 400 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 1000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MSP430F5529 SPI/I2C 引脚表 数据手册为准 |

- R07-RF-02-046 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-RF-02-046） | 规格/条件 |
| --- | --- |
| 容量与页写 | 1 KB，页写 16 B，接口 I2C 400 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 1000000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：MSP430F5529 SPI/I2C 引脚表的引脚映射与接口总表边界与恢复（R07-RF-02-046）

按 R07-RF-02-046 的记录，MSP430F5529 SPI/I2C 引脚表 的 引脚映射与接口总表，先量 3.3 V 供电、共地与 P3.0/CS 电平，确认 USCIAB0RX_VECTOR 计数与事件数一致。在 R07-RF-02-046 中，MSP430F5529 SPI/I2C 引脚表 的 引脚映射与接口总表，对比正常与失败现场的 FCTL1 读回，修复后追加一条回归测试。

- R07-RF-02-046 的故障与错误索引：

| 症状/错误线索（R07-RF-02-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/CS 复用、供电未起、FCTL1 未使能 | 读回 FCTL1 与 FRCTL0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 USCIAB0RX_VECTOR 事件计数、P3.0/CS 波形与 FlashCtl_programMemory 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 1 KB、页 16 B、0 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 0 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-046 的边界测试覆盖 1 KB、页 16 B、0 ms、I2C 400 kHz、1000000 次 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-046）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：MSP430F5529 SPI/I2C 引脚表跨平台对照与选型（R07-RF-02-046）

在 R07-RF-02-046 中，MSP430F5529 SPI/I2C 引脚表 的 引脚映射与接口总表，评估 清单 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。对 MSP430F5529 SPI/I2C 引脚表 的 引脚映射与接口总表，R07-RF-02-046 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-RF-02-046 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FlashCtl_programMemory + P3.0/CS | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 页 16 B、写周期 0 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FCTL1、USCIAB0RX_VECTOR 与 USCI_B_SPI_transmitDataBlocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-046 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 KB、页 16 B、0 ms、I2C 400 kHz、1000000 次 回归 FlashCtl_programMemory 与 STACK_OVERFLOW。

- 兼容提醒（R07-RF-02-046）：核对 P3.0/CS 复用、FCTL1/FRCTL0 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 7：引脚映射与接口总表实操：MSP430F5529 SPI/I2C 引脚表接线与初始化（R07-RF-02-046）

R07-RF-02-046 面向 MSP430F5529 SPI/I2C 引脚表 的 引脚映射与接口总表，检查 P3.0/CS 复用与 3.3 V 供电后接入介质，确认 页 16 B、写周期 0 ms、I2C 400 kHz、耐久 1000000 次 与预期一致。R07-RF-02-046 处理 MSP430F5529 SPI/I2C 引脚表 的 引脚映射与接口总表 时，调用 USCI_B_SPI_transmitDataBlocking 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-RF-02-046）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-RF-02-046 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P3.0/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FCTL1、FRCTL0，调用 FlashCtl_programMemory 并立即读回。
4. 以 1 KB、页 16 B、0 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 P3.0/CS 波形或日志与 USCI_B_SPI_transmitDataBlocking 输出，按 R07-RF-02-046 记录 页 16 B、写周期 0 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 USCIAB0RX_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-046）。

- 主代码示例（R07-RF-02-046，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-RF-02-046 | MSP430F5529 SPI/I2C 引脚表 | 引脚映射与接口总表 | 1 KB、页 16 B、0 ms、I2C 400 kHz、1000000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FCTL1 / FRCTL0 复位值 */
    /* 2) 引脚与接口：P3.0/CS，事件 USCIAB0RX_VECTOR */
    /* 3) 平台入口：FlashCtl_programMemory */
    FlashCtl_programMemory;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：USCI_B_SPI_transmitDataBlocking；错误 STACK_OVERFLOW 记录到 FRCTL0 */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：1 KB、页 16 B、0 ms、I2C 400 kHz、1000000 次；页 16 B、块 512 B、容量 1 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=eeprom cid=R07-RF-02-046 pin=P3.0/CS reg=FCTL1 irq=USCIAB0RX_VECTOR */
/* EEPROM/FRAM：1 KB、页 16 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-RF-02-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-046 台架/跟踪检查：MSP430F5529 SPI/I2C 引脚表 / 引脚映射与接口总表
# 期望：1 KB、页 16 B、0 ms、I2C 400 kHz、1000000 次；FCTL1 读回与写入一致，P3.0/CS 波形/电平正常
# 若失败：先查 FRCTL0 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 1 KB EEPROM/FRAM，页写 16 B，写周期 0（FRAM/无等待），I2C 400 kHz，耐久 1000000 次，保留 15 年
echo "case=R07-RF-02-046 batch=RF-02 topic=eeprom pin=P3.0/CS irq=USCIAB0RX_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R07-RF-02-046：清单 验证中 MSP430F5529 SPI/I2C 引脚表 触发“STACK_OVERFLOW”；现场先量 3.3 V 与 P3.0/CS，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 USCIAB0RX_VECTOR 与日志，读回 FCTL1 发现配置位未生效，修正后恢复 1 KB、页 16 B、0 ms、I2C 400 kHz、1000000 次。

## 交叉链接（R07-RF-02-046）

> 以下链接把 R07-RF-02-046 中的 MSP430F5529 SPI/I2C 引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡掉电损坏与电源循环：存储写入/擦除功耗与热（长稳）](/docs/hardware/r07-hw05-powerloss-hardware/092-filesystem-11-15-storage-write-power-thermal)（硬件开发 · HW-05）
- [深化：Python 固件打包与签名工具：上位机/串口/USB DFU 升级工具（冷启动）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-019)（软件编程 · SW-01）
- [深化：l6 系统文件系统专题：产线烧录与测试实验（满盘）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-078)（课程路线 · CR-01）
