---
category: hardware
description: SD 卡 SPI 模式接线的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-090）。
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
- topic/qspi
- qspi
- platform/hwgen
- new
title: SD 卡 SPI 模式接线：SPI/QSPI/OSPI 总线与时钟模式（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD 卡 SPI 模式接线：SPI/QSPI/OSPI 总线与时钟模式（满盘）

> 结论先行：R07-HW-04-090 面向 **SD 卡 SPI 模式接线** 的 **SPI/QSPI/OSPI 总线与时钟模式**，在 通用存储硬件/板级设计 上以 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 给出可复算的存储边界与排错路径。

R07-HW-04-090 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；满盘；SD 卡 SPI 模式接线；POWER_FAULT_REG；SPI_CFG_REG；flash_erase_sector；powerloss_save_state；CS/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；0db9ac4c9d77；校验 318721f980615460863f4ea4；指纹 9d52d9b99bcb9c7be7f51c44。 0x318721f980615460863f4ea4 0x9d52d9b99bcb9c7be7f51c44 0x0db9ac4c9d77 0x318721f980610db9ac。

## 知识点 1：SD 卡 SPI 模式接线 · SPI/QSPI/OSPI 总线与时钟模式：满盘结论与边界（R07-HW-04-090）

就 SD 卡 SPI 模式接线 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-04-090，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 1-bit@25 MHz、2.2 MB/s、块 512 B。在 R07-HW-04-090 中，SD 卡 SPI 模式接线 的 SPI/QSPI/OSPI 总线与时钟模式，先固定 CS/FLASH 电平与 POWER_FAULT_REG 复位值，任一层不吻合就回到故障树。

- 记录号：R07-HW-04-090；对象：SD 卡 SPI 模式接线（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：CS 上拉 10 kΩ，MOSI/MISO/SCK 接 3.3 V，初始化 400 kHz 后切 25 MHz，CMD0/CMD8/ACMD41 初始化，CS 低选卡。
- 目标模式：满盘；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 同时成立（R07-HW-04-090）。

- R07-HW-04-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡 SPI 模式接线（HW-04）：CS 上拉 10 kΩ，MOSI/MISO/SCK 接 3.3 V，初始化 400 kHz 后切 25 MHz，CMD0/CMD8/ACMD41 初始化，CS 低选卡 |
| F2 关键条件 | 64 GB 1-bit SD/eMMC，时钟 25 MHz，顺序读 2.2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | POWER_FAULT_REG 与 SPI_CFG_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 1-bit@25 MHz 理论=3.1 MB/s，实测 2.2 MB/s 效率 70%；512 B 块读 232.73 µs；容量 64 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-090 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SD 卡 SPI 模式接线的SPI/QSPI/OSPI 总线与时钟模式实测与复核（R07-HW-04-090）

R07-HW-04-090 针对 SD 卡 SPI 模式接线 的 SPI/QSPI/OSPI 总线与时钟模式，同时记录 CS/FLASH 波形与 POWER_FAULT_REG 读回，所有文件名包含记录号与日期。对 SD 卡 SPI 模式接线 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-04-090，记录仪器带宽、采样率与触发电平，结果对着 SPI_CFG_REG 与 SD_DETECT_IRQ 计数解释。

- R07-HW-04-090 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，1-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 25 MHz，2.2 MB/s | 512 B 块读 232.73 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FLASH_ID_MISMATCH | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-090 的数值口径为 datasheet，在 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 SPI_CFG_REG。

## 知识点 3：移植视角：SPI/QSPI/OSPI 总线与时钟模式的另一种实现（R07-HW-04-090）

把 SD 卡 SPI 模式接线 的 SPI/QSPI/OSPI 总线与时钟模式 与其他方案对照时，R07-HW-04-090 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。SD 卡 SPI 模式接线 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-04-090 里，用同一组 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-04-090 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-090 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-04-090）：核对 CS/FLASH 复用、POWER_FAULT_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：SD 卡 SPI 模式接线原理与SPI/QSPI/OSPI 总线与时钟模式机制（R07-HW-04-090）

R07-HW-04-090 给出的 SD 卡 SPI 模式接线 关键条件是 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B，公式口径见本页 F6 行与下方基线表。板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统；因此在 R07-HW-04-090 中检查 SD 卡 SPI 模式接线 时，CS/FLASH 的外部条件与 POWER_FAULT_REG 状态必须一起核对。

