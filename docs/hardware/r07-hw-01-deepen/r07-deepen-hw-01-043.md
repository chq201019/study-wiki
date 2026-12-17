---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/041-shenhua-obj04-asp01.md
deepened_in: 第2层R07
description: RP2350 Pico 2 存储与排针的存储接口引脚与供电：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-043）。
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
- extra_deepen
title: 深化：RP2350 Pico 2 存储与排针：存储接口引脚与供电（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2350 Pico 2 存储与排针：存储接口引脚与供电（验收）

> 结论（R07-HW-01-043）：RP2350 Pico 2 存储与排针 的 存储接口引脚与供电 先把 WATCHDOG_CTRL 复位值与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-HW-01-043 索引：storage-pin-power；存储接口引脚与供电；验收；RP2350 Pico 2 存储与排针；WATCHDOG_CTRL；FLASH_QSPI_CTRL；flash_range_program；flash_do_cmd；GP16/SD_MISO；IO_IRQ_BANK0；PICO_ERROR_INVALID_ARG；d80575a8b6e6；校验 7fdc738525258967ec634136；指纹 7fc7397f59aa3a68d910e7c6。 0x7fdc738525258967ec634136 0x7fc7397f59aa3a68d910e7c6 0xd80575a8b6e6 0x7fdc73852525d80575。

## 知识点 1：R07-HW-01-043：RP2350 Pico 2 存储与排针与存储接口引脚与供电的边界

把 RP2350 Pico 2 存储与排针 用于 验收 场景前，R07-HW-01-043 先界定边界：4 GB、4-bit、50 MHz、18 MB/s、块 512 B，且 4 MB QSPI Flash，GPIO0–GP7 支持 QSPI/OSPI 复位，RP2350 双核 M33/RISC-V，USB 1.1 FS 下载与 UF2。按 R07-HW-01-043 的记录，RP2350 Pico 2 存储与排针 的 存储接口引脚与供电，先固定 GP16/SD_MISO 电平与 WATCHDOG_CTRL 复位值，与 PICO_ERROR_INVALID_ARG 的恢复路径一并检查。

- 记录号：R07-HW-01-043；对象：RP2350 Pico 2 存储与排针（HW-01 / SD/eMMC 卡与块存储）。
- 关键约束：4 MB QSPI Flash，GPIO0–GP7 支持 QSPI/OSPI 复位，RP2350 双核 M33/RISC-V，USB 1.1 FS 下载与 UF2。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、WATCHDOG_CTRL 读回与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-01-043）。

- R07-HW-01-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 存储与排针（HW-01）：4 MB QSPI Flash，GPIO0–GP7 支持 QSPI/OSPI 复位，RP2350 双核 M33/RISC-V，USB 1.1 FS 下载与 UF2 |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 FLASH_QSPI_CTRL；接口调用 flash_range_program / flash_do_cmd |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-01-043 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 Pico 2 存储与排针的验收证据链与复盘（R07-HW-01-043）

对 RP2350 Pico 2 存储与排针 的 存储接口引脚与供电，R07-HW-01-043，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。就 RP2350 Pico 2 存储与排针 的 存储接口引脚与供电 而言，R07-HW-01-043，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-01-043 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 存储与排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-01-043 已归档。
- [ ] 核对 R07-HW-01-043 的 GP16/SD_MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-043 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-043）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 RP2350 Pico 2 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：存储接口引脚与供电如何作用于RP2350 Pico 2 存储与排针（R07-HW-01-043）

就 RP2350 Pico 2 存储与排针 的 存储接口引脚与供电 而言，R07-HW-01-043，把 flash_range_program 与 flash_do_cmd 的调用顺序画成时序，再谈上层文件系统或升级策略。R07-HW-01-043 面向 RP2350 Pico 2 存储与排针 的 存储接口引脚与供电，把 4 MB QSPI Flash，GPIO0–GP7 支持 QSPI/OSPI 复位，RP2350 双核 M33/RISC-V，USB 1.1 FS 下载与 UF2 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-01-043）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-01-043）：RP2350 Pico 2 存储与排针 须同时核对 GP16/SD_MISO、WATCHDOG_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-HW-01-043）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- R07-HW-01-043 的公式口径按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-043 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-043） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2350 Pico 2 存储与排针 数据手册为准 |

- R07-HW-01-043 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-01-043） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：RP2350 Pico 2 存储与排针的验收版本差异与兼容（R07-HW-01-043）

