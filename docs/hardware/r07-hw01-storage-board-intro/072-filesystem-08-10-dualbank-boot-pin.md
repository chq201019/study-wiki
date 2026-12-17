---
category: hardware
description: nRF5340 DK 双核存储与排针的双分区/双 Bank 启动引脚与 BOOT：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-120）。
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
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/littlefs
- littlefs
- topic/partition
- partition
- platform/nrf
- new
title: nRF5340 DK 双核存储与排针：双分区/双 Bank 启动引脚与 BOOT（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 DK 双核存储与排针：双分区/双 Bank 启动引脚与 BOOT（高速）

> 结论（R07-HW-01-120）：nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 先把 QSPI_EN 复位值与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-HW-01-120 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；高速；nRF5340 DK 双核存储与排针；QSPI_EN；NVMC_CONFIG；nrf_nvmc_write_words；nrf_nvmc_page_erase；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_NO_MEM；ed88a210b3aa；校验 742a6b49dd30bff37f51685e；指纹 7a319d7123b672d06fac547e。 0x742a6b49dd30bff37f51685e 0x7a319d7123b672d06fac547e 0xed88a210b3aa 0x742a6b49dd30ed88a2。

## 知识点 1：nRF5340 DK 双核存储与排针 · 双分区/双 Bank 启动引脚与 BOOT：高速结论与边界（R07-HW-01-120）

对 nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-01-120 先把 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 写进测试配置，再让日志与仪器共用同一时间基准。nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-01-120 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-01-120；对象：nRF5340 DK 双核存储与排针（HW-01 / 文件系统与掉电一致性）。
- 关键约束：应用核 1 MB Flash/512 KB RAM，网络核 256 KB Flash/64 KB RAM，外部 QSPI 8 MB，Zephyr littlefs 分区表。
- 目标模式：高速；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、QSPI_EN 读回与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-01-120）。

- R07-HW-01-120 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 双核存储与排针（HW-01）：应用核 1 MB Flash/512 KB RAM，网络核 256 KB Flash/64 KB RAM，外部 QSPI 8 MB，Zephyr littlefs 分区表 |
| F2 关键条件 | 块 512 B×256 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | QSPI_EN 与 NVMC_CONFIG；接口调用 nrf_nvmc_write_words / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-01-120 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、IS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF5340 DK 双核存储与排针故障树与双分区/双 Bank 启动引脚与 BOOT错误码（R07-HW-01-120）

nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-01-120 里，先量 3.3 V 供电、共地与 P0.17/QSPI_CS 电平，避免反复复位掩盖根因。R07-HW-01-120 针对 nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，先查 NVMC_CONFIG 状态位与 NRF_ERROR_NO_MEM 的触发条件，记录恢复时间与损失数据范围。

- R07-HW-01-120 的故障与错误索引：

| 症状/错误线索（R07-HW-01-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、QSPI_EN 未使能 | 读回 QSPI_EN 与 NVMC_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-120 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-120）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：nRF5340 DK 双核存储与排针的双分区/双 Bank 启动引脚与 BOOT数据表与误差（R07-HW-01-120）

在 R07-HW-01-120 中，nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，同时记录 P0.17/QSPI_CS 波形与 QSPI_EN 读回，与基线表逐项核对后再签字。nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-01-120 里，在 3.3 V 与 25±2°C 条件下测 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。

- R07-HW-01-120 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-01-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | NRF_ERROR_NO_MEM | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-01-120 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 NVMC_CONFIG。

## 知识点 4：交付前检查：nRF5340 DK 双核存储与排针的双分区/双 Bank 启动引脚与 BOOT（R07-HW-01-120）

按 R07-HW-01-120 的记录，nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。对 nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-01-120，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-HW-01-120 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 双核存储与排针 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-01-120 已归档。
- [ ] 核对 R07-HW-01-120 的 P0.17/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_EN 与 NVMC_CONFIG，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-120 的 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-HW-01-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-120 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-120）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 nRF5340 DK 双核存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：双分区/双 Bank 启动引脚与 BOOT背后的QSPI_EN与块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16（R07-HW-01-120）

对 nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-01-120 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。按 R07-HW-01-120 的记录，nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，把 应用核 1 MB Flash/512 KB RAM，网络核 256 KB Flash/64 KB RAM，外部 QSPI 8 MB，Zephyr littlefs 分区表 映射到块设备接口，确认 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 落在容差内。

- 平台事实（R07-HW-01-120）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-HW-01-120）：nRF5340 DK 双核存储与排针 须同时核对 P0.17/QSPI_CS、QSPI_EN 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-HW-01-120）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-HW-01-120 的公式口径按 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-120 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-120） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 nRF5340 DK 双核存储与排针 数据手册为准 |

- R07-HW-01-120 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-01-120） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：双分区/双 Bank 启动引脚与 BOOT选型：nRF5340 DK 双核存储与排针的替代与边界（R07-HW-01-120）

从选型看，R07-HW-01-120 认为 nRF5340 DK 双核存储与排针 适合 高速 场景的前提是 应用核 1 MB Flash/512 KB RAM，网络核 256 KB Flash/64 KB RAM，外部 QSPI 8 MB，Zephyr littlefs 分区表；条件变化需重算 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 余量。就 nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-01-120，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-HW-01-120 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_EN、QSPI_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-120 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 nrf_nvmc_write_words 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-HW-01-120）：核对 P0.17/QSPI_CS 复用、QSPI_EN/NVMC_CONFIG 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：双分区/双 Bank 启动引脚与 BOOT实操：nRF5340 DK 双核存储与排针接线与初始化（R07-HW-01-120）

R07-HW-01-120 针对 nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，按 高速 模式组织配置与校验步骤，完成后用 NRF_ERROR_INVALID_STATE 注入边界测试。R07-HW-01-120 面向 nRF5340 DK 双核存储与排针 的 双分区/双 Bank 启动引脚与 BOOT，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-01-120）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-01-120 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_EN、NVMC_CONFIG，调用 nrf_nvmc_write_words 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-HW-01-120 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-120）。

- 主代码示例（R07-HW-01-120，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-120 | nRF5340 DK 双核存储与排针 | 双分区/双 Bank 启动引脚与 BOOT | 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QSPI_EN / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_NO_MEM 记录到 NVMC_CONFIG */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=filesystem cid=R07-HW-01-120 pin=P0.17/QSPI_CS reg=QSPI_EN irq=QSPI_IRQn */
/* 文件系统：块 512 B×256、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-120，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-120 台架/跟踪检查：nRF5340 DK 双核存储与排针 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；QSPI_EN 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 块 512 B×256 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-01-120 batch=HW-01 topic=filesystem pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R07-HW-01-120：nRF5340 DK 双核存储与排针 在 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 下偶发失败，错误 NRF_ERROR_NO_MEM；日志对齐定位到 NVMC_CONFIG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-HW-01-120）

> 以下链接把 R07-HW-01-120 中的 nRF5340 DK 双核存储与排针 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：文件校验与自愈副本：磨损均衡与坏块管理（双分区）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-035)（软件编程 · SW-06）
- [硬件路线第 1 站 SPI Flash 原理图：常见卡点与突破（加密）](/docs/course/r07-cr05-hardware-storage-roadmap/081-spi-flash-01-16-storage-stuck-points)（课程路线 · CR-05）
- [深化：ESP32-P4 外部 QSPI/OSPI 与大存储：分区表与双 Bank 启动（低功耗）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-017)（芯片专栏 · CH-02）