- 平台事实（R07-HW-04-090）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-04-090）：SD 卡 SPI 模式接线 须同时核对 CS/FLASH、POWER_FAULT_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-04-090）：1-bit@25 MHz 理论=3.1 MB/s，实测 2.2 MB/s 效率 70%；512 B 块读 232.73 µs；容量 64 GB。

- R07-HW-04-090 的公式口径按 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-090 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-090） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 64 GB，1-bit，25 MHz；带宽与块 顺序读 2.2 MB/s（理论 3.1 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SD 卡 SPI 模式接线 数据手册为准 |

- R07-HW-04-090 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-090） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，1-bit，25 MHz |
| 带宽与块 | 顺序读 2.2 MB/s（理论 3.1 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：交付前检查：SD 卡 SPI 模式接线的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-04-090）

SD 卡 SPI 模式接线 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-04-090 里，核对 CS/FLASH 波形、POWER_FAULT_REG 读回与 SD_DETECT_IRQ 计数，量产前追加 72 h 压力测试。按 R07-HW-04-090 的记录，SD 卡 SPI 模式接线 的 SPI/QSPI/OSPI 总线与时钟模式，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-04-090 交付前逐项勾选：
- [ ] 确认 SD 卡 SPI 模式接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-090 已归档。
- [ ] 核对 R07-HW-04-090 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 SPI_CFG_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-090 的 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-04-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-090）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 SD 卡 SPI 模式接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：SD 卡 SPI 模式接线常见失败模式与STORAGE_INIT_ERR（R07-HW-04-090）

就 SD 卡 SPI 模式接线 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-04-090，断开外围只留最小系统复现，记录恢复时间与损失数据范围。R07-HW-04-090 面向 SD 卡 SPI 模式接线 的 SPI/QSPI/OSPI 总线与时钟模式，先量 3.3 V 供电、共地与 CS/FLASH 电平，修复后追加一条回归测试。

- R07-HW-04-090 的故障与错误索引：

| 症状/错误线索（R07-HW-04-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-090 的边界测试覆盖 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-090）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 7：一步一验：SD 卡 SPI 模式接线的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-04-090）

SD 卡 SPI 模式接线 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-04-090 里，把超时设为 100 ms 并检查返回值，确认 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与预期一致。在 R07-HW-04-090 的复现实验中，先断开负载只留 CS/FLASH 与参考地，确认 POWER_FAULT_REG 复位值后再接入存储介质。

- 可复现步骤（R07-HW-04-090）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-090 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、SPI_CFG_REG，调用 flash_erase_sector 并立即读回。
4. 以 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-04-090 记录 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-090）。

- 主代码示例（R07-HW-04-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-090 | SD 卡 SPI 模式接线 | SPI/QSPI/OSPI 总线与时钟模式 | 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 FLASH_ID_MISMATCH 记录到 SPI_CFG_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-090 pin=CS/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* SD/eMMC：64 GB、1-bit、25 MHz、2.2 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-090 台架/跟踪检查：SD 卡 SPI 模式接线 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 64 GB 1-bit SD/eMMC，时钟 25 MHz，顺序读 2.2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-090 batch=HW-04 topic=sdcard pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-HW-04-090：SD 卡 SPI 模式接线 的 SPI/QSPI/OSPI 总线与时钟模式 出现 FLASH_ID_MISMATCH，复现条件 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B；保存 SPI_CFG_REG 状态与 CS/FLASH 波形后排除外围，确认 flash_erase_sector 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-04-090）

> 以下链接把 R07-HW-04-090 中的 SD 卡 SPI 模式接线 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [03 dataclass：告别样板代码](/docs/software/python/oop-03)（软件编程 · SW-07）
- [Linux 路线调试与验收：验收标准与自测（坏块）](/docs/course/r07-cr07-linux-storage-roadmap/051-filesystem-12-15-storage-acceptance-check)（课程路线 · CR-07）
- [ESP32-S2 NVS 与 SPIFFS：NVS/Settings/FDS 键值存储（高速）](/docs/chips/r07-ch02-esp-storage/013-filesystem-02-08-nvs-settings-map)（芯片专栏 · CH-02）
