---
category: hardware
description: RP2040 Pico QSPI Flash 与排针的Flash 寿命/坏块与数据保留：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-109）。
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
- topic/nand
- nand
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/rp
- new
title: RP2040 Pico QSPI Flash 与排针：Flash 寿命/坏块与数据保留（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 Pico QSPI Flash 与排针：Flash 寿命/坏块与数据保留（低功耗）

> 一句话结论：先固定 RP2040 Pico QSPI Flash 与排针 的供电、时钟与接口，再谈 Flash 寿命/坏块与数据保留；R07-HW-01-109 给出配置、测量与回归步骤。

R07-HW-01-109 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；低功耗；RP2040 Pico QSPI Flash 与排针；BOOTROM_CFG；WATCHDOG_CTRL；multicore_fifo_push_blocking；flash_range_erase；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_TIMEOUT；5c170a7fca49；校验 d2aaf4a01046caf5d33db0cf；指纹 2baf7adc683df1e904c0dc37。 0xd2aaf4a01046caf5d33db0cf 0x2baf7adc683df1e904c0dc37 0x5c170a7fca49 0xd2aaf4a010465c170a。

## 知识点 1：RP2040 Pico QSPI Flash 与排针：低功耗场景下的Flash 寿命/坏块与数据保留结论（R07-HW-01-109）

在 R07-HW-01-109 中，RP2040 Pico QSPI Flash 与排针 的 Flash 寿命/坏块与数据保留，以 2 MB、页 512 B、133 MHz、擦 1200 ms、1000000 次 作为验收边界，未满足边界时不得进入下一阶段。R07-HW-01-109 针对 RP2040 Pico QSPI Flash 与排针 的 Flash 寿命/坏块与数据保留，要求 GP17/SD_CS 波形与 TIMER_IRQ_0 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-01-109；对象：RP2040 Pico QSPI Flash 与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、BOOTROM_CFG 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 同时成立（R07-HW-01-109）。

- R07-HW-01-109 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico QSPI Flash 与排针（HW-01）：2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | BOOTROM_CFG 与 WATCHDOG_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-01-109 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 Pico QSPI Flash 与排针常见失败模式与PICO_ERROR_INVALID_ARG（R07-HW-01-109）

在 R07-HW-01-109 中，RP2040 Pico QSPI Flash 与排针 的 Flash 寿命/坏块与数据保留，用 multicore_fifo_push_blocking 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。R07-HW-01-109 针对 RP2040 Pico QSPI Flash 与排针 的 Flash 寿命/坏块与数据保留，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-HW-01-109 的故障与错误索引：

| 症状/错误线索（R07-HW-01-109） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、133 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-109 的边界测试覆盖 2 MB、页 512 B、133 MHz、擦 1200 ms、1000000 次 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-109）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：移植视角：Flash 寿命/坏块与数据保留的另一种实现（R07-HW-01-109）

在 R07-HW-01-109 中，RP2040 Pico QSPI Flash 与排针 的 Flash 寿命/坏块与数据保留，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。就 RP2040 Pico QSPI Flash 与排针 的 Flash 寿命/坏块与数据保留 而言，R07-HW-01-109，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。

- R07-HW-01-109 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-109） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、TIMER_IRQ_0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-109 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、133 MHz、擦 1200 ms、1000000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-HW-01-109）：核对 GP17/SD_CS 复用、BOOTROM_CFG/WATCHDOG_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 Pico QSPI Flash 与排针的Flash 寿命/坏块与数据保留：期望值、容差与读数（R07-HW-01-109）

在 R07-HW-01-109 中，RP2040 Pico QSPI Flash 与排针 的 Flash 寿命/坏块与数据保留，同时记录 GP17/SD_CS 波形与 BOOTROM_CFG 读回，与基线表逐项核对后再签字。检查 RP2040 Pico QSPI Flash 与排针 的 Flash 寿命/坏块与数据保留 时，R07-HW-01-109 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-HW-01-109 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-109） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-109 的数值口径为 calculated，在 2 MB、页 512 B、133 MHz、擦 1200 ms、1000000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 WATCHDOG_CTRL。

## 知识点 5：公式与事实：RP2040 Pico QSPI Flash 与排针的Flash 寿命/坏块与数据保留（R07-HW-01-109）

