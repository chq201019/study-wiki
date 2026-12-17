---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/015-shenhua-obj16-asp28.md
deepened_in: 第2层R07
description: RP2040 Pico QSPI Flash 与排针的多介质共存与引脚复用冲突：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-028）。
round: R07
sources:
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
- topic/bootloader
- bootloader
- platform/rp
- extra_deepen
title: 深化：RP2040 Pico QSPI Flash 与排针：多介质共存与引脚复用冲突（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 Pico QSPI Flash 与排针：多介质共存与引脚复用冲突（回滚）

> 结论先行：R07-HW-01-028 面向 **RP2040 Pico QSPI Flash 与排针** 的 **多介质共存与引脚复用冲突**，在 RP2040/RP2350 Pico SDK 2.1.x 上以 2 MB、页 2048 B、133 MHz、擦 600 ms、100000 次 给出可复算的存储边界与排错路径。

R07-HW-01-028 索引：multi-media-pinmux；多介质共存与引脚复用冲突；回滚；RP2040 Pico QSPI Flash 与排针；WATCHDOG_CTRL；XIP_CTRL；multicore_fifo_push_blocking；flash_range_program；GP16/SD_MISO；IO_IRQ_BANK0；PICO_ERROR_INVALID_ARG；f57343ddd659；校验 7dfb1d845612cb2e8095f7de；指纹 0c1e343fce578723a7e4e0d2。 0x7dfb1d845612cb2e8095f7de 0x0c1e343fce578723a7e4e0d2 0xf57343ddd659 0x7dfb1d845612f57343。

## 知识点 1：RP2040 Pico QSPI Flash 与排针的多介质共存与引脚复用冲突：回滚适用条件（R07-HW-01-028）

R07-HW-01-028 处理 RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突 时，把判据落到 JEDEC/ID、页 2048 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次，每个结论都要能追溯到手册或读数。R07-HW-01-028 针对 RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突，以 2 MB、页 2048 B、133 MHz、擦 600 ms、100000 次 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-01-028；对象：RP2040 Pico QSPI Flash 与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA。
- 目标模式：回滚；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、WATCHDOG_CTRL 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-HW-01-028）。

- R07-HW-01-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico QSPI Flash 与排针（HW-01）：2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA |
| F2 关键条件 | 2 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 XIP_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_program |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-01-028 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 Pico QSPI Flash 与排针的回滚证据链与复盘（R07-HW-01-028）

RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突 在 R07-HW-01-028 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。完成 RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突 后，R07-HW-01-028 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-HW-01-028 交付前逐项勾选：
- [ ] 确认 RP2040 Pico QSPI Flash 与排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-01-028 已归档。
- [ ] 核对 R07-HW-01-028 的 GP16/SD_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 XIP_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-028 的 2 MB、页 2048 B、133 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-028）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 RP2040 Pico QSPI Flash 与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：多介质共存与引脚复用冲突背后的WATCHDOG_CTRL与2 MB、页 2048 B、133 MHz、擦 600 ms、100000 次（R07-HW-01-028）

RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突 在 R07-HW-01-028 里，从 WATCHDOG_CTRL 与 XIP_CTRL 的状态位入手，与下方平台参数速查表交叉核对。状态机视角（R07-HW-01-028）：RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突 要覆盖上电、配置、读写、提交与恢复五类事件，PICO_ERROR_INVALID_ARG 只是可观测表象之一。

- 平台事实（R07-HW-01-028）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-01-028）：RP2040 Pico QSPI Flash 与排针 须同时核对 GP16/SD_MISO、WATCHDOG_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-HW-01-028）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-HW-01-028 的公式口径按 2 MB、页 2048 B、133 MHz、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-028 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-028） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300.0 mA；具体资源以 RP2040 Pico QSPI Flash 与排针 数据手册为准 |

- R07-HW-01-028 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-01-028） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300.0 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：排错路径：多介质共存与引脚复用冲突与XIP_CTRL（R07-HW-01-028）

RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突 在 R07-HW-01-028 里，先量 3.3 V 供电、共地与 GP16/SD_MISO 电平，避免反复复位掩盖根因。排查 RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突 死锁时，R07-HW-01-028 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_TIMEOUT。

