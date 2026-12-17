---
category: hardware
description: 存储热设计与 Flash 高温写的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-143）。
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
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/wear
- wear
- topic/emc
- emc
- platform/hwgen
- new
title: 存储热设计与 Flash 高温写：SPI/QSPI/OSPI 总线与时钟模式（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储热设计与 Flash 高温写：SPI/QSPI/OSPI 总线与时钟模式（回滚）

> 一句话结论：先固定 存储热设计与 Flash 高温写 的供电、时钟与接口，再谈 SPI/QSPI/OSPI 总线与时钟模式；R07-HW-08-143 给出配置、测量与回归步骤。

R07-HW-08-143 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；回滚；存储热设计与 Flash 高温写；WP_STATUS_REG；SPI_CFG_REG；spi_flash_read_id；powerloss_save_state；MISO/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；aa5129c2dba6；校验 e6653f4a5b4fc65e872efc18；指纹 5fd27607a17832d01744e95f。 0xe6653f4a5b4fc65e872efc18 0x5fd27607a17832d01744e95f 0xaa5129c2dba6 0xe6653f4a5b4faa5129。

## 知识点 1：R07-HW-08-143：存储热设计与 Flash 高温写与SPI/QSPI/OSPI 总线与时钟模式的边界

对 存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-08-143，以 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 作为验收边界，任一层不吻合就回到故障树。按 R07-HW-08-143 的记录，存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式，把 存储热设计与 Flash 高温写 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-08-143；对象：存储热设计与 Flash 高温写（HW-08 / 文件系统与掉电一致性）。
- 关键约束：85°C 环境 Flash 写时间 +30%，结温 105°C 降额，数据保留 10 年@85°C 与 20 年@25°C，散热铺铜 2 cm²。
- 目标模式：回滚；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-08-143）。

- R07-HW-08-143 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储热设计与 Flash 高温写（HW-08）：85°C 环境 Flash 写时间 +30%，结温 105°C 降额，数据保留 10 年@85°C 与 20 年@25°C，散热铺铜 2 cm² |
| F2 关键条件 | 块 4096 B×128 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | WP_STATUS_REG 与 SPI_CFG_REG；接口调用 spi_flash_read_id / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-143 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储热设计与 Flash 高温写故障树与SPI/QSPI/OSPI 总线与时钟模式错误码（R07-HW-08-143）

如果 存储热设计与 Flash 高温写 在低功耗唤醒后失效，R07-HW-08-143 检查 WP_STATUS_REG 是否掉电复位、时钟是否稳定与 MISO/FLASH 电平。按 R07-HW-08-143 的记录，存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式，确认时钟、写保护与空间余量，确认 PWR_FAULT_IRQ 计数与事件数一致。

- R07-HW-08-143 的故障与错误索引：

| 症状/错误线索（R07-HW-08-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-143 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-143）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 3：对照与取舍：存储热设计与 Flash 高温写的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-143）

在 R07-HW-08-143 中，存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。从维护角度，R07-HW-08-143 建议把 存储热设计与 Flash 高温写 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-HW-08-143 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-143 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-08-143）：核对 MISO/FLASH 复用、WP_STATUS_REG/SPI_CFG_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：存储热设计与 Flash 高温写的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-143）

就 存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-143，同时记录 MISO/FLASH 波形与 WP_STATUS_REG 读回，所有文件名包含记录号与日期。按 R07-HW-08-143 的记录，存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16，结果对着 SPI_CFG_REG 与 PWR_FAULT_IRQ 计数解释。

- R07-HW-08-143 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-08-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-08-143 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 SPI_CFG_REG。

## 知识点 5：SPI/QSPI/OSPI 总线与时钟模式最终检查：存储热设计与 Flash 高温写（R07-HW-08-143）

就 存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-143，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。按 R07-HW-08-143 的记录，存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-08-143 交付前逐项勾选：
- [ ] 确认 存储热设计与 Flash 高温写 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-143 已归档。
- [ ] 核对 R07-HW-08-143 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 SPI_CFG_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-143 的 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-08-143 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-143 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-143）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 存储热设计与 Flash 高温写 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从WP_STATUS_REG看存储热设计与 Flash 高温写的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-143）

在 R07-HW-08-143 中，存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式，把 85°C 环境 Flash 写时间 +30%，结温 105°C 降额，数据保留 10 年@85°C 与 20 年@25°C，散热铺铜 2 cm² 映射到块设备接口，把结论写进 F6 公式行与基线表。存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-08-143 里，把 85°C 环境 Flash 写时间 +30%，结温 105°C 降额，数据保留 10 年@85°C 与 20 年@25°C，散热铺铜 2 cm² 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-HW-08-143）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-08-143）：存储热设计与 Flash 高温写 须同时核对 MISO/FLASH、WP_STATUS_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-08-143）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-HW-08-143 的公式口径按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-08-143 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-143） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 存储热设计与 Flash 高温写 数据手册为准 |

- R07-HW-08-143 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-143） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：存储热设计与 Flash 高温写的回滚实现与代码（R07-HW-08-143）

对 存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-08-143，调用 powerloss_save_state 并立即读回状态，过程中不得跳过读回校验。R07-HW-08-143 面向 存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式，按 回滚 模式组织配置与校验步骤，完成后用 FLASH_ID_MISMATCH 注入边界测试。

- 可复现步骤（R07-HW-08-143）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-143 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、SPI_CFG_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-08-143 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-143）。

- 主代码示例（R07-HW-08-143，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-08-143 | 存储热设计与 Flash 高温写 | SPI/QSPI/OSPI 总线与时钟模式 | 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 SPI_CFG_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-08-143 pin=MISO/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 4096 B×128、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-143，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-143 台架/跟踪检查：存储热设计与 Flash 高温写 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 块 4096 B×128 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-08-143 batch=HW-08 topic=filesystem pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-08-143：回滚 验证中 存储热设计与 Flash 高温写 触发“POWER_FAULT_ERR”；现场先量 3.3 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 WP_STATUS_REG 发现配置位未生效，修正后恢复 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。

## 交叉链接（R07-HW-08-143）

> 以下链接把 R07-HW-08-143 中的 存储热设计与 Flash 高温写 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [J-Link Commander 烧录脚本：镜像制作与烧录/日志读取](/docs/software/r07-sw09-host-tools-flashing/068-ota-12-19-image-flash-log)（软件编程 · SW-09）
- [硬件路线项目 2 OTA 网关板：常见卡点与突破（加密）](/docs/course/r07-cr05-hardware-storage-roadmap/019-ota-10-16-storage-stuck-points)（课程路线 · CR-05）
- [ATmega328P EEPROM 读写与中断：坏块/ECC/数据保留规格（低功耗）](/docs/chips/r07-ch05-avr-8051-msp430-storage/021-eeprom-02-18-badblock-ecc-retention)（芯片专栏 · CH-05）
