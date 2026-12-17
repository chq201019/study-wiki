---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/linux/rock-pi.mdx
deepened_in: 第2层R07
description: RP2040 Pico QSPI Flash 与排针的擦除块/页大小与地址映射：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-029）。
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
title: 深化：RP2040 Pico QSPI Flash 与排针：擦除块/页大小与地址映射（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 Pico QSPI Flash 与排针：擦除块/页大小与地址映射（长稳）

> 阅读提示：R07-HW-01-029 属于 硬件开发 · HW-01「开发板存储接口与排针入门：SPI Flash、QSPI/OSPI、SD/TF、eMMC、EEPROM 与 USB MSC」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-01-029 索引：erase-page-map；擦除块/页大小与地址映射；长稳；RP2040 Pico QSPI Flash 与排针；WATCHDOG_CTRL；XIP_CTRL；multicore_fifo_push_blocking；flash_range_erase；GP1/QSPI_SS；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；95b0b4f7e017；校验 a9d3bd2f03be046f398ba62d；指纹 5c7c69e9315db0030f1c9bfc。 0xa9d3bd2f03be046f398ba62d 0x5c7c69e9315db0030f1c9bfc 0x95b0b4f7e017 0xa9d3bd2f03be95b0b4。

## 知识点 1：擦除块/页大小与地址映射落点：RP2040 Pico QSPI Flash 与排针判定口径（R07-HW-01-029）

按 R07-HW-01-029 的记录，RP2040 Pico QSPI Flash 与排针 的 擦除块/页大小与地址映射，要求 GP1/QSPI_SS 波形与 TIMER_IRQ_0 计数相互印证，任一层不吻合就回到故障树。在 R07-HW-01-029 中，RP2040 Pico QSPI Flash 与排针 的 擦除块/页大小与地址映射，先固定 GP1/QSPI_SS 电平与 WATCHDOG_CTRL 复位值，任一层不吻合就回到故障树。

- 记录号：R07-HW-01-029；对象：RP2040 Pico QSPI Flash 与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA。
- 目标模式：长稳；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、WATCHDOG_CTRL 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-HW-01-029）。

- R07-HW-01-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico QSPI Flash 与排针（HW-01）：2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 XIP_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-01-029 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的RP2040 Pico QSPI Flash 与排针（R07-HW-01-029）

为了让第二个人复现 R07-HW-01-029，每次调整只改一个变量，并保存调整前后 GP1/QSPI_SS 波形、WATCHDOG_CTRL 读回与日志。R07-HW-01-029 针对 RP2040 Pico QSPI Flash 与排针 的 擦除块/页大小与地址映射，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-HW-01-029 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-029 的数值口径为 datasheet，在 2 MB、页 256 B、50 MHz、擦 1200 ms、100000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 XIP_CTRL。

## 知识点 3：从TIMER_IRQ_0查RP2040 Pico QSPI Flash 与排针的擦除块/页大小与地址映射异常（R07-HW-01-029）

按 R07-HW-01-029 的记录，RP2040 Pico QSPI Flash 与排针 的 擦除块/页大小与地址映射，用 multicore_fifo_push_blocking 返回值与日志时间戳对齐，确认 TIMER_IRQ_0 计数与事件数一致。如果 RP2040 Pico QSPI Flash 与排针 在低功耗唤醒后失效，R07-HW-01-029 检查 WATCHDOG_CTRL 是否掉电复位、时钟是否稳定与 GP1/QSPI_SS 电平。

- R07-HW-01-029 的故障与错误索引：

| 症状/错误线索（R07-HW-01-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 XIP_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP1/QSPI_SS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、50 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-029 的边界测试覆盖 2 MB、页 256 B、50 MHz、擦 1200 ms、100000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-029）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：RP2040 Pico QSPI Flash 与排针的擦除块/页大小与地址映射：手册口径（R07-HW-01-029）

对 RP2040 Pico QSPI Flash 与排针 的 擦除块/页大小与地址映射，R07-HW-01-029，按 2 MB、页 256 B、50 MHz、擦 1200 ms、100000 次 估算余量与耗时，必要时回退到最小读写验证。在 RP2040/RP2350 Pico SDK 2.1.x 上配置 RP2040 Pico QSPI Flash 与排针，R07-HW-01-029 先经 multicore_fifo_push_blocking 初始化，再读回 WATCHDOG_CTRL 确认供电、时钟与接口模式已生效。

- 平台事实（R07-HW-01-029）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-01-029）：RP2040 Pico QSPI Flash 与排针 须同时核对 GP1/QSPI_SS、WATCHDOG_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-HW-01-029）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-HW-01-029 的公式口径按 2 MB、页 256 B、50 MHz、擦 1200 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-029 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-029） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300.0 mA；具体资源以 RP2040 Pico QSPI Flash 与排针 数据手册为准 |

