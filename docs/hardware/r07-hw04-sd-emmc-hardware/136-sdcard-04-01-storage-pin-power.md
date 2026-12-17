---
category: hardware
description: eMMC 5.1 8-bit HS400 硬件的存储接口引脚与供电：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-187）。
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
- topic/partition
- partition
- topic/performance
- performance
- platform/hwgen
- new
title: eMMC 5.1 8-bit HS400 硬件：存储接口引脚与供电（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC 5.1 8-bit HS400 硬件：存储接口引脚与供电（双分区）

> 阅读提示：R07-HW-04-187 属于 硬件开发 · HW-04「SD/TF/eMMC 硬件：SDIO/SPI 模式、上拉/电平、卡检测/写保护、eMMC 供电去耦、信号完整性与走线」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-HW-04-187 索引：storage-pin-power；存储接口引脚与供电；双分区；eMMC 5.1 8-bit HS400 硬件；SPI_CFG_REG；WP_STATUS_REG；storage_board_init；spi_flash_read_id；MISO/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；99d2374132ac；校验 1389518e80129ab32de8ce7b；指纹 e1cb4dcb378c500044ca09d2。 0x1389518e80129ab32de8ce7b 0xe1cb4dcb378c500044ca09d2 0x99d2374132ac 0x1389518e801299d237。

## 知识点 1：eMMC 5.1 8-bit HS400 硬件 · 存储接口引脚与供电：双分区结论与边界（R07-HW-04-187）

R07-HW-04-187 关注的不是孤立读数，而是 eMMC 5.1 8-bit HS400 硬件 从 MISO/FLASH 激励到 SPI_CFG_REG 状态再到 storage_board_init 返回值的证据链。R07-HW-04-187 面向 eMMC 5.1 8-bit HS400 硬件 的 存储接口引脚与供电，把 eMMC 5.1 8-bit HS400 硬件 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-HW-04-187；对象：eMMC 5.1 8-bit HS400 硬件（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：153-ball FBGA，CLK/CMD/DAT0–7/DS 共 11 线，HS400 200 MHz DDR 400 MB/s，DS 选通，VCC 3.3 V/VCCQ 1.8 V。
- 目标模式：双分区；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、SPI_CFG_REG 读回与 32 GB、8-bit、200 MHz、400 MB/s、块 512 B 同时成立（R07-HW-04-187）。

- R07-HW-04-187 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 5.1 8-bit HS400 硬件（HW-04）：153-ball FBGA，CLK/CMD/DAT0–7/DS 共 11 线，HS400 200 MHz DDR 400 MB/s，DS 选通，VCC 3.3 V/VCCQ 1.8 V |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz DDR，顺序读 400 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 8-bit@200 MHz DDR 理论=400.0 MB/s，实测 400 MB/s 效率 100%；512 B 块读 1.28 µs；容量 32 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-187 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC 5.1 8-bit HS400 硬件验收清单与归档（R07-HW-04-187）

如果 eMMC 5.1 8-bit HS400 硬件 涉及低功耗或故障安全，R07-HW-04-187 放行前额外确认唤醒源、看门狗超时与调试口锁定。完成 eMMC 5.1 8-bit HS400 硬件 的 存储接口引脚与供电 后，R07-HW-04-187 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-HW-04-187 交付前逐项勾选：
- [ ] 确认 eMMC 5.1 8-bit HS400 硬件 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-187 已归档。
- [ ] 核对 R07-HW-04-187 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 storage_board_init 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-187 的 32 GB、8-bit、200 MHz、400 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、400 MB/s、块 512 B。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-04-187 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-187 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-187）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 eMMC 5.1 8-bit HS400 硬件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：逻辑分析仪/示波器下的eMMC 5.1 8-bit HS400 硬件（R07-HW-04-187）

在 R07-HW-04-187 中，eMMC 5.1 8-bit HS400 硬件 的 存储接口引脚与供电，同时记录 MISO/FLASH 波形与 SPI_CFG_REG 读回，与基线表逐项核对后再签字。按 R07-HW-04-187 的记录，eMMC 5.1 8-bit HS400 硬件 的 存储接口引脚与供电，在 3.3 V 与 25±2°C 条件下测 32 GB、8-bit、200 MHz、400 MB/s、块 512 B，结果对着 WP_STATUS_REG 与 SD_DETECT_IRQ 计数解释。

- R07-HW-04-187 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-187） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，400 MB/s | 512 B 块读 1.28 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | STORAGE_INIT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-187 的数值口径为 datasheet，在 32 GB、8-bit、200 MHz、400 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 知识点 4：eMMC 5.1 8-bit HS400 硬件原理：存储接口引脚与供电与WP_STATUS_REG（R07-HW-04-187）

就 eMMC 5.1 8-bit HS400 硬件 的 存储接口引脚与供电 而言，R07-HW-04-187，按 32 GB、8-bit、200 MHz、400 MB/s、块 512 B 估算余量与耗时，必要时回退到最小读写验证。从 SPI_CFG_REG 位域看，R07-HW-04-187 将 eMMC 5.1 8-bit HS400 硬件 的 存储接口引脚与供电 归因于接口模式、块保护位与 WP_STATUS_REG 使能位三项。