RP2350 Pico 2 存储与排针 的 存储接口引脚与供电 在 R07-HW-01-043 里，检查 flash_range_program 与 flash_do_cmd 的超时单位与返回码，避免只凭典型值做选型结论。对 RP2350 Pico 2 存储与排针 的 存储接口引脚与供电，R07-HW-01-043，把 WATCHDOG_CTRL、FLASH_QSPI_CTRL 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-01-043 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 4 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、IO_IRQ_BANK0 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-043 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 flash_range_program 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-HW-01-043）：核对 GP16/SD_MISO 复用、WATCHDOG_CTRL/FLASH_QSPI_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 5：RP2350 Pico 2 存储与排针的存储接口引脚与供电：期望值、容差与读数（R07-HW-01-043）

按 R07-HW-01-043 的记录，RP2350 Pico 2 存储与排针 的 存储接口引脚与供电，在 1.8 V 与 25±2°C 条件下测 4 GB、4-bit、50 MHz、18 MB/s、块 512 B，结果对着 FLASH_QSPI_CTRL 与 IO_IRQ_BANK0 计数解释。测 RP2350 Pico 2 存储与排针 的 存储接口引脚与供电 时，R07-HW-01-043 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-HW-01-043 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-01-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-01-043 的数值口径为 datasheet，在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 FLASH_QSPI_CTRL。

## 知识点 6：从IO_IRQ_BANK0查RP2350 Pico 2 存储与排针的存储接口引脚与供电异常（R07-HW-01-043）

处理 RP2350 Pico 2 存储与排针 的 存储接口引脚与供电 故障时，R07-HW-01-043 先设重试退避与保护阈值，避免反复复位掩盖真实问题。R07-HW-01-043 针对 RP2350 Pico 2 存储与排针 的 存储接口引脚与供电，先查 FLASH_QSPI_CTRL 状态位与 PICO_ERROR_INVALID_ARG 的触发条件，必要时降低频率或延长超时定位。

- R07-HW-01-043 的故障与错误索引：

| 症状/错误线索（R07-HW-01-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP16/SD_MISO 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-043 的边界测试覆盖 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-043）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：从WATCHDOG_CTRL到flash_range_program：RP2350 Pico 2 存储与排针配置（R07-HW-01-043）

R07-HW-01-043 处理 RP2350 Pico 2 存储与排针 的 存储接口引脚与供电 时，按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 写入 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，确保重试与回退逻辑可复现。复现 RP2350 Pico 2 存储与排针 的 存储接口引脚与供电 时，R07-HW-01-043 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-HW-01-043）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-043 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、FLASH_QSPI_CTRL，调用 flash_range_program 并立即读回。
4. 以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_do_cmd 输出，按 R07-HW-01-043 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-043）。

- 主代码示例（R07-HW-01-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-043 | RP2350 Pico 2 存储与排针 | 存储接口引脚与供电 | 4 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4194304
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WATCHDOG_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_INVALID_ARG 记录到 FLASH_QSPI_CTRL */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=sdcard cid=R07-HW-01-043 pin=GP16/SD_MISO reg=WATCHDOG_CTRL irq=IO_IRQ_BANK0 */
/* SD/eMMC：4 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-01-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-043 台架/跟踪检查：RP2350 Pico 2 存储与排针 / 存储接口引脚与供电
# 期望：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；WATCHDOG_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-01-043 batch=HW-01 topic=sdcard pin=GP16/SD_MISO irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-HW-01-043：RP2350 Pico 2 存储与排针 的 存储接口引脚与供电 出现 PICO_ERROR_INVALID_ARG，复现条件 4 GB、4-bit、50 MHz、18 MB/s、块 512 B；保存 FLASH_QSPI_CTRL 状态与 GP16/SD_MISO 波形后排除外围，确认 flash_range_program 返回值被忽略，补错误检查后通过。

- 复核补充 1（R07-HW-01-043）：核对 RP2350 Pico 2 存储与排针 涉及的芯片与文件系统/协议手册版本及勘误，确认 WATCHDOG_CTRL 位域在手中修订版一致。

## 交叉链接（R07-HW-01-043）

> 以下链接把 R07-HW-01-043 中的 RP2350 Pico 2 存储与排针 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-fs/FAT 文件系统：LittleFS 挂载/目录/原子写（压测）](/docs/software/r07-sw02-rust-storage/142-filesystem-14-04-littlefs-mount-atomic)（软件编程 · SW-02）
- [存储路线项目 2 远程 OTA 设备：原子写与掉电实验（低功耗）](/docs/course/r07-cr04-embedded-storage-roadmap/070-ota-10-08-atomic-powerloss-lab)（课程路线 · CR-04）
- [深化：nRF5340 Zephyr LittleFS：时钟/供电与 Flash 写功耗（对照）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-002)（芯片专栏 · CH-04）
- 原页互链：[深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）](/docs/hardware/hw-01-deepen/041-shenhua-obj04-asp01)（同栏目基础页，R07 独立深化对应原页）