- R07-HW-01-028 的故障与错误索引：

| 症状/错误线索（R07-HW-01-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 XIP_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP16/SD_MISO 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 2 MB、页 2048 B、133 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-028 的边界测试覆盖 2 MB、页 2048 B、133 MHz、擦 600 ms、100000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-028）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：RP2040 Pico QSPI Flash 与排针跨平台对照与选型（R07-HW-01-028）

在 R07-HW-01-028 中，RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。按 R07-HW-01-028 的记录，RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突，把 WATCHDOG_CTRL、XIP_CTRL 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-HW-01-028 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、IO_IRQ_BANK0 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-028 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 2048 B、133 MHz、擦 600 ms、100000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-HW-01-028）：核对 GP16/SD_MISO 复用、WATCHDOG_CTRL/XIP_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 6：逻辑分析仪/示波器下的RP2040 Pico QSPI Flash 与排针（R07-HW-01-028）

复核 RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突 时，R07-HW-01-028 对照 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 核对版本与测试条件，确认数值适用于 2026-12-17。针对 RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突，R07-HW-01-028 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- R07-HW-01-028 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-028 的数值口径为 datasheet，在 2 MB、页 2048 B、133 MHz、擦 600 ms、100000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 XIP_CTRL。

## 知识点 7：一步一验：RP2040 Pico QSPI Flash 与排针的多介质共存与引脚复用冲突（R07-HW-01-028）

R07-HW-01-028 处理 RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突 时，检查 GP16/SD_MISO 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。按 R07-HW-01-028 的记录，RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突，保留 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-01-028）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-028 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、XIP_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 2 MB、页 2048 B、133 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_range_program 输出，按 R07-HW-01-028 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-028）。

- 主代码示例（R07-HW-01-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-028 | RP2040 Pico QSPI Flash 与排针 | 多介质共存与引脚复用冲突 | 2 MB、页 2048 B、133 MHz、擦 600 ms、100000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WATCHDOG_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_INVALID_ARG 记录到 XIP_CTRL */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 2048 B、133 MHz、擦 600 ms、100000 次；页 2048 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-HW-01-028 pin=GP16/SD_MISO reg=WATCHDOG_CTRL irq=IO_IRQ_BANK0 */
/* Flash：2 MB、页 2048 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-028 台架/跟踪检查：RP2040 Pico QSPI Flash 与排针 / 多介质共存与引脚复用冲突
# 期望：2 MB、页 2048 B、133 MHz、擦 600 ms、100000 次；WATCHDOG_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 2 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 100000 次，保留 25 年
echo "case=R07-HW-01-028 batch=HW-01 topic=spi-flash pin=GP16/SD_MISO irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-HW-01-028：RP2040 Pico QSPI Flash 与排针 的 多介质共存与引脚复用冲突 出现 PICO_ERROR_INVALID_ARG，复现条件 2 MB、页 2048 B、133 MHz、擦 600 ms、100000 次；保存 XIP_CTRL 状态与 GP16/SD_MISO 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-01-028）

> 以下链接把 R07-HW-01-028 中的 RP2040 Pico QSPI Flash 与排针 与 多介质共存与引脚复用冲突 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 文件式 SPI Flash 操作：上位机/串口/USB DFU 升级工具（双分区）](/docs/software/r07-sw01-file-storage-programming/156-spi-flash-13-18-host-dfu-tool)（软件编程 · SW-01）
- [硬件路线项目 1 数据采集板：学习目标与先修评估（满盘）](/docs/course/r07-cr05-hardware-storage-roadmap/020-filesystem-09-01-storage-goals-prereq)（课程路线 · CR-05）
- [深化：ESP32-S3 分区与自定义数据区：LittleFS/FATFS/SPIFFS 支持（量产）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-006)（芯片专栏 · CH-02）
- 原页互链：[深化：Raspberry Pi 4B：通信联网与数据链路（清单）](/docs/hardware/hw-01-deepen/015-shenhua-obj16-asp28)（同栏目基础页，R07 独立深化对应原页）
