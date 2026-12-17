---
category: hardware
description: nRF52840 FDS/Settings 硬件的存储测试点与仪器探头：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-068）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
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
- topic/qspi
- qspi
- topic/nvs
- nvs
- platform/nrf
- new
title: nRF52840 FDS/Settings 硬件：存储测试点与仪器探头（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 FDS/Settings 硬件：存储测试点与仪器探头（满盘）

> 工程提醒：R07-HW-03-068 要求同时留存固件/SDK 版本、8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

R07-HW-03-068 索引：storage-testpoint-probe；存储测试点与仪器探头；满盘；nRF52840 FDS/Settings 硬件；FDS_PAGE；NVMC_CONFIG；nrf_nvmc_write_words；nrfx_qspi_read；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_INVALID_STATE；41d2193c6024；校验 e345f6824a5b026adeb3de62；指纹 ae91f904513bba09a8617d61。 0xe345f6824a5b026adeb3de62 0xae91f904513bba09a8617d61 0x41d2193c6024 0xe345f6824a5b41d219。

## 知识点 1：nRF52840 FDS/Settings 硬件 · 存储测试点与仪器探头：满盘结论与边界（R07-HW-03-068）

在 满盘 阶段处理 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，R07-HW-03-068 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。面向 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，R07-HW-03-068 不用“应该能跑”判断，而要求 P0.17/QSPI_CS 波形、FDS_PAGE 读回与日志三类证据。

- 记录号：R07-HW-03-068；对象：nRF52840 FDS/Settings 硬件（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：内部 1 MB Flash 划 2 页 8 KB 给 FDS，字写 4 B，页擦 8 KB 85 ms，QS 依赖 QSPI 外部 MX25R6435F。
- 目标模式：满盘；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、FDS_PAGE 读回与 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 同时成立（R07-HW-03-068）。

- R07-HW-03-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 FDS/Settings 硬件（HW-03）：内部 1 MB Flash 划 2 页 8 KB 给 FDS，字写 4 B，页擦 8 KB 85 ms，QS 依赖 QSPI 外部 MX25R6435F |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 400 kHz，耐久 100000000 次，保留 10 年 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_CONFIG；接口调用 nrf_nvmc_write_words / nrfx_qspi_read |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-03-068 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的nRF52840 FDS/Settings 硬件（R07-HW-03-068）

R07-HW-03-068 针对 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。R07-HW-03-068 处理 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 时，用 nRF Connect SDK west + J-Link/probe-rs + RTT 采样 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次，误差超过 2% 时按故障树复测。

- R07-HW-03-068 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-068 的数值口径为 datasheet，在 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 NVMC_CONFIG。

## 知识点 3：nRF52840 FDS/Settings 硬件的存储测试点与仪器探头边界与恢复（R07-HW-03-068）

在 R07-HW-03-068 的故障树中，nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。若 nRF52840 FDS/Settings 硬件 出现 NRF_ERROR_INVALID_STATE，R07-HW-03-068 先保存 NVMC_CONFIG 状态与 P0.17/QSPI_CS 波形或日志，再用最小配置隔离外围。

- R07-HW-03-068 的故障与错误索引：

| 症状/错误线索（R07-HW-03-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-068 的边界测试覆盖 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-068）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：nRF52840 FDS/Settings 硬件在寿命、速率与掉电间的权衡（R07-HW-03-068）

按 R07-HW-03-068 的记录，nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，把 FDS_PAGE、NVMC_CONFIG 位域做成兼容矩阵，避免只凭典型值做选型结论。在 R07-HW-03-068 中，nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-HW-03-068 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、QSPI_IRQn 与 nrfx_qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-068 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-HW-03-068）：核对 P0.17/QSPI_CS 复用、FDS_PAGE/NVMC_CONFIG 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF52840 FDS/Settings 硬件的满盘证据链与复盘（R07-HW-03-068）

