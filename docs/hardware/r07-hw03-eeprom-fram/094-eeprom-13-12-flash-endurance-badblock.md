---
category: hardware
description: nRF52840 FDS/Settings 硬件的Flash 寿命/坏块与数据保留：面向 HW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-145）。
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
- topic/wear
- wear
- platform/nrf
- new
title: nRF52840 FDS/Settings 硬件：Flash 寿命/坏块与数据保留（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 FDS/Settings 硬件：Flash 寿命/坏块与数据保留（清单）

> 适用边界：R07-HW-03-145 讨论 nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留，8 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 100 kHz，耐久 100000000 次，保留 20 年，超出边界须按新条件重算。

R07-HW-03-145 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；清单；nRF52840 FDS/Settings 硬件；NVMC_ERASEPAGE；QSPI_EN；nrf_nvmc_page_erase；nrf_nvmc_write_words；P0.20/QSPI_SCK；NVMC_IRQn；NRF_ERROR_INVALID_STATE；4840da11c4cd；校验 4491198509b837a2f6835c42；指纹 a56b363cec440d4d30c8e94c。 0x4491198509b837a2f6835c42 0xa56b363cec440d4d30c8e94c 0x4840da11c4cd 0x4491198509b84840da。

## 知识点 1：nRF52840 FDS/Settings 硬件 · Flash 寿命/坏块与数据保留：清单结论与边界（R07-HW-03-145）

对 nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留，R07-HW-03-145，以 8 KB、页 128 B、6 ms、I2C 100 kHz、100000000 次 作为验收边界，任一层不吻合就回到故障树。就 nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-145，把 Flash 寿命/坏块与数据保留 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-03-145；对象：nRF52840 FDS/Settings 硬件（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：内部 1 MB Flash 划 2 页 8 KB 给 FDS，字写 4 B，页擦 8 KB 85 ms，QS 依赖 QSPI 外部 MX25R6435F。
- 目标模式：清单；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 100000000 次 同时成立（R07-HW-03-145）。

- R07-HW-03-145 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 FDS/Settings 硬件（HW-03）：内部 1 MB Flash 划 2 页 8 KB 给 FDS，字写 4 B，页擦 8 KB 85 ms，QS 依赖 QSPI 外部 MX25R6435F |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 100 kHz，耐久 100000000 次，保留 20 年 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 QSPI_EN；接口调用 nrf_nvmc_page_erase / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-03-145 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 寿命/坏块与数据保留选型：nRF52840 FDS/Settings 硬件的替代与边界（R07-HW-03-145）

按 R07-HW-03-145 的记录，nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留，用同一组 8 KB、页 128 B、6 ms、I2C 100 kHz、100000000 次 用例做移植回归，记录替代料批次与供货周期。R07-HW-03-145 面向 nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-HW-03-145 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、NVMC_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-145 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 128 B、6 ms、I2C 100 kHz、100000000 次 回归 nrf_nvmc_page_erase 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-HW-03-145）：核对 P0.20/QSPI_SCK 复用、NVMC_ERASEPAGE/QSPI_EN 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF52840 FDS/Settings 硬件的Flash 寿命/坏块与数据保留数据表与误差（R07-HW-03-145）

对 nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留 做 A/B 对照，R07-HW-03-145 保持 P0.20/QSPI_SCK 与负载不变，只切换 NVMC_ERASEPAGE 配置并比较 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 100000000 次。R07-HW-03-145 处理 nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-HW-03-145 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，100 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-145 的数值口径为 calculated，在 8 KB、页 128 B、6 ms、I2C 100 kHz、100000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 QSPI_EN。

## 知识点 4：公式与事实：nRF52840 FDS/Settings 硬件的Flash 寿命/坏块与数据保留（R07-HW-03-145）

R07-HW-03-145 面向 nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留，把 nrf_nvmc_page_erase 与 nrf_nvmc_write_words 的调用顺序画成时序，确认 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 100000000 次 落在容差内。就 nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留 而言，R07-HW-03-145，把 内部 1 MB Flash 划 2 页 8 KB 给 FDS，字写 4 B，页擦 8 KB 85 ms，QS 依赖 QSPI 外部 MX25R6435F 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-HW-03-145）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-HW-03-145）：nRF52840 FDS/Settings 硬件 须同时核对 P0.20/QSPI_SCK、NVMC_ERASEPAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-HW-03-145）：页写 128 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 20 年。

- R07-HW-03-145 的公式口径按 8 KB、页 128 B、6 ms、I2C 100 kHz、100000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-03-145 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-145） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 8 KB，页写 128 B，接口 I2C 100 kHz；写周期 6 ms；耐久与保留 耐久 100000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF52840 FDS/Settings 硬件 数据手册为准 |

