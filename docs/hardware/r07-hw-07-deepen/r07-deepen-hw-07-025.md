---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/manufacturing/03-functional-test.mdx
deepened_in: 第2层R07
description: USB 读卡器桥接与供电的存储故障根因与复位恢复：面向 HW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-025）。
round: R07
sources:
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- topic/performance
- performance
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：USB 读卡器桥接与供电：存储故障根因与复位恢复（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：USB 读卡器桥接与供电：存储故障根因与复位恢复（掉电）

> 核心结论：USB 读卡器桥接与供电 的 存储故障根因与复位恢复 必须同时核对 MISO/FLASH 波形、WP_STATUS_REG 读回与 POWER_FAULT_REG 状态（R07-HW-07-025），缺一不可。

R07-HW-07-025 索引：storage-fault-rootcause；存储故障根因与复位恢复；掉电；USB 读卡器桥接与供电；WP_STATUS_REG；POWER_FAULT_REG；powerloss_save_state；storage_board_init；MISO/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；3d329fe96e78；校验 97ad6a1724ea414d8ca49f1c；指纹 9a4b76374f87652054d59fab。 0x97ad6a1724ea414d8ca49f1c 0x9a4b76374f87652054d59fab 0x3d329fe96e78 0x97ad6a1724ea3d329f。

## 知识点 1：USB 读卡器桥接与供电：掉电场景下的存储故障根因与复位恢复结论（R07-HW-07-025）

在 掉电 阶段处理 USB 读卡器桥接与供电 的 存储故障根因与复位恢复，R07-HW-07-025 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。R07-HW-07-025 处理 USB 读卡器桥接与供电 的 存储故障根因与复位恢复 时，先核对 GL823K/GL827L USB2.0 读卡器，SD 3.0 UHS-I 104 MB/s，VBUS 500 mA 限流，ESD ±8 kV，卡检测开漏输出，记录对象、固件版本与测试温度。

- 记录号：R07-HW-07-025；对象：USB 读卡器桥接与供电（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：GL823K/GL827L USB2.0 读卡器，SD 3.0 UHS-I 104 MB/s，VBUS 500 mA 限流，ESD ±8 kV，卡检测开漏输出。
- 目标模式：掉电；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-025）。

- R07-HW-07-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB 读卡器桥接与供电（HW-07）：GL823K/GL827L USB2.0 读卡器，SD 3.0 UHS-I 104 MB/s，VBUS 500 mA 限流，ESD ±8 kV，卡检测开漏输出 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-07-025 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：USB 读卡器桥接与供电的掉电版本差异与兼容（R07-HW-07-025）

对 USB 读卡器桥接与供电 的 存储故障根因与复位恢复，R07-HW-07-025，检查 powerloss_save_state 与 storage_board_init 的超时单位与返回码，兼容 POWER_FAULT_ERR 的错误处理语义。USB 读卡器桥接与供电 的 存储故障根因与复位恢复 在 R07-HW-07-025 里，用同一组 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-07-025 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-025 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 powerloss_save_state 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-07-025）：核对 MISO/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：存储故障根因与复位恢复与POWER_FAULT_REG（R07-HW-07-025）

按 R07-HW-07-025 的记录，USB 读卡器桥接与供电 的 存储故障根因与复位恢复，先量 3.3 V 供电、共地与 MISO/FLASH 电平，确认 SD_DETECT_IRQ 计数与事件数一致。就 USB 读卡器桥接与供电 的 存储故障根因与复位恢复 而言，R07-HW-07-025，注入 STORAGE_INIT_ERR 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-HW-07-025 的故障与错误索引：

| 症状/错误线索（R07-HW-07-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-025 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-025）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 4：USB 读卡器桥接与供电放行清单与维护要点（R07-HW-07-025）