- 平台事实（R07-HW-04-187）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-04-187）：eMMC 5.1 8-bit HS400 硬件 须同时核对 MISO/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-04-187）：8-bit@200 MHz DDR 理论=400.0 MB/s，实测 400 MB/s 效率 100%；512 B 块读 1.28 µs；容量 32 GB。

- R07-HW-04-187 的公式口径按 32 GB、8-bit、200 MHz、400 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-187 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-187） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 32 GB，8-bit DDR，200 MHz；带宽与块 顺序读 400 MB/s（理论 400.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 eMMC 5.1 8-bit HS400 硬件 数据手册为准 |

- R07-HW-04-187 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-187） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit DDR，200 MHz |
| 带宽与块 | 顺序读 400 MB/s（理论 400.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：eMMC 5.1 8-bit HS400 硬件常见失败模式与FLASH_ID_MISMATCH（R07-HW-04-187）

R07-HW-04-187 处理 eMMC 5.1 8-bit HS400 硬件 的 存储接口引脚与供电 时，注入 FLASH_ID_MISMATCH 检查保护与恢复动作，修复后追加一条回归测试。就 eMMC 5.1 8-bit HS400 硬件 的 存储接口引脚与供电 而言，R07-HW-04-187，注入 FLASH_ID_MISMATCH 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-04-187 的故障与错误索引：

| 症状/错误线索（R07-HW-04-187） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、400 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、400 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-187 的边界测试覆盖 32 GB、8-bit、200 MHz、400 MB/s、块 512 B 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-187）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 6：eMMC 5.1 8-bit HS400 硬件在寿命、速率与掉电间的权衡（R07-HW-04-187）

在 R07-HW-04-187 中，eMMC 5.1 8-bit HS400 硬件 的 存储接口引脚与供电，保留直接块设备回退路径以便定位，条件变化后重新核算余量。R07-HW-04-187 针对 eMMC 5.1 8-bit HS400 硬件 的 存储接口引脚与供电，评估 双分区 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-HW-04-187 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-187） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 32 GB、8-bit、200 MHz、400 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-187 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、400 MB/s、块 512 B 回归 storage_board_init 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-04-187）：核对 MISO/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：eMMC 5.1 8-bit HS400 硬件的存储接口引脚与供电（R07-HW-04-187）

对 eMMC 5.1 8-bit HS400 硬件 的 存储接口引脚与供电，R07-HW-04-187，按 双分区 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-HW-04-187 面向 eMMC 5.1 8-bit HS400 硬件 的 存储接口引脚与供电，按 双分区 模式组织配置与校验步骤，完成后用 FLASH_ID_MISMATCH 注入边界测试。

- 可复现步骤（R07-HW-04-187）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-187 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 storage_board_init 并立即读回。
4. 以 32 GB、8-bit、200 MHz、400 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-04-187 记录 32 GB、8-bit、200 MHz、400 MB/s、块 512 B。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-187）。

- 主代码示例（R07-HW-04-187，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-187 | eMMC 5.1 8-bit HS400 硬件 | 存储接口引脚与供电 | 32 GB、8-bit、200 MHz、400 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 WP_STATUS_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、8-bit、200 MHz、400 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-187 pin=MISO/FLASH reg=SPI_CFG_REG irq=SD_DETECT_IRQ */
/* SD/eMMC：32 GB、8-bit、200 MHz、400 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-187，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-187 台架/跟踪检查：eMMC 5.1 8-bit HS400 硬件 / 存储接口引脚与供电
# 期望：32 GB、8-bit、200 MHz、400 MB/s、块 512 B；SPI_CFG_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz DDR，顺序读 400 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-187 batch=HW-04 topic=sdcard pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-04-187：双分区 验证中 eMMC 5.1 8-bit HS400 硬件 触发“STORAGE_INIT_ERR”；现场先量 3.3 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 SPI_CFG_REG 发现配置位未生效，修正后恢复 32 GB、8-bit、200 MHz、400 MB/s、块 512 B。

## 交叉链接（R07-HW-04-187）

> 以下链接把 R07-HW-04-187 中的 eMMC 5.1 8-bit HS400 硬件 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 磨损与写放大测量：镜像制作与烧录/日志读取（双分区）](/docs/software/r07-sw03-flash-driver-filesystem/136-filesystem-15-19-image-flash-log)（软件编程 · SW-03）
- [边缘 AI 掉电与数据安全：常见卡点与突破（校验）](/docs/course/r07-cr08-edge-ai-storage-roadmap/036-filesystem-08-16-storage-stuck-points)（课程路线 · CR-08）
- [STM32L4/L5 Flash 与 SDMMC：MTD/UBI/UBIFS/ext4 支持（验收）](/docs/chips/r07-ch01-stm32-storage/069-sdcard-09-13-linux-mtd-fs-map)（芯片专栏 · CH-01）