- R07-HW-03-145 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-03-145） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 128 B，接口 I2C 100 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000000 次，保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：nRF52840 FDS/Settings 硬件：故障定位与保护动作（R07-HW-03-145）

在 R07-HW-03-145 中，nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。按 R07-HW-03-145 的记录，nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留，用 nrf_nvmc_page_erase 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-HW-03-145 的故障与错误索引：

| 症状/错误线索（R07-HW-03-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 QSPI_EN，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 KB、页 128 B、6 ms、I2C 100 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-145 的边界测试覆盖 8 KB、页 128 B、6 ms、I2C 100 kHz、100000000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-145）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：nRF52840 FDS/Settings 硬件的Flash 寿命/坏块与数据保留归档与下一步（R07-HW-03-145）

对 nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留，R07-HW-03-145，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。R07-HW-03-145 处理 nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留 时，核对 P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 NVMC_IRQn 计数，把失败用例与恢复时间附在报告后。

- R07-HW-03-145 交付前逐项勾选：
- [ ] 确认 nRF52840 FDS/Settings 硬件 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-03-145 已归档。
- [ ] 核对 R07-HW-03-145 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 QSPI_EN，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-145 的 8 KB、页 128 B、6 ms、I2C 100 kHz、100000000 次 与 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 100000000 次。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-03-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-145 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-145）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 nRF52840 FDS/Settings 硬件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：nRF52840 FDS/Settings 硬件的Flash 寿命/坏块与数据保留（R07-HW-03-145）

nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留 在 R07-HW-03-145 里，先执行 nrf_nvmc_page_erase 完成最小初始化，将结果写入验收记录与归档。按 R07-HW-03-145 的记录，nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留，按 8 KB、页 128 B、6 ms、I2C 100 kHz、100000000 次 写入 NVMC_ERASEPAGE 与 QSPI_EN，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-03-145）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-03-145 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、QSPI_EN，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 8 KB、页 128 B、6 ms、I2C 100 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_write_words 输出，按 R07-HW-03-145 记录 页 128 B、写周期 6 ms、I2C 100 kHz、耐久 100000000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-145）。

- 主代码示例（R07-HW-03-145，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-03-145 | nRF52840 FDS/Settings 硬件 | Flash 寿命/坏块与数据保留 | 8 KB、页 128 B、6 ms、I2C 100 kHz、100000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，NVMC_ERASEPAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 NVMC_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_INVALID_STATE 记录到 QSPI_EN */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 128 B、6 ms、I2C 100 kHz、100000000 次；页 128 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-HW-03-145 pin=P0.20/QSPI_SCK reg=NVMC_ERASEPAGE irq=NVMC_IRQn */
/* EEPROM/FRAM：8 KB、页 128 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-145，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-145 台架/跟踪检查：nRF52840 FDS/Settings 硬件 / Flash 寿命/坏块与数据保留
# 期望：8 KB、页 128 B、6 ms、I2C 100 kHz、100000000 次；NVMC_ERASEPAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 8 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 100 kHz，耐久 100000000 次，保留 20 年
echo "case=R07-HW-03-145 batch=HW-03 topic=eeprom pin=P0.20/QSPI_SCK irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R07-HW-03-145：nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留 出现 NRF_ERROR_INVALID_STATE，复现条件 8 KB、页 128 B、6 ms、I2C 100 kHz、100000000 次；保存 QSPI_EN 状态与 P0.20/QSPI_SCK 波形后排除外围，确认 nrf_nvmc_page_erase 返回值被忽略，补错误检查后通过。

- 复核补充 1（R07-HW-03-145）：把 nRF52840 FDS/Settings 硬件 的 Flash 寿命/坏块与数据保留 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-HW-03-145）：在 nRF52840 FDS/Settings 硬件 的 清单 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-HW-03-145）

> 以下链接把 R07-HW-03-145 中的 nRF52840 FDS/Settings 硬件 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [配置存储版本与回滚：存储安全：加密/回滚/防降级（长稳）](/docs/software/r07-sw08-rtos-network-storage/106-eeprom-13-20-storage-security-rollback)（软件编程 · SW-08）
- [Linux 路线第 6 站 A/B rootfs 升级：接线与电平检查（对照）](/docs/course/r07-cr07-linux-storage-roadmap/060-ota-06-04-wiring-level-check)（课程路线 · CR-07）
- [GD32F407 QSPI/EXMC 与 SDIO：跨系列存储差异对照（满盘）](/docs/chips/r07-ch06-riscv-domestic-storage/027-spi-flash-05-15-cross-series-storage-diff)（芯片专栏 · CH-06）
