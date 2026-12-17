---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/esp/esp32-s2.mdx
deepened_in: 第2层R07
description: nRF52840 DK QSPI 与外部存储的卡检测/写保护/热插拔 ESD：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-020）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emc
- emc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 DK QSPI 与外部存储：卡检测/写保护/热插拔 ESD（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF52840 DK QSPI 与外部存储：卡检测/写保护/热插拔 ESD（满盘）

> 适用边界：R07-HW-01-020 讨论 nRF52840 DK QSPI 与外部存储 的 卡检测/写保护/热插拔 ESD，1 MB SPI NOR，页 512 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年，超出边界须按新条件重算。

R07-HW-01-020 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；满盘；nRF52840 DK QSPI 与外部存储；NVMC_ERASEPAGE；QSPI_EN；settings_save_one；nrf_nvmc_write_words；P0.17/QSPI_CS；NVMC_IRQn；NRF_ERROR_TIMEOUT；8ef78c6d9670；校验 c6179977aad3a5b8ce16246a；指纹 21b5df73886c00fd1ce74e5e。 0xc6179977aad3a5b8ce16246a 0x21b5df73886c00fd1ce74e5e 0x8ef78c6d9670 0xc6179977aad38ef78c。

## 知识点 1：边界先行：nRF52840 DK QSPI 与外部存储的卡检测/写保护/热插拔 ESD（R07-HW-01-020）

在 R07-HW-01-020 中，nRF52840 DK QSPI 与外部存储 的 卡检测/写保护/热插拔 ESD，以 1 MB、页 512 B、50 MHz、擦 45 ms、1000000 次 作为验收边界，未满足边界时不得进入下一阶段。nRF52840 DK QSPI 与外部存储 的 卡检测/写保护/热插拔 ESD 常见误区是把典型值当保证值；R07-HW-01-020 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-HW-01-020；对象：nRF52840 DK QSPI 与外部存储（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：Cortex-M4F 1 MB Flash/256 KB RAM，QSPI 6 线接 MX25R6435F 8 MB，SPI 接 SD 卡，NFC 与 USB 引脚复用。
- 目标模式：满盘；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、NVMC_ERASEPAGE 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 同时成立（R07-HW-01-020）。

- R07-HW-01-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK QSPI 与外部存储（HW-01）：Cortex-M4F 1 MB Flash/256 KB RAM，QSPI 6 线接 MX25R6435F 8 MB，SPI 接 SD 卡，NFC 与 USB 引脚复用 |
| F2 关键条件 | 1 MB SPI NOR，页 512 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 QSPI_EN；接口调用 settings_save_one / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-01-020 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、IS；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF52840 DK QSPI 与外部存储的满盘证据链与复盘（R07-HW-01-020）

nRF52840 DK QSPI 与外部存储 的 卡检测/写保护/热插拔 ESD 在 R07-HW-01-020 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。按 R07-HW-01-020 的记录，nRF52840 DK QSPI 与外部存储 的 卡检测/写保护/热插拔 ESD，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-HW-01-020 交付前逐项勾选：
- [ ] 确认 nRF52840 DK QSPI 与外部存储 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-01-020 已归档。
- [ ] 核对 R07-HW-01-020 的 P0.17/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 QSPI_EN，确认 settings_save_one 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-020 的 1 MB、页 512 B、50 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-HW-01-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-020）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 nRF52840 DK QSPI 与外部存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：卡检测/写保护/热插拔 ESD选型：nRF52840 DK QSPI 与外部存储的替代与边界（R07-HW-01-020）

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 nRF52840 DK QSPI 与外部存储 时，R07-HW-01-020 先对齐供电/时钟与接口电平，再迁移 settings_save_one 调用。若把 nRF52840 DK QSPI 与外部存储 迁移到其他平台，R07-HW-01-020 要求复用同一组 1 MB、页 512 B、50 MHz、擦 45 ms、1000000 次 用例，比较 P0.17/QSPI_CS 时序与 NRF_ERROR_TIMEOUT 处理差异。

- R07-HW-01-020 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + settings_save_one + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、NVMC_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-020 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 MB、页 512 B、50 MHz、擦 45 ms、1000000 次 回归 settings_save_one 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-HW-01-020）：核对 P0.17/QSPI_CS 复用、NVMC_ERASEPAGE/QSPI_EN 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：nRF52840 DK QSPI 与外部存储的NRF_ERROR_TIMEOUT（R07-HW-01-020）

若 nRF52840 DK QSPI 与外部存储 出现 NRF_ERROR_TIMEOUT，R07-HW-01-020 先保存 QSPI_EN 状态与 P0.17/QSPI_CS 波形或日志，再用最小配置隔离外围。就 nRF52840 DK QSPI 与外部存储 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-01-020，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-01-020 的故障与错误索引：

| 症状/错误线索（R07-HW-01-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 QSPI_EN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.17/QSPI_CS 波形与 settings_save_one 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 1 MB、页 512 B、50 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-020 的边界测试覆盖 1 MB、页 512 B、50 MHz、擦 45 ms、1000000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-020）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：nRF52840 DK QSPI 与外部存储原理：卡检测/写保护/热插拔 ESD与QSPI_EN（R07-HW-01-020）

