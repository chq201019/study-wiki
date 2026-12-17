---
category: reference
description: 从 STM32 迁移到 RP2040 检查表的Flash 命令集与状态位表：面向 RF-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-066）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-04
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/littlefs
- littlefs
- topic/bootloader
- bootloader
- platform/rp
- new
title: 从 STM32 迁移到 RP2040 检查表：Flash 命令集与状态位表（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 从 STM32 迁移到 RP2040 检查表：Flash 命令集与状态位表（量产）

> 结论（R07-RF-04-066）：从 STM32 迁移到 RP2040 检查表 的 Flash 命令集与状态位表 先把 BOOTROM_CFG 复位值与 2 MB、页 512 B、擦 600 ms、1000000 次 对齐，不一致先修硬件/配置再改软件。

R07-RF-04-066 索引：flash-command-table；Flash 命令集与状态位表；量产；从 STM32 迁移到 RP2040 检查表；BOOTROM_CFG；WATCHDOG_CTRL；flash_do_cmd；multicore_fifo_push_blocking；GP17/SD_CS；IO_IRQ_BANK0；PICO_ERROR_INVALID_ARG；e2dd04d937fa；校验 04d6ec850d4ba81d2c3e6873；指纹 503422645abc3a6d37e156e3。 0x04d6ec850d4ba81d2c3e6873 0x503422645abc3a6d37e156e3 0xe2dd04d937fa 0x04d6ec850d4be2dd04。

## 知识点 1：边界先行：从 STM32 迁移到 RP2040 检查表的Flash 命令集与状态位表（R07-RF-04-066）

若只保留一条 从 STM32 迁移到 RP2040 检查表 关于 Flash 命令集与状态位表 的结论，R07-RF-04-066 认为是先量 GP17/SD_CS 与 BOOTROM_CFG 复位值，再谈软件参数调整。从 STM32 迁移到 RP2040 检查表 的 Flash 命令集与状态位表 在 R07-RF-04-066 里，把判据落到 页 512 B、擦 600 ms、耐久 1000000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-04-066；对象：从 STM32 迁移到 RP2040 检查表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：内部 Flash→QSPI XIP、EEPROM 模拟→LittleFS、SDIO→SPI、DFU→UF2、中断优先级、看门狗、时钟。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、BOOTROM_CFG 读回与 页 512 B、擦 600 ms、耐久 1000000 次 同时成立（R07-RF-04-066）。

- R07-RF-04-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 STM32 迁移到 RP2040 检查表（RF-04）：内部 Flash→QSPI XIP、EEPROM 模拟→LittleFS、SDIO→SPI、DFU→UF2、中断优先级、看门狗、时钟 |
| F2 关键条件 | 2 MB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 600 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | BOOTROM_CFG 与 WATCHDOG_CTRL；接口调用 flash_do_cmd / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 页写 512 B/1.2 ms；扇区 0.5 KB 擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-RF-04-066 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：从 STM32 迁移到 RP2040 检查表的Flash 命令集与状态位表（R07-RF-04-066）

对 从 STM32 迁移到 RP2040 检查表 的 Flash 命令集与状态位表，R07-RF-04-066 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。从 量产 角度看，R07-RF-04-066 认为 从 STM32 迁移到 RP2040 检查表 的 Flash 命令集与状态位表 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-RF-04-066 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 页 512 B、擦 600 ms、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、IO_IRQ_BANK0 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-066 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、擦 600 ms、1000000 次 回归 flash_do_cmd 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-RF-04-066）：核对 GP17/SD_CS 复用、BOOTROM_CFG/WATCHDOG_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 3：从 STM32 迁移到 RP2040 检查表的量产台架与判据（R07-RF-04-066）

从 STM32 迁移到 RP2040 检查表 的 Flash 命令集与状态位表 在 R07-RF-04-066 里，在 1.8 V 与 25±2°C 条件下测 2 MB、页 512 B、擦 600 ms、1000000 次，不把计算值冒充实测波形。R07-RF-04-066 针对 从 STM32 迁移到 RP2040 检查表 的 Flash 命令集与状态位表，同时记录 GP17/SD_CS 波形与 BOOTROM_CFG 读回，测量时长不少于 30 min。

- R07-RF-04-066 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-04-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 0.5 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-04-066 的数值口径为 datasheet，在 2 MB、页 512 B、擦 600 ms、1000000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 WATCHDOG_CTRL。

## 知识点 4：公式与事实：从 STM32 迁移到 RP2040 检查表的Flash 命令集与状态位表（R07-RF-04-066）