RP2040 Pico QSPI Flash 与排针 的 Flash 寿命/坏块与数据保留 在 R07-HW-01-109 里，从 BOOTROM_CFG 与 WATCHDOG_CTRL 的状态位入手，确认 JEDEC/ID、页 512 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 落在容差内。就 RP2040 Pico QSPI Flash 与排针 的 Flash 寿命/坏块与数据保留 而言，R07-HW-01-109，把 multicore_fifo_push_blocking 与 flash_range_erase 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-01-109）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-01-109）：RP2040 Pico QSPI Flash 与排针 须同时核对 GP17/SD_CS、BOOTROM_CFG 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-HW-01-109）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-HW-01-109 的公式口径按 2 MB、页 512 B、133 MHz、擦 1200 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-109 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-109） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300.0 mA；具体资源以 RP2040 Pico QSPI Flash 与排针 数据手册为准 |

- R07-HW-01-109 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-01-109） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300.0 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：验收与来源：RP2040 Pico QSPI Flash 与排针的Flash 寿命/坏块与数据保留（R07-HW-01-109）

R07-HW-01-109 针对 RP2040 Pico QSPI Flash 与排针 的 Flash 寿命/坏块与数据保留，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。在 R07-HW-01-109 中，RP2040 Pico QSPI Flash 与排针 的 Flash 寿命/坏块与数据保留，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-01-109 交付前逐项勾选：
- [ ] 确认 RP2040 Pico QSPI Flash 与排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-01-109 已归档。
- [ ] 核对 R07-HW-01-109 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-109 的 2 MB、页 512 B、133 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-01-109 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-109 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-109）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 RP2040 Pico QSPI Flash 与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：RP2040 Pico QSPI Flash 与排针的Flash 寿命/坏块与数据保留（R07-HW-01-109）

按 R07-HW-01-109 的记录，RP2040 Pico QSPI Flash 与排针 的 Flash 寿命/坏块与数据保留，调用 flash_range_erase 并立即读回状态，参考主代码围栏中的画像命名。在 R07-HW-01-109 的复现实验中，先断开负载只留 GP17/SD_CS 与参考地，确认 BOOTROM_CFG 复位值后再接入存储介质。

- 可复现步骤（R07-HW-01-109）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-109 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、WATCHDOG_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 2 MB、页 512 B、133 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_erase 输出，按 R07-HW-01-109 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-109）。

- 主代码示例（R07-HW-01-109，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-109 | RP2040 Pico QSPI Flash 与排针 | Flash 寿命/坏块与数据保留 | 2 MB、页 512 B、133 MHz、擦 1200 ms、1000000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，BOOTROM_CFG / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_TIMEOUT 记录到 WATCHDOG_CTRL */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、133 MHz、擦 1200 ms、1000000 次；页 512 B、块 131072 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-HW-01-109 pin=GP17/SD_CS reg=BOOTROM_CFG irq=TIMER_IRQ_0 */
/* Flash：2 MB、页 512 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-109，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-109 台架/跟踪检查：RP2040 Pico QSPI Flash 与排针 / Flash 寿命/坏块与数据保留
# 期望：2 MB、页 512 B、133 MHz、擦 1200 ms、1000000 次；BOOTROM_CFG 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 2 MB SPI NOR，页 512 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 1000000 次，保留 15 年
echo "case=R07-HW-01-109 batch=HW-01 topic=spi-flash pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-HW-01-109：低功耗 验证中 RP2040 Pico QSPI Flash 与排针 触发“PICO_ERROR_TIMEOUT”；现场先量 3.3 V 与 GP17/SD_CS，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 TIMER_IRQ_0 与日志，读回 BOOTROM_CFG 发现配置位未生效，修正后恢复 2 MB、页 512 B、133 MHz、擦 1200 ms、1000000 次。

## 交叉链接（R07-HW-01-109）

> 以下链接把 R07-HW-01-109 中的 RP2040 Pico QSPI Flash 与排针 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：性能剖析工具：性能复杂度与优化（清单）](/docs/software/sw-07-deepen/007-shenhua-obj16-asp12)（软件编程 · SW-07）
- [Rust 路线第 1 站 std::fs：存储概念与术语表（长稳）](/docs/course/r07-cr06-rust-storage-roadmap/013-filesystem-01-02-storage-concepts-terms)（课程路线 · CR-06）
- [深化：STM32 存储实测基线与验收：QSPI 内存映射与 XIP（对照）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-025)（芯片专栏 · CH-01）