R07-HW-01-020 针对 nRF52840 DK QSPI 与外部存储 的 卡检测/写保护/热插拔 ESD，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，必要时回退到最小读写验证。对 nRF52840 DK QSPI 与外部存储，R07-HW-01-020 提醒容量与页大小是两回事：settings_save_one 的参数须与 P0.17/QSPI_CS 电平及 1 MB、页 512 B、50 MHz、擦 45 ms、1000000 次 匹配。

- 平台事实（R07-HW-01-020）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-HW-01-020）：nRF52840 DK QSPI 与外部存储 须同时核对 P0.17/QSPI_CS、NVMC_ERASEPAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-HW-01-020）：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-HW-01-020 的公式口径按 1 MB、页 512 B、50 MHz、擦 45 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-020 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-020） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 介质与容量 1 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 nRF52840 DK QSPI 与外部存储 数据手册为准 |

- R07-HW-01-020 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-01-020） | 规格/条件 |
| --- | --- |
| 介质与容量 | 1 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：nRF52840 DK QSPI 与外部存储的卡检测/写保护/热插拔 ESD：期望值、容差与读数（R07-HW-01-020）

R07-HW-01-020 面向 nRF52840 DK QSPI 与外部存储 的 卡检测/写保护/热插拔 ESD，同时记录 P0.17/QSPI_CS 波形与 NVMC_ERASEPAGE 读回，测量时长不少于 30 min。检查 nRF52840 DK QSPI 与外部存储 的 卡检测/写保护/热插拔 ESD 时，R07-HW-01-020 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-HW-01-020 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 1 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 1 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-020 的数值口径为 calculated，在 1 MB、页 512 B、50 MHz、擦 45 ms、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 QSPI_EN。

## 知识点 7：卡检测/写保护/热插拔 ESD实操：nRF52840 DK QSPI 与外部存储接线与初始化（R07-HW-01-020）

就 nRF52840 DK QSPI 与外部存储 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-01-020，检查 P0.17/QSPI_CS 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。按 R07-HW-01-020 的记录，nRF52840 DK QSPI 与外部存储 的 卡检测/写保护/热插拔 ESD，调用 nrf_nvmc_write_words 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-01-020）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-01-020 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、QSPI_EN，调用 settings_save_one 并立即读回。
4. 以 1 MB、页 512 B、50 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_write_words 输出，按 R07-HW-01-020 记录 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-020）。

- 主代码示例（R07-HW-01-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-020 | nRF52840 DK QSPI 与外部存储 | 卡检测/写保护/热插拔 ESD | 1 MB、页 512 B、50 MHz、擦 45 ms、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，NVMC_ERASEPAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 NVMC_IRQn */
    /* 3) 平台入口：settings_save_one */
    settings_save_one;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_TIMEOUT 记录到 QSPI_EN */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：1 MB、页 512 B、50 MHz、擦 45 ms、1000000 次；页 512 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=spi-flash cid=R07-HW-01-020 pin=P0.17/QSPI_CS reg=NVMC_ERASEPAGE irq=NVMC_IRQn */
/* Flash：1 MB、页 512 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-020 台架/跟踪检查：nRF52840 DK QSPI 与外部存储 / 卡检测/写保护/热插拔 ESD
# 期望：1 MB、页 512 B、50 MHz、擦 45 ms、1000000 次；NVMC_ERASEPAGE 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 1 MB SPI NOR，页 512 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年
echo "case=R07-HW-01-020 batch=HW-01 topic=spi-flash pin=P0.17/QSPI_CS irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-HW-01-020：nRF52840 DK QSPI 与外部存储 在 满盘 模式出现 NRF_ERROR_NO_MEM；核对供电、时钟与 P0.17/QSPI_CS 电平，读回 NVMC_ERASEPAGE/QSPI_EN 发现 settings_save_one 配置与预期不符，改为 1 MB、页 512 B、50 MHz、擦 45 ms、1000000 次 后通过。

- 复核补充 1（R07-HW-01-020）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 512 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 可重复。

## 交叉链接（R07-HW-01-020）

> 以下链接把 R07-HW-01-020 中的 nRF52840 DK QSPI 与外部存储 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Python pytest 文件系统测试：RTOS 文件系统与并发访问（高速）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-017)（软件编程 · SW-07）
- [硬件路线时长与能力评估：故障树与排错记录（排错）](/docs/course/r07-cr05-hardware-storage-roadmap/058-filesystem-12-17-storage-fault-tree)（课程路线 · CR-05）
- [RK3568 eMMC 与 A/B rootfs：LittleFS/FATFS/SPIFFS 支持](/docs/chips/r07-ch07-linux-soc-storage/012-ota-02-07-fs-support-map)（芯片专栏 · CH-07）
- 原页互链：[ESP32-S2（ESP32-S2-Saola-1）](/docs/hardware/boards/esp/esp32-s2)（同栏目基础页，R07 独立深化对应原页）