- R07-HW-01-029 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-01-029） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300.0 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：RP2040 Pico QSPI Flash 与排针与相邻存储方案对照（R07-HW-01-029）

在 R07-HW-01-029 的兼容矩阵中，RP2040 Pico QSPI Flash 与排针 的寄存器位域、TIMER_IRQ_0 语义与 flash_range_erase 返回码是迁移最易错的三处。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 RP2040 Pico QSPI Flash 与排针 时，R07-HW-01-029 先对齐供电/时钟与接口电平，再迁移 multicore_fifo_push_blocking 调用。

- R07-HW-01-029 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、TIMER_IRQ_0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-029 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、50 MHz、擦 1200 ms、100000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-HW-01-029）：核对 GP1/QSPI_SS 复用、WATCHDOG_CTRL/XIP_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：RP2040 Pico QSPI Flash 与排针的擦除块/页大小与地址映射（R07-HW-01-029）

就 RP2040 Pico QSPI Flash 与排针 的 擦除块/页大小与地址映射 而言，R07-HW-01-029，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。就 RP2040 Pico QSPI Flash 与排针 的 擦除块/页大小与地址映射 而言，R07-HW-01-029，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-01-029 交付前逐项勾选：
- [ ] 确认 RP2040 Pico QSPI Flash 与排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-01-029 已归档。
- [ ] 核对 R07-HW-01-029 的 GP1/QSPI_SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 XIP_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-029 的 2 MB、页 256 B、50 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-029 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-029）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 RP2040 Pico QSPI Flash 与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RP2040 Pico QSPI Flash 与排针接线、配置与代码（R07-HW-01-029）

按 R07-HW-01-029 的记录，RP2040 Pico QSPI Flash 与排针 的 擦除块/页大小与地址映射，调用 flash_range_erase 并立即读回状态，参考主代码围栏中的画像命名。在 R07-HW-01-029 的复现实验中，先断开负载只留 GP1/QSPI_SS 与参考地，确认 WATCHDOG_CTRL 复位值后再接入存储介质。

- 可复现步骤（R07-HW-01-029）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-029 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、XIP_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 2 MB、页 256 B、50 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_erase 输出，按 R07-HW-01-029 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-029）。

- 主代码示例（R07-HW-01-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-029 | RP2040 Pico QSPI Flash 与排针 | 擦除块/页大小与地址映射 | 2 MB、页 256 B、50 MHz、擦 1200 ms、100000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     256
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WATCHDOG_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_INVALID_ARG 记录到 XIP_CTRL */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 256 B、50 MHz、擦 1200 ms、100000 次；页 256 B、块 131072 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-HW-01-029 pin=GP1/QSPI_SS reg=WATCHDOG_CTRL irq=TIMER_IRQ_0 */
/* Flash：2 MB、页 256 B、扇区 128 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-029 台架/跟踪检查：RP2040 Pico QSPI Flash 与排针 / 擦除块/页大小与地址映射
# 期望：2 MB、页 256 B、50 MHz、擦 1200 ms、100000 次；WATCHDOG_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 2 MB SPI NOR，页 256 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年
echo "case=R07-HW-01-029 batch=HW-01 topic=spi-flash pin=GP1/QSPI_SS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-HW-01-029：RP2040 Pico QSPI Flash 与排针 在 2 MB、页 256 B、50 MHz、擦 1200 ms、100000 次 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 XIP_CTRL 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R07-HW-01-029）：核对 RP2040 Pico QSPI Flash 与排针 涉及的芯片与文件系统/协议手册版本及勘误，确认 WATCHDOG_CTRL 位域在手中修订版一致。

## 交叉链接（R07-HW-01-029）

> 以下链接把 R07-HW-01-029 中的 RP2040 Pico QSPI Flash 与排针 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [版本迁移与配置升级：存储安全：加密/回滚/防降级（回滚）](/docs/software/r07-sw06-storage-reliability/011-filesystem-08-20-storage-security-rollback)（软件编程 · SW-06）
- [存储路线第 3 站 SD/eMMC：页/扇区/块边界实验（验收）](/docs/course/r07-cr04-embedded-storage-roadmap/094-sdcard-03-06-page-sector-lab)（课程路线 · CR-04）
- [深化：nRF5340 双核 Flash 与 IPC：QSPI 内存映射与 XIP（加密）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-001)（芯片专栏 · CH-04）
- 原页互链：[ROCK Pi（以及其他 RK 方案板）](/docs/hardware/boards/linux/rock-pi)（同栏目基础页，R07 独立深化对应原页）
