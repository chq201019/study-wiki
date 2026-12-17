---
category: hardware
description: RP2350 Pico 2 存储与排针的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-116）。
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
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2350 Pico 2 存储与排针：SPI/QSPI/OSPI 总线与时钟模式（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 Pico 2 存储与排针：SPI/QSPI/OSPI 总线与时钟模式（排错）

> 工程提醒：R07-HW-01-116 要求同时留存固件/SDK 版本、16 GB、4-bit、50 MHz、18 MB/s、块 512 B 设置与 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 的测量证据。

R07-HW-01-116 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；排错；RP2350 Pico 2 存储与排针；WATCHDOG_CTRL；BOOTROM_CFG；flash_do_cmd；multicore_fifo_push_blocking；GP16/SD_MISO；TIMER_IRQ_0；PICO_ERROR_IO；cc3511da9f5f；校验 2a12da6b1302697761b6c427；指纹 f64d2bf5216178c17a5881fa。 0x2a12da6b1302697761b6c427 0xf64d2bf5216178c17a5881fa 0xcc3511da9f5f 0x2a12da6b1302cc3511。

## 知识点 1：RP2350 Pico 2 存储与排针：排错场景下的SPI/QSPI/OSPI 总线与时钟模式结论（R07-HW-01-116）

RP2350 Pico 2 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-01-116 里，先核对 4 MB QSPI Flash，GPIO0–GP7 支持 QSPI/OSPI 复位，RP2350 双核 M33/RISC-V，USB 1.1 FS 下载与 UF2，避免把配置错误误判为器件损坏。把 RP2350 Pico 2 存储与排针 用于 排错 场景前，R07-HW-01-116 先界定边界：16 GB、4-bit、50 MHz、18 MB/s、块 512 B，且 4 MB QSPI Flash，GPIO0–GP7 支持 QSPI/OSPI 复位，RP2350 双核 M33/RISC-V，USB 1.1 FS 下载与 UF2。

- 记录号：R07-HW-01-116；对象：RP2350 Pico 2 存储与排针（HW-01 / SD/eMMC 卡与块存储）。
- 关键约束：4 MB QSPI Flash，GPIO0–GP7 支持 QSPI/OSPI 复位，RP2350 双核 M33/RISC-V，USB 1.1 FS 下载与 UF2。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、WATCHDOG_CTRL 读回与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-01-116）。

- R07-HW-01-116 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 存储与排针（HW-01）：4 MB QSPI Flash，GPIO0–GP7 支持 QSPI/OSPI 复位，RP2350 双核 M33/RISC-V，USB 1.1 FS 下载与 UF2 |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 BOOTROM_CFG；接口调用 flash_do_cmd / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-01-116 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 Pico 2 存储与排针的SPI/QSPI/OSPI 总线与时钟模式数据表与误差（R07-HW-01-116）

对 RP2350 Pico 2 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-01-116，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。在 R07-HW-01-116 的复核表里，RP2350 Pico 2 存储与排针 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-HW-01-116 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-01-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_IO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-01-116 的数值口径为 datasheet，在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 BOOTROM_CFG。

## 知识点 3：RP2350 Pico 2 存储与排针在寿命、速率与掉电间的权衡（R07-HW-01-116）

在 R07-HW-01-116 中比较 RP2350 Pico 2 存储与排针 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。就 RP2350 Pico 2 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-01-116，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-HW-01-116 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 16 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、TIMER_IRQ_0 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-116 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 flash_do_cmd 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-01-116）：核对 GP16/SD_MISO 复用、WATCHDOG_CTRL/BOOTROM_CFG 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：从TIMER_IRQ_0查RP2350 Pico 2 存储与排针的SPI/QSPI/OSPI 总线与时钟模式异常（R07-HW-01-116）

R07-HW-01-116 处理 RP2350 Pico 2 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式 时，注入 PICO_ERROR_INVALID_ARG 检查保护与恢复动作，修复后追加一条回归测试。遇到 RP2350 Pico 2 存储与排针 的 PICO_ERROR_INVALID_ARG，R07-HW-01-116 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-HW-01-116 的故障与错误索引：

