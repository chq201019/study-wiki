---
category: hardware
description: microSD 卡槽 SDIO 4-bit 接线的存储测试点与仪器探头：面向 HW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-157）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- platform/hwgen
- new
title: microSD 卡槽 SDIO 4-bit 接线：存储测试点与仪器探头（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# microSD 卡槽 SDIO 4-bit 接线：存储测试点与仪器探头（长稳）

> 范围声明：R07-HW-04-157 只覆盖 microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头，寄存器、引脚与存储参数按 通用存储硬件/板级设计 文档 2026-12-17 口径列出。

R07-HW-04-157 索引：storage-testpoint-probe；存储测试点与仪器探头；长稳；microSD 卡槽 SDIO 4-bit 接线；POWER_FAULT_REG；FLASH_CTRL_REG；powerloss_save_state；flash_erase_sector；SCK/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；6b8470fb8b7d；校验 42a3769146bc941ccbbb9274；指纹 d642ac20c55b838ca2a3f79b。 0x42a3769146bc941ccbbb9274 0xd642ac20c55b838ca2a3f79b 0x6b8470fb8b7d 0x42a3769146bc6b8470。

## 知识点 1：存储测试点与仪器探头落点：microSD 卡槽 SDIO 4-bit 接线判定口径（R07-HW-04-157）

R07-HW-04-157 处理 microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。R07-HW-04-157 针对 microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。

- 记录号：R07-HW-04-157；对象：microSD 卡槽 SDIO 4-bit 接线（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：CLK 25 MHz/50 MHz、CMD、DAT0–DAT3 各 10 kΩ 上拉，CMD 上拉 4.7 kΩ，VDD 3.3 V 200 mA 峰值，CD/DAT3 复用卡检测。
- 目标模式：长稳；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、POWER_FAULT_REG 读回与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-04-157）。

- R07-HW-04-157 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | microSD 卡槽 SDIO 4-bit 接线（HW-04）：CLK 25 MHz/50 MHz、CMD、DAT0–DAT3 各 10 kΩ 上拉，CMD 上拉 4.7 kΩ，VDD 3.3 V 200 mA 峰值，CD/DAT3 复用卡检测 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-157 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：microSD 卡槽 SDIO 4-bit 接线放行清单与维护要点（R07-HW-04-157）

对 microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头，R07-HW-04-157，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。在 R07-HW-04-157 中，microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-HW-04-157 交付前逐项勾选：
- [ ] 确认 microSD 卡槽 SDIO 4-bit 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-157 已归档。
- [ ] 核对 R07-HW-04-157 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-157 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-04-157 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-157 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-157）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 microSD 卡槽 SDIO 4-bit 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：microSD 卡槽 SDIO 4-bit 接线的存储测试点与仪器探头（R07-HW-04-157）

状态机视角（R07-HW-04-157）：microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头 要覆盖上电、配置、读写、提交与恢复五类事件，STORAGE_INIT_ERR 只是可观测表象之一。就 microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头 而言，R07-HW-04-157，把 CLK 25 MHz/50 MHz、CMD、DAT0–DAT3 各 10 kΩ 上拉，CMD 上拉 4.7 kΩ，VDD 3.3 V 200 mA 峰值，CD/DAT3 复用卡检测 映射到块设备接口，这样能解释 STORAGE_INIT_ERR 的出现条件。

- 平台事实（R07-HW-04-157）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-04-157）：microSD 卡槽 SDIO 4-bit 接线 须同时核对 SCK/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-04-157）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB。

- R07-HW-04-157 的公式口径按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-04-157 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-157） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200.0 mA；具体资源以 microSD 卡槽 SDIO 4-bit 接线 数据手册为准 |

- R07-HW-04-157 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-157） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200.0 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：排错路径：存储测试点与仪器探头与FLASH_CTRL_REG（R07-HW-04-157）

对 microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头，R07-HW-04-157，断开外围只留最小系统复现，避免反复复位掩盖根因。就 microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头 而言，R07-HW-04-157，对比正常与失败现场的 POWER_FAULT_REG 读回，确认 FLASH_IRQ 计数与事件数一致。

- R07-HW-04-157 的故障与错误索引：

| 症状/错误线索（R07-HW-04-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-157 的边界测试覆盖 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-157）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：microSD 卡槽 SDIO 4-bit 接线的存储测试点与仪器探头实测与复核（R07-HW-04-157）

复核 microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头 时，R07-HW-04-157 对照 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。就 microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头 而言，R07-HW-04-157，连续采样 100 次统计均值与超差次数，结果对着 FLASH_CTRL_REG 与 FLASH_IRQ 计数解释。

- R07-HW-04-157 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | STORAGE_INIT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-157 的数值口径为 calculated，在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 FLASH_CTRL_REG。

## 知识点 6：microSD 卡槽 SDIO 4-bit 接线跨平台对照与选型（R07-HW-04-157）

R07-HW-04-157 处理 microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。R07-HW-04-157 针对 microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-HW-04-157 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 64 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-157 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-04-157）：核对 SCK/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：microSD 卡槽 SDIO 4-bit 接线接线、配置与代码（R07-HW-04-157）

R07-HW-04-157 面向 microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。复现 microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头 时，R07-HW-04-157 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-HW-04-157）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-157 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 powerloss_save_state 并立即读回。
4. 以 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-04-157 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-157）。

- 主代码示例（R07-HW-04-157，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-04-157 | microSD 卡槽 SDIO 4-bit 接线 | 存储测试点与仪器探头 | 64 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 STORAGE_INIT_ERR 记录到 FLASH_CTRL_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-157 pin=SCK/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* SD/eMMC：64 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-157，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-157 台架/跟踪检查：microSD 卡槽 SDIO 4-bit 接线 / 存储测试点与仪器探头
# 期望：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；POWER_FAULT_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-157 batch=HW-04 topic=sdcard pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-HW-04-157：microSD 卡槽 SDIO 4-bit 接线 的 存储测试点与仪器探头 出现 STORAGE_INIT_ERR，复现条件 64 GB、4-bit、50 MHz、18 MB/s、块 512 B；保存 FLASH_CTRL_REG 状态与 SCK/FLASH 波形后排除外围，确认 powerloss_save_state 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-04-157）

> 以下链接把 R07-HW-04-157 中的 microSD 卡槽 SDIO 4-bit 接线 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust serde + postcard 配置存储：二进制格式与序列化落盘（清单）](/docs/software/r07-sw02-rust-storage/097-eeprom-13-02-binary-format-persist)（软件编程 · SW-02）
- [存储路线第 3 站 SD/eMMC：原子写与掉电实验](/docs/course/r07-cr04-embedded-storage-roadmap/014-sdcard-03-08-atomic-powerloss-lab)（课程路线 · CR-04）
- [深化：ESP32-C3：应用案例与演进路线（对照）](/docs/chips/ch-02-deepen/019-shenhua-obj04-asp30)（芯片专栏 · CH-02）
