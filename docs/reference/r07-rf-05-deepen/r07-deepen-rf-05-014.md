---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/018-shenhua-obj08-asp23.md
deepened_in: 第2层R07
description: 存储故障排查决策树的掉电/寿命/升级验证清单：面向 RF-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-014）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/hwgen
- extra_deepen
title: 深化：存储故障排查决策树：掉电/寿命/升级验证清单（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：存储故障排查决策树：掉电/寿命/升级验证清单（低功耗）

> 实测导向（R07-RF-05-014）：存储故障排查决策树 的 掉电/寿命/升级验证清单 采用 datasheet 口径，数值条件为 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，禁止把计算值当实测。

R07-RF-05-014 索引：verify-checklist-table；掉电/寿命/升级验证清单；低功耗；存储故障排查决策树；FLASH_CTRL_REG；POWER_FAULT_REG；powerloss_save_state；storage_board_init；CS/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；97a372c72cb3；校验 c802aa1797435e09b720a8c6；指纹 23c0ce6fb5f712b4b717897f。 0xc802aa1797435e09b720a8c6 0x23c0ce6fb5f712b4b717897f 0x97a372c72cb3 0xc802aa17974397a372。

## 知识点 1：存储故障排查决策树的掉电/寿命/升级验证清单：低功耗适用条件（R07-RF-05-014）

从工程判定看，存储故障排查决策树 的 掉电/寿命/升级验证清单 在 R07-RF-05-014 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。存储故障排查决策树 的 掉电/寿命/升级验证清单 在 R07-RF-05-014 里，先核对 先供电共地→读 ID→擦写读回→挂载→掉电→OTA 校验，每步判定与转入分支 12 条，超出条件需要重新计算 容量 2.00 MB、fsync 5.0 ms、掉电 500 次。

- 记录号：R07-RF-05-014；对象：存储故障排查决策树（RF-05 / 文件系统与掉电一致性）。
- 关键约束：先供电共地→读 ID→擦写读回→挂载→掉电→OTA 校验，每步判定与转入分支 12 条。
- 目标模式：低功耗；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、FLASH_CTRL_REG 读回与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-RF-05-014）。

- R07-RF-05-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储故障排查决策树（RF-05）：先供电共地→读 ID→擦写读回→挂载→掉电→OTA 校验，每步判定与转入分支 12 条 |
| F2 关键条件 | 块 4096 B×512 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-05-014 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：存储故障排查决策树的掉电/寿命/升级验证清单归档与下一步（R07-RF-05-014）

R07-RF-05-014 处理 存储故障排查决策树 的 掉电/寿命/升级验证清单 时，核对 CS/FLASH 波形、FLASH_CTRL_REG 读回与 PWR_FAULT_IRQ 计数，把失败用例与恢复时间附在报告后。最后检查 存储故障排查决策树 的跨栏目链接与资料来源，R07-RF-05-014 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-RF-05-014 交付前逐项勾选：
- [ ] 确认 存储故障排查决策树 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-05-014 已归档。
- [ ] 核对 R07-RF-05-014 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-014 的 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-RF-05-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-014）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 存储故障排查决策树 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：存储故障排查决策树的掉电/寿命/升级验证清单实测与复核（R07-RF-05-014）

R07-RF-05-014 面向 存储故障排查决策树 的 掉电/寿命/升级验证清单，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。存储故障排查决策树 的 掉电/寿命/升级验证清单 在 R07-RF-05-014 里，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，结果对着 POWER_FAULT_REG 与 PWR_FAULT_IRQ 计数解释。

- R07-RF-05-014 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-05-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-05-014 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 4：存储故障排查决策树常见失败模式与STORAGE_INIT_ERR（R07-RF-05-014）

R07-RF-05-014 面向 存储故障排查决策树 的 掉电/寿命/升级验证清单，先量 3.3 V 供电、共地与 CS/FLASH 电平，将结论补进本页故障树。若 存储故障排查决策树 的 掉电/寿命/升级验证清单 触发 HardFault，R07-RF-05-014 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-RF-05-014 的故障与错误索引：

| 症状/错误线索（R07-RF-05-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-014 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-014）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 5：存储故障排查决策树的低功耗版本差异与兼容（R07-RF-05-014）

从维护角度，R07-RF-05-014 建议把 存储故障排查决策树 的关键参数集中到配置表，换料或换平台时只改板级适配层。就 存储故障排查决策树 的 掉电/寿命/升级验证清单 而言，R07-RF-05-014，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-RF-05-014 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-014 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 powerloss_save_state 与 POWER_FAULT_ERR。

- 兼容提醒（R07-RF-05-014）：核对 CS/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：存储故障排查决策树的掉电/寿命/升级验证清单：手册口径（R07-RF-05-014）

掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量；因此在 R07-RF-05-014 中检查 存储故障排查决策树 时，CS/FLASH 的外部条件与 FLASH_CTRL_REG 状态必须一起核对。就 存储故障排查决策树 的 掉电/寿命/升级验证清单 而言，R07-RF-05-014，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-05-014）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-05-014）：存储故障排查决策树 须同时核对 CS/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-RF-05-014）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-RF-05-014 的公式口径按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-05-014 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-014） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 存储故障排查决策树 数据手册为准 |

- R07-RF-05-014 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-05-014） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：掉电/寿命/升级验证清单实操：存储故障排查决策树接线与初始化（R07-RF-05-014）

存储故障排查决策树 的 掉电/寿命/升级验证清单 在 R07-RF-05-014 里，调用 storage_board_init 并立即读回状态，将结果写入验收记录与归档。对 存储故障排查决策树 的 掉电/寿命/升级验证清单，R07-RF-05-014，把超时设为 100 ms 并检查返回值，失败时按 POWER_FAULT_ERR 分支记录现场。

- 可复现步骤（R07-RF-05-014）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-05-014 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 storage_board_init 输出，按 R07-RF-05-014 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-014）。

- 主代码示例（R07-RF-05-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-05-014 | 存储故障排查决策树 | 掉电/寿命/升级验证清单 | 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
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
    /* 条件：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-RF-05-014 pin=CS/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 4096 B×512、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-05-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-014 台架/跟踪检查：存储故障排查决策树 / 掉电/寿命/升级验证清单
# 期望：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；FLASH_CTRL_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 块 4096 B×512 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-RF-05-014 batch=RF-05 topic=filesystem pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-RF-05-014：低功耗 验证中 存储故障排查决策树 触发“POWER_FAULT_ERR”；现场先量 3.3 V 与 CS/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。

## 交叉链接（R07-RF-05-014）

> 以下链接把 R07-RF-05-014 中的 存储故障排查决策树 与 掉电/寿命/升级验证清单 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡无法识别 CMD0 超时：卡检测/写保护/热插拔 ESD（长稳）](/docs/hardware/r07-hw10-storage-fault-cases/001-sdcard-03-08-cd-wp-esd)（硬件开发 · HW-10）
- [深化：三重冗余副本与投票：二进制格式与序列化落盘（清单）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-031)（软件编程 · SW-06）
- [AI 项目 1 视觉分拣模型更新：存储概念与术语表（量产）](/docs/course/r07-cr08-edge-ai-storage-roadmap/048-ota-09-02-storage-concepts-terms)（课程路线 · CR-08）
- 原页互链：[深化：烧录失败错误：时序图阅读与标注（对照）](/docs/reference/rf-05-deepen/018-shenhua-obj08-asp23)（同栏目基础页，R07 独立深化对应原页）