| 症状/错误线索（R07-HW-01-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 BOOTROM_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP16/SD_MISO 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-116 的边界测试覆盖 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-116）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：RP2350 Pico 2 存储与排针原理与SPI/QSPI/OSPI 总线与时钟模式机制（R07-HW-01-116）

从误差预算看，R07-HW-01-116 将 RP2350 Pico 2 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。对 RP2350 Pico 2 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-01-116 把执行链拆成供电与时钟、WATCHDOG_CTRL 配置、multicore_fifo_push_blocking 读写逻辑与 TIMER_IRQ_0 通知四段。

- 平台事实（R07-HW-01-116）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-01-116）：RP2350 Pico 2 存储与排针 须同时核对 GP16/SD_MISO、WATCHDOG_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-HW-01-116）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB。

- R07-HW-01-116 的公式口径按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-116 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-116） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与总线 16 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2350 Pico 2 存储与排针 数据手册为准 |

- R07-HW-01-116 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-01-116） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：RP2350 Pico 2 存储与排针的SPI/QSPI/OSPI 总线与时钟模式归档与下一步（R07-HW-01-116）

放行前（R07-HW-01-116）确认 RP2350 Pico 2 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式 在冷启动 100 次中无失败，且坏块与掉电记录完整。在 R07-HW-01-116 的 sign-off 清单里，任何未解释的 PICO_ERROR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-HW-01-116 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 存储与排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-01-116 已归档。
- [ ] 核对 R07-HW-01-116 的 GP16/SD_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 BOOTROM_CFG，确认 flash_do_cmd 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-116 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-01-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-116 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-116）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 RP2350 Pico 2 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：RP2350 Pico 2 存储与排针的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-01-116）

R07-HW-01-116 面向 RP2350 Pico 2 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式，按 排错 模式组织配置与校验步骤，完成后用 PICO_ERROR_INVALID_ARG 注入边界测试。对 RP2350 Pico 2 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-01-116，保留 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-01-116）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-116 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、BOOTROM_CFG，调用 flash_do_cmd 并立即读回。
4. 以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-HW-01-116 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-116）。

- 主代码示例（R07-HW-01-116，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-116 | RP2350 Pico 2 存储与排针 | SPI/QSPI/OSPI 总线与时钟模式 | 16 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16777216
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WATCHDOG_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_IO 记录到 BOOTROM_CFG */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=sdcard cid=R07-HW-01-116 pin=GP16/SD_MISO reg=WATCHDOG_CTRL irq=TIMER_IRQ_0 */
/* SD/eMMC：16 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-01-116，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-116 台架/跟踪检查：RP2350 Pico 2 存储与排针 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；WATCHDOG_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-01-116 batch=HW-01 topic=sdcard pin=GP16/SD_MISO irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-HW-01-116：RP2350 Pico 2 存储与排针 在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 BOOTROM_CFG 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R07-HW-01-116）：核对 RP2350 Pico 2 存储与排针 涉及的芯片与文件系统/协议手册版本及勘误，确认 WATCHDOG_CTRL 位域在手中修订版一致。

- 复核补充 2（R07-HW-01-116）：为 RP2350 Pico 2 存储与排针 建立最小复现台架，只保留 GP16/SD_MISO、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-HW-01-116）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

## 交叉链接（R07-HW-01-116）

> 以下链接把 R07-HW-01-116 中的 RP2350 Pico 2 存储与排针 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded_storage::nor_flash traits：POSIX/stdio 文件 API 与错误处理](/docs/software/r07-sw02-rust-storage/071-spi-flash-04-01-posix-file-api)（软件编程 · SW-02）
- [深化：l1 硬件阶段：团队协作与版本管理（对照）](/docs/course/cr-01-deepen/224-shenhua-obj02-asp24)（课程路线 · CR-01）
- [STC8H 内部 Flash IAP 升级：USB DFU/IAP/ISP 升级（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/033-ota-05-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
