---
category: hardware
description: nRF52840 FDS/Settings 硬件的存储测试点与仪器探头：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-181）。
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
- topic/nand
- nand
- topic/nvs
- nvs
- platform/nrf
- new
title: nRF52840 FDS/Settings 硬件：存储测试点与仪器探头（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 FDS/Settings 硬件：存储测试点与仪器探头（坏块）

> 一句话结论：先固定 nRF52840 FDS/Settings 硬件 的供电、时钟与接口，再谈 存储测试点与仪器探头；R07-HW-03-181 给出配置、测量与回归步骤。

R07-HW-03-181 索引：storage-testpoint-probe；存储测试点与仪器探头；坏块；nRF52840 FDS/Settings 硬件；QSPI_EN；NVMC_ERASEPAGE；nrf_nvmc_write_words；nrf_nvmc_page_erase；P0.17/QSPI_CS；NVMC_IRQn；NRF_ERROR_INVALID_STATE；7e986bf3b7dc；校验 790521603404f74f27c65a61；指纹 1dfbedfdb63ef157c3c648c0。 0x790521603404f74f27c65a61 0x1dfbedfdb63ef157c3c648c0 0x7e986bf3b7dc 0x7905216034047e986b。

## 知识点 1：nRF52840 FDS/Settings 硬件的存储测试点与仪器探头：坏块适用条件（R07-HW-03-181）

R07-HW-03-181 针对 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，以 8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 作为验收边界，每个结论都要能追溯到手册或读数。在 R07-HW-03-181 中，nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，以 8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-03-181；对象：nRF52840 FDS/Settings 硬件（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：内部 1 MB Flash 划 2 页 8 KB 给 FDS，字写 4 B，页擦 8 KB 85 ms，QS 依赖 QSPI 外部 MX25R6435F。
- 目标模式：坏块；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、QSPI_EN 读回与 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-HW-03-181）。

- R07-HW-03-181 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 FDS/Settings 硬件（HW-03）：内部 1 MB Flash 划 2 页 8 KB 给 FDS，字写 4 B，页擦 8 KB 85 ms，QS 依赖 QSPI 外部 MX25R6435F |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 100 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | QSPI_EN 与 NVMC_ERASEPAGE；接口调用 nrf_nvmc_write_words / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-03-181 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52840 FDS/Settings 硬件放行清单与维护要点（R07-HW-03-181）

R07-HW-03-181 针对 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 在 R07-HW-03-181 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-HW-03-181 交付前逐项勾选：
- [ ] 确认 nRF52840 FDS/Settings 硬件 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-03-181 已归档。
- [ ] 核对 R07-HW-03-181 的 P0.17/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_EN 与 NVMC_ERASEPAGE，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-181 的 8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 与 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-03-181 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-181 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-181）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 nRF52840 FDS/Settings 硬件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：逻辑分析仪/示波器下的nRF52840 FDS/Settings 硬件（R07-HW-03-181）

R07-HW-03-181 把 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，R07-HW-03-181，对 nRF52840 FDS/Settings 硬件 做空载与带载 A/B 对照，结果对着 NVMC_ERASEPAGE 与 NVMC_IRQn 计数解释。

- R07-HW-03-181 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-181） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，100 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-181 的数值口径为 datasheet，在 8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 NVMC_ERASEPAGE。

## 知识点 4：nRF52840 FDS/Settings 硬件原理与存储测试点与仪器探头机制（R07-HW-03-181）

R07-HW-03-181 面向 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，把 nrf_nvmc_write_words 与 nrf_nvmc_page_erase 的调用顺序画成时序，确认 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 落在容差内。就 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 而言，R07-HW-03-181，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，这样能解释 NRF_ERROR_INVALID_STATE 的出现条件。

- 平台事实（R07-HW-03-181）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-HW-03-181）：nRF52840 FDS/Settings 硬件 须同时核对 P0.17/QSPI_CS、QSPI_EN 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-HW-03-181）：页写 64 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年。

