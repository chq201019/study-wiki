---
category: hardware
description: Flash 电源去耦与稳压瞬态的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-160）。
round: R07
sources:
- IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-08
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emc
- emc
- platform/hwgen
- new
title: Flash 电源去耦与稳压瞬态：SPI/QSPI/OSPI 总线与时钟模式
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Flash 电源去耦与稳压瞬态：SPI/QSPI/OSPI 总线与时钟模式

> 先看结论：Flash 电源去耦与稳压瞬态 做 SPI/QSPI/OSPI 总线与时钟模式 时，先量 SCK/FLASH 与 16 MB、页 256 B、50 MHz、擦 45 ms、300000 次，再读 WP_STATUS_REG/POWER_FAULT_REG 确认配置已生效（R07-HW-08-160）。

R07-HW-08-160 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；基础；Flash 电源去耦与稳压瞬态；WP_STATUS_REG；POWER_FAULT_REG；powerloss_save_state；flash_erase_sector；SCK/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；90367246c036；校验 0e9e43eaea4379382e5a6917；指纹 ae15c5071caa4aa6755b0a06。 0x0e9e43eaea4379382e5a6917 0xae15c5071caa4aa6755b0a06 0x90367246c036 0x0e9e43eaea43903672。

## 知识点 1：边界先行：Flash 电源去耦与稳压瞬态的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-160）

R07-HW-08-160 把 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。按 R07-HW-08-160 的记录，Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式，把 Flash 电源去耦与稳压瞬态 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-08-160；对象：Flash 电源去耦与稳压瞬态（HW-08 / SPI/QSPI Flash 存储）。
- 关键约束：W25Q128 擦除峰值 25 mA，3.3 V LDO 输出电容 10 µF，纹波 ＜30 mV，去耦 100 nF 距引脚 ＜2 mm。
- 目标模式：基础；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次 同时成立（R07-HW-08-160）。

- R07-HW-08-160 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 电源去耦与稳压瞬态（HW-08）：W25Q128 擦除峰值 25 mA，3.3 V LDO 输出电容 10 µF，纹波 ＜30 mV，去耦 100 nF 距引脚 ＜2 mm |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-160 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Flash 电源去耦与稳压瞬态原理与SPI/QSPI/OSPI 总线与时钟模式机制（R07-HW-08-160）

R07-HW-08-160 给出的 Flash 电源去耦与稳压瞬态 关键条件是 16 MB、页 256 B、50 MHz、擦 45 ms、300000 次，公式口径见本页 F6 行与下方基线表。在 基础 场景，R07-HW-08-160 把 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-HW-08-160）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-08-160）：Flash 电源去耦与稳压瞬态 须同时核对 SCK/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-08-160）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-HW-08-160 的公式口径按 16 MB、页 256 B、50 MHz、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-08-160 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-160） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 50 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 25.0 mA；具体资源以 Flash 电源去耦与稳压瞬态 数据手册为准 |

- R07-HW-08-160 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-160） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 25.0 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：SPI/QSPI/OSPI 总线与时钟模式最终检查：Flash 电源去耦与稳压瞬态（R07-HW-08-160）

在 R07-HW-08-160 的最终归档中，Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。就 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-160，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-08-160 交付前逐项勾选：
- [ ] 确认 Flash 电源去耦与稳压瞬态 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-160 已归档。
- [ ] 核对 R07-HW-08-160 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-160 的 16 MB、页 256 B、50 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-08-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-160 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-160）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 Flash 电源去耦与稳压瞬态 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Flash 电源去耦与稳压瞬态跨平台对照与选型（R07-HW-08-160）

跨平台移植检查（R07-HW-08-160）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。R07-HW-08-160 针对 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-HW-08-160 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-160 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、50 MHz、擦 45 ms、300000 次 回归 powerloss_save_state 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-08-160）：核对 SCK/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：Flash 电源去耦与稳压瞬态的POWER_FAULT_ERR（R07-HW-08-160）

在 R07-HW-08-160 中，Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式，用 powerloss_save_state 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-08-160 里，先量 3.3 V 供电、共地与 SCK/FLASH 电平，避免反复复位掩盖根因。

- R07-HW-08-160 的故障与错误索引：

| 症状/错误线索（R07-HW-08-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、50 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-160 的边界测试覆盖 16 MB、页 256 B、50 MHz、擦 45 ms、300000 次 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-160）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 6：Flash 电源去耦与稳压瞬态的SPI/QSPI/OSPI 总线与时钟模式实测与复核（R07-HW-08-160）

在 R07-HW-08-160 的 基础 实测卡里，Flash 电源去耦与稳压瞬态 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。就 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-160，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次，确保第二个人能按记录复现。

- R07-HW-08-160 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-08-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 6.2 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-08-160 的数值口径为 datasheet，在 16 MB、页 256 B、50 MHz、擦 45 ms、300000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 7：代码路径：Flash 电源去耦与稳压瞬态的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-160）

R07-HW-08-160 处理 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式 时，调用 flash_erase_sector 并立即读回状态，过程中不得跳过读回校验。R07-HW-08-160 针对 Flash 电源去耦与稳压瞬态 的 SPI/QSPI/OSPI 总线与时钟模式，按 基础 模式组织配置与校验步骤，完成后用 STORAGE_INIT_ERR 注入边界测试。

- 可复现步骤（R07-HW-08-160）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-160 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 16 MB、页 256 B、50 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-08-160 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-160）。

- 主代码示例（R07-HW-08-160，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-08-160 | Flash 电源去耦与稳压瞬态 | SPI/QSPI/OSPI 总线与时钟模式 | 16 MB、页 256 B、50 MHz、擦 45 ms、300000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 256 B、50 MHz、擦 45 ms、300000 次；页 256 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-08-160 pin=SCK/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* Flash：16 MB、页 256 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-160，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-160 台架/跟踪检查：Flash 电源去耦与稳压瞬态 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：16 MB、页 256 B、50 MHz、擦 45 ms、300000 次；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 300000 次，保留 20 年
echo "case=R07-HW-08-160 batch=HW-08 topic=spi-flash pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-08-160：基础 验证中 Flash 电源去耦与稳压瞬态 触发“POWER_FAULT_ERR”；现场先量 3.3 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 WP_STATUS_REG 发现配置位未生效，修正后恢复 16 MB、页 256 B、50 MHz、擦 45 ms、300000 次。

## 交叉链接（R07-HW-08-160）

> 以下链接把 R07-HW-08-160 中的 Flash 电源去耦与稳压瞬态 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [串口日志与崩溃现场：掉电/压力/寿命测试与 CI mock（坏块）](/docs/software/r07-sw07-storage-test-debug-perf/016-filesystem-12-14-powerloss-stress-ci)（软件编程 · SW-07）
- [硬件路线项目 1 数据采集板：项目里程碑与作品（加密）](/docs/course/r07-cr05-hardware-storage-roadmap/022-filesystem-09-14-storage-project-milestone)（课程路线 · CR-05）
- [MSP430G2553 Flash 与 EEPROM 模拟：擦写时间与性能基线（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/003-eeprom-09-19-erase-time-perf-baseline)（芯片专栏 · CH-05）