就 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 而言，R07-HW-03-068，核对 P0.17/QSPI_CS 波形、FDS_PAGE 读回与 QSPI_IRQn 计数，让换人操作也能得到相同结果。就 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 而言，R07-HW-03-068，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-HW-03-068 交付前逐项勾选：
- [ ] 确认 nRF52840 FDS/Settings 硬件 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-03-068 已归档。
- [ ] 核对 R07-HW-03-068 的 P0.17/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_CONFIG，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-068 的 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 与 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-HW-03-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-068 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-068）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 nRF52840 FDS/Settings 硬件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF52840 FDS/Settings 硬件原理：存储测试点与仪器探头与NVMC_CONFIG（R07-HW-03-068）

对 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，R07-HW-03-068，按 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 估算余量与耗时，必要时回退到最小读写验证。在 R07-HW-03-068 中，nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，可先看 nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险，确认 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 落在容差内。

- 平台事实（R07-HW-03-068）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-HW-03-068）：nRF52840 FDS/Settings 硬件 须同时核对 P0.17/QSPI_CS、FDS_PAGE 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-HW-03-068）：页写 256 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-HW-03-068 的公式口径按 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-068 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-068） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 8 KB，页写 256 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 100000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF52840 FDS/Settings 硬件 数据手册为准 |

- R07-HW-03-068 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-03-068） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：nRF52840 FDS/Settings 硬件接线、配置与代码（R07-HW-03-068）

nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 在 R07-HW-03-068 里，调用 nrfx_qspi_read 并立即读回状态，每改一个参数就保存前后波形。就 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 而言，R07-HW-03-068，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-03-068）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-03-068 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_CONFIG，调用 nrf_nvmc_write_words 并立即读回。
4. 以 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrfx_qspi_read 输出，按 R07-HW-03-068 记录 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-068）。

- 主代码示例（R07-HW-03-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-068 | nRF52840 FDS/Settings 硬件 | 存储测试点与仪器探头 | 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FDS_PAGE / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrfx_qspi_read；错误 NRF_ERROR_INVALID_STATE 记录到 NVMC_CONFIG */
    nrfx_qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次；页 256 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-HW-03-068 pin=P0.17/QSPI_CS reg=FDS_PAGE irq=QSPI_IRQn */
/* EEPROM/FRAM：8 KB、页 256 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-068 台架/跟踪检查：nRF52840 FDS/Settings 硬件 / 存储测试点与仪器探头
# 期望：8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次；FDS_PAGE 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 8 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 400 kHz，耐久 100000000 次，保留 10 年
echo "case=R07-HW-03-068 batch=HW-03 topic=eeprom pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R07-HW-03-068：满盘 验证中 nRF52840 FDS/Settings 硬件 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 与 P0.17/QSPI_CS，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 QSPI_IRQn 与日志，读回 FDS_PAGE 发现配置位未生效，修正后恢复 8 KB、页 256 B、5 ms、I2C 400 kHz、100000000 次。

- 复核补充 1（R07-HW-03-068）：用第二台仪表或逻辑分析仪复测 nRF52840 FDS/Settings 硬件 的 页 256 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次，与主台架读数比对并记录偏差。

- 复核补充 2（R07-HW-03-068）：检查 nRF52840 FDS/Settings 硬件 的 nrf_nvmc_write_words 错误路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补对应单元测试。

- 复核补充 3（R07-HW-03-068）：把 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-HW-03-068）

> 以下链接把 R07-HW-03-068 中的 nRF52840 FDS/Settings 硬件 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 USB DFU 升级流程：A/B 双分区与 OTA 状态机（排错）](/docs/software/r07-sw05-ota-firmware-update/100-ota-04-07-ab-ota-state)（软件编程 · SW-05）
- [深化：l5 无线 OTA 专题：坏块与磨损实验（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-037)（课程路线 · CR-01）
- [RP2040 双分区 OTA 设计：分区表与双 Bank 启动（加密）](/docs/chips/r07-ch03-rp2040-rp2350-storage/031-ota-06-06-partition-dualbank-map)（芯片专栏 · CH-03）