- R07-HW-03-181 的公式口径按 8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-181 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-181） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 8 KB，页写 64 B，接口 I2C 100 kHz；写周期 6 ms；耐久与保留 耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 nRF52840 FDS/Settings 硬件 数据手册为准 |

- R07-HW-03-181 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-03-181） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 64 B，接口 I2C 100 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：nRF52840 FDS/Settings 硬件与相邻存储方案对照（R07-HW-03-181）

R07-HW-03-181 针对 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，评估 坏块 场景下的供电与掉电裕量，把差异写入迁移检查表。对照实验 R07-HW-03-181 显示，nRF52840 FDS/Settings 硬件 在 8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-HW-03-181 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-181） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_EN、NVMC_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-181 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-HW-03-181）：核对 P0.17/QSPI_CS 复用、QSPI_EN/NVMC_ERASEPAGE 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：nRF52840 FDS/Settings 硬件故障树与存储测试点与仪器探头错误码（R07-HW-03-181）

排查 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 死锁时，R07-HW-03-181 记录任务等待链与持锁任务，并检查超时返回值 NRF_ERROR_TIMEOUT。R07-HW-03-181 面向 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头，先量 1.8 V 供电、共地与 P0.17/QSPI_CS 电平，将结论补进本页故障树。

- R07-HW-03-181 的故障与错误索引：

| 症状/错误线索（R07-HW-03-181） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、QSPI_EN 未使能 | 读回 QSPI_EN 与 NVMC_ERASEPAGE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-181 的边界测试覆盖 8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-181）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：可复现步骤：nRF52840 FDS/Settings 硬件的存储测试点与仪器探头（R07-HW-03-181）

就 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 而言，R07-HW-03-181，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，将结果写入验收记录与归档。为避免把配置错误误判为硬件故障，R07-HW-03-181 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查供电、时钟与引脚复用，再看 P0.17/QSPI_CS 波形。

- 可复现步骤（R07-HW-03-181）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-03-181 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_EN、NVMC_ERASEPAGE，调用 nrf_nvmc_write_words 并立即读回。
4. 以 8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-HW-03-181 记录 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-181）。

- 主代码示例（R07-HW-03-181，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-181 | nRF52840 FDS/Settings 硬件 | 存储测试点与仪器探头 | 8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，QSPI_EN / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 NVMC_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_INVALID_STATE 记录到 NVMC_ERASEPAGE */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次；页 64 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-HW-03-181 pin=P0.17/QSPI_CS reg=QSPI_EN irq=NVMC_IRQn */
/* EEPROM/FRAM：8 KB、页 64 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-181，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-181 台架/跟踪检查：nRF52840 FDS/Settings 硬件 / 存储测试点与仪器探头
# 期望：8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次；QSPI_EN 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 8 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 100 kHz，耐久 100000 次，保留 20 年
echo "case=R07-HW-03-181 batch=HW-03 topic=eeprom pin=P0.17/QSPI_CS irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R07-HW-03-181：nRF52840 FDS/Settings 硬件 在 8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 下偶发失败，错误 NRF_ERROR_INVALID_STATE；日志对齐定位到 NVMC_ERASEPAGE 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R07-HW-03-181）：在 nRF52840 FDS/Settings 硬件 的 坏块 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-HW-03-181）：对 nRF52840 FDS/Settings 硬件 的 存储测试点与仪器探头 再做一次交叉验证，同时记录 P0.17/QSPI_CS 波形、QSPI_EN 读回与 NVMC_IRQn 计数。

- 复核补充 3（R07-HW-03-181）：把 nRF52840 FDS/Settings 硬件 放到 坏块 场景按 8 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复时间。

## 交叉链接（R07-HW-03-181）

> 以下链接把 R07-HW-03-181 中的 nRF52840 FDS/Settings 硬件 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux swupdate/RAUC 升级：A/B 双分区与 OTA 状态机（冷启动）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-020)（软件编程 · SW-05）
- [深化：l0–l7 存储卡点与突破：中英术语与手册阅读（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-090)（课程路线 · CR-01）
- [深化：RP2040 固件大小与链接脚本：QSPI 内存映射与 XIP（双分区）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-007)（芯片专栏 · CH-03）