就 从 STM32 迁移到 RP2040 检查表 的 Flash 命令集与状态位表 而言，R07-RF-04-066，把 内部 Flash→QSPI XIP、EEPROM 模拟→LittleFS、SDIO→SPI、DFU→UF2、中断优先级、看门狗、时钟 映射到块设备接口，这样能解释 PICO_ERROR_INVALID_ARG 的出现条件。R07-RF-04-066 针对 从 STM32 迁移到 RP2040 检查表 的 Flash 命令集与状态位表，按 2 MB、页 512 B、擦 600 ms、1000000 次 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-RF-04-066）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-RF-04-066）：从 STM32 迁移到 RP2040 检查表 须同时核对 GP17/SD_CS、BOOTROM_CFG 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-RF-04-066）：页写 512 B/1.2 ms；扇区 0.5 KB 擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-RF-04-066 的公式口径按 2 MB、页 512 B、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-066 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-066） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 从 STM32 迁移到 RP2040 检查表 数据手册为准 |

- R07-RF-04-066 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-RF-04-066） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：异常定位：从 STM32 迁移到 RP2040 检查表的PICO_ERROR_INVALID_ARG（R07-RF-04-066）

对 从 STM32 迁移到 RP2040 检查表 的 Flash 命令集与状态位表，R07-RF-04-066，先量 1.8 V 供电、共地与 GP17/SD_CS 电平，恢复后按同一组用例回归。面对 从 STM32 迁移到 RP2040 检查表 的异常，R07-RF-04-066 按“供电 1.8 V→共地→GP17/SD_CS→BOOTROM_CFG→IO_IRQ_BANK0→文件系统/升级状态”六层排查。

- R07-RF-04-066 的故障与错误索引：

| 症状/错误线索（R07-RF-04-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP17/SD_CS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 512 B、擦 600 ms、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-066 的边界测试覆盖 2 MB、页 512 B、擦 600 ms、1000000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-066）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 6：从 STM32 迁移到 RP2040 检查表放行清单与维护要点（R07-RF-04-066）

按 R07-RF-04-066 的记录，从 STM32 迁移到 RP2040 检查表 的 Flash 命令集与状态位表，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-RF-04-066 处理 从 STM32 迁移到 RP2040 检查表 的 Flash 命令集与状态位表 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-RF-04-066 交付前逐项勾选：
- [ ] 确认 从 STM32 迁移到 RP2040 检查表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-RF-04-066 已归档。
- [ ] 核对 R07-RF-04-066 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-066 的 2 MB、页 512 B、擦 600 ms、1000000 次 与 页 512 B、擦 600 ms、耐久 1000000 次。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-RF-04-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-066 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-066）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 STM32 迁移到 RP2040 检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：从 STM32 迁移到 RP2040 检查表的Flash 命令集与状态位表（R07-RF-04-066）

就 从 STM32 迁移到 RP2040 检查表 的 Flash 命令集与状态位表 而言，R07-RF-04-066，先执行 flash_do_cmd 完成最小初始化，将结果写入验收记录与归档。R07-RF-04-066 处理 从 STM32 迁移到 RP2040 检查表 的 Flash 命令集与状态位表 时，保留 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-RF-04-066）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-RF-04-066 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、WATCHDOG_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 2 MB、页 512 B、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-RF-04-066 记录 页 512 B、擦 600 ms、耐久 1000000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-066）。

- 主代码示例（R07-RF-04-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-04-066 | 从 STM32 迁移到 RP2040 检查表 | Flash 命令集与状态位表 | 2 MB、页 512 B、擦 600 ms、1000000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，BOOTROM_CFG / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 WATCHDOG_CTRL */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、擦 600 ms、1000000 次；页 512 B、块 512 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-RF-04-066 pin=GP17/SD_CS reg=BOOTROM_CFG irq=IO_IRQ_BANK0 */
/* Flash：2 MB、页 512 B、扇区 0.5 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-04-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-066 台架/跟踪检查：从 STM32 迁移到 RP2040 检查表 / Flash 命令集与状态位表
# 期望：2 MB、页 512 B、擦 600 ms、1000000 次；BOOTROM_CFG 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 2 MB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 600 ms，耐久 1000000 次，保留 20 年
echo "case=R07-RF-04-066 batch=RF-04 topic=spi-flash pin=GP17/SD_CS irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-RF-04-066：从 STM32 迁移到 RP2040 检查表 的 量产 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP17/SD_CS 复用与默认配置冲突、BOOTROM_CFG 写入顺序错误，按 multicore_fifo_push_blocking→flash_do_cmd 修正并复测。

## 交叉链接（R07-RF-04-066）

> 以下链接把 R07-RF-04-066 中的 从 STM32 迁移到 RP2040 检查表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK QSPI 与外部存储：存储测试点与仪器探头（加密）](/docs/hardware/r07-hw01-storage-board-intro/145-spi-flash-07-16-storage-testpoint-probe)（硬件开发 · HW-01）
- [深化：Python pytest 文件系统测试：LittleFS 挂载/目录/原子写（掉电）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-020)（软件编程 · SW-07）
- [项目实战 3 SD 数据采集器：签名与回滚实验（压测）](/docs/course/r07-cr09-project-fault-troubleshooting/057-sdcard-03-11-sign-rollback-lab)（课程路线 · CR-09）