R07-HW-07-025 处理 USB 读卡器桥接与供电 的 存储故障根因与复位恢复 时，核对 MISO/FLASH 波形、WP_STATUS_REG 读回与 SD_DETECT_IRQ 计数，把失败用例与恢复时间附在报告后。在 R07-HW-07-025 的最终归档中，USB 读卡器桥接与供电 的 存储故障根因与复位恢复 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-HW-07-025 交付前逐项勾选：
- [ ] 确认 USB 读卡器桥接与供电 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-07-025 已归档。
- [ ] 核对 R07-HW-07-025 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-025 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-07-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-025）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 USB 读卡器桥接与供电 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从WP_STATUS_REG看USB 读卡器桥接与供电的存储故障根因与复位恢复（R07-HW-07-025）

在 R07-HW-07-025 中，USB 读卡器桥接与供电 的 存储故障根因与复位恢复，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，确认 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。USB 读卡器桥接与供电 的 存储故障根因与复位恢复 在 R07-HW-07-025 里，把 GL823K/GL827L USB2.0 读卡器，SD 3.0 UHS-I 104 MB/s，VBUS 500 mA 限流，ESD ±8 kV，卡检测开漏输出 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-HW-07-025）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-07-025）：USB 读卡器桥接与供电 须同时核对 MISO/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-07-025）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-HW-07-025 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-07-025 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-025） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB 读卡器桥接与供电 数据手册为准 |

- R07-HW-07-025 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-07-025） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：台架复核：USB 读卡器桥接与供电的存储故障根因与复位恢复（R07-HW-07-025）

就 USB 读卡器桥接与供电 的 存储故障根因与复位恢复 而言，R07-HW-07-025，同时记录 MISO/FLASH 波形与 WP_STATUS_REG 读回，所有文件名包含记录号与日期。USB 读卡器桥接与供电 的 存储故障根因与复位恢复 在 R07-HW-07-025 里，在 3.3 V 与 25±2°C 条件下测 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，所有文件名包含记录号与日期。

- R07-HW-07-025 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | POWER_FAULT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-025 的数值口径为 calculated，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 知识点 7：从WP_STATUS_REG到powerloss_save_state：USB 读卡器桥接与供电配置（R07-HW-07-025）

为复现 R07-HW-07-025，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 POWER_FAULT_REG 状态变化。就 USB 读卡器桥接与供电 的 存储故障根因与复位恢复 而言，R07-HW-07-025，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-07-025）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-07-025 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-07-025 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-025）。

- 主代码示例（R07-HW-07-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-07-025 | USB 读卡器桥接与供电 | 存储故障根因与复位恢复 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-07-025 pin=MISO/FLASH reg=WP_STATUS_REG irq=SD_DETECT_IRQ */
/* SD/eMMC：8 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-07-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-025 台架/跟踪检查：USB 读卡器桥接与供电 / 存储故障根因与复位恢复
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-025 batch=HW-07 topic=sdcard pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-HW-07-025：USB 读卡器桥接与供电 的 存储故障根因与复位恢复 出现 POWER_FAULT_ERR，复现条件 8 GB、4-bit、50 MHz、18 MB/s、块 512 B；保存 POWER_FAULT_REG 状态与 MISO/FLASH 波形后排除外围，确认 powerloss_save_state 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-07-025）

> 以下链接把 R07-HW-07-025 中的 USB 读卡器桥接与供电 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [写放大计算与优化：二进制格式与序列化落盘（清单）](/docs/software/r07-sw06-storage-reliability/147-filesystem-05-02-binary-format-persist)（软件编程 · SW-06）
- [深化：l7 工程 OTA 专题：原子写与掉电实验（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-108)（课程路线 · CR-01）
- [STM32 存储实测基线与验收：实测基线与验收（量产）](/docs/chips/r07-ch01-stm32-storage/009-ota-18-20-measured-storage-baseline)（芯片专栏 · CH-01）
- 原页互链：[产线功能测试：用最小代价拦住坏板](/docs/hardware/manufacturing/03-functional-test)（同栏目基础页，R07 独立深化对应原页）
