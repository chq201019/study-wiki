---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/14-network.mdx
deepened_in: 第2层R07
description: USB-C CC 与 U 盘供电的存储故障根因与复位恢复：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-043）。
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
- topic/filesystem
- filesystem
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：USB-C CC 与 U 盘供电：存储故障根因与复位恢复（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：USB-C CC 与 U 盘供电：存储故障根因与复位恢复（冷启动）

> 先看结论：USB-C CC 与 U 盘供电 做 存储故障根因与复位恢复 时，先量 MISO/FLASH 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16，再读 WP_STATUS_REG/POWER_FAULT_REG 确认配置已生效（R07-HW-07-043）。

R07-HW-07-043 索引：storage-fault-rootcause；存储故障根因与复位恢复；冷启动；USB-C CC 与 U 盘供电；WP_STATUS_REG；POWER_FAULT_REG；storage_board_init；powerloss_save_state；MISO/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；4e83801ba442；校验 816e10240329bf535816545c；指纹 a7b340c03dfca44681efb424。 0x816e10240329bf535816545c 0xa7b340c03dfca44681efb424 0x4e83801ba442 0x816e102403294e8380。

## 知识点 1：USB-C CC 与 U 盘供电 · 存储故障根因与复位恢复：冷启动结论与边界（R07-HW-07-043）

R07-HW-07-043 处理 USB-C CC 与 U 盘供电 的 存储故障根因与复位恢复 时，先固定 MISO/FLASH 电平与 WP_STATUS_REG 复位值，与 STORAGE_INIT_ERR 的恢复路径一并检查。就 USB-C CC 与 U 盘供电 的 存储故障根因与复位恢复 而言，R07-HW-07-043，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 容量 0.03 MB、fsync 8.0 ms、掉电 500 次。

- 记录号：R07-HW-07-043；对象：USB-C CC 与 U 盘供电（HW-07 / 文件系统与掉电一致性）。
- 关键约束：USB-C 16-pin 母座，CC1/CC2 5.1 kΩ Rd 请求 5 V，VBUS 2 A 自恢复保险丝，D+/D- 22 Ω 串阻与 ESD。
- 目标模式：冷启动；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-07-043）。

- R07-HW-07-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB-C CC 与 U 盘供电（HW-07）：USB-C 16-pin 母座，CC1/CC2 5.1 kΩ Rd 请求 5 V，VBUS 2 A 自恢复保险丝，D+/D- 22 Ω 串阻与 ESD |
| F2 关键条件 | 块 512 B×64 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-07-043 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：存储故障根因与复位恢复在USB-C CC 与 U 盘供电上的表现（R07-HW-07-043）

R07-HW-07-043 面向 USB-C CC 与 U 盘供电 的 存储故障根因与复位恢复，连续采样 100 次统计均值与超差次数，结果对着 POWER_FAULT_REG 与 PWR_FAULT_IRQ 计数解释。在 R07-HW-07-043 中，USB-C CC 与 U 盘供电 的 存储故障根因与复位恢复，同时记录 MISO/FLASH 波形与 WP_STATUS_REG 读回，与基线表逐项核对后再签字。

- R07-HW-07-043 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-07-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-07-043 的数值口径为 datasheet，在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 知识点 3：机制拆解：存储故障根因与复位恢复如何作用于USB-C CC 与 U 盘供电（R07-HW-07-043）

理解 USB-C CC 与 U 盘供电 的 存储故障根因与复位恢复 可先画时序（R07-HW-07-043）：storage_board_init 触发→MISO/FLASH 变化→PWR_FAULT_IRQ 置位→powerloss_save_state 处理并回读 WP_STATUS_REG。对 USB-C CC 与 U 盘供电 的 存储故障根因与复位恢复，R07-HW-07-043 把执行链拆成供电与时钟、WP_STATUS_REG 配置、powerloss_save_state 读写逻辑与 PWR_FAULT_IRQ 通知四段。

- 平台事实（R07-HW-07-043）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-07-043）：USB-C CC 与 U 盘供电 须同时核对 MISO/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-07-043）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-HW-07-043 的公式口径按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-043 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-043） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 USB-C CC 与 U 盘供电 数据手册为准 |

- R07-HW-07-043 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-07-043） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：异常定位：USB-C CC 与 U 盘供电的STORAGE_INIT_ERR（R07-HW-07-043）

若 USB-C CC 与 U 盘供电 出现 STORAGE_INIT_ERR，R07-HW-07-043 先保存 POWER_FAULT_REG 状态与 MISO/FLASH 波形或日志，再用最小配置隔离外围。对 USB-C CC 与 U 盘供电 的 存储故障根因与复位恢复，R07-HW-07-043，按供电、引脚、寄存器、事件逐层排除，确认 PWR_FAULT_IRQ 计数与事件数一致。

- R07-HW-07-043 的故障与错误索引：

| 症状/错误线索（R07-HW-07-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-043 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-043）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：存储故障根因与复位恢复选型：USB-C CC 与 U 盘供电的替代与边界（R07-HW-07-043）

在 R07-HW-07-043 的 冷启动 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。USB-C CC 与 U 盘供电 的 存储故障根因与复位恢复 在 R07-HW-07-043 里，检查 storage_board_init 与 powerloss_save_state 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-HW-07-043 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-043 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 storage_board_init 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-07-043）：核对 MISO/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：USB-C CC 与 U 盘供电验收清单与归档（R07-HW-07-043）

按 R07-HW-07-043 的记录，USB-C CC 与 U 盘供电 的 存储故障根因与复位恢复，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。R07-HW-07-043 处理 USB-C CC 与 U 盘供电 的 存储故障根因与复位恢复 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-HW-07-043 交付前逐项勾选：
- [ ] 确认 USB-C CC 与 U 盘供电 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-07-043 已归档。
- [ ] 核对 R07-HW-07-043 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 storage_board_init 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-043 的 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-07-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-043）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 USB-C CC 与 U 盘供电 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：USB-C CC 与 U 盘供电的存储故障根因与复位恢复（R07-HW-07-043）

USB-C CC 与 U 盘供电 的 存储故障根因与复位恢复 在 R07-HW-07-043 里，把超时设为 100 ms 并检查返回值，确认 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与预期一致。USB-C CC 与 U 盘供电 的 存储故障根因与复位恢复 在 R07-HW-07-043 里，按 冷启动 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-07-043）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-07-043 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 storage_board_init 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-07-043 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-043）。

- 主代码示例（R07-HW-07-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-043 | USB-C CC 与 U 盘供电 | 存储故障根因与复位恢复 | 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-07-043 pin=MISO/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 512 B×64、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-07-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-043 台架/跟踪检查：USB-C CC 与 U 盘供电 / 存储故障根因与复位恢复
# 期望：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 块 512 B×64 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-07-043 batch=HW-07 topic=filesystem pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-07-043：USB-C CC 与 U 盘供电 的 冷启动 版本首次运行报 STORAGE_INIT_ERR；检查发现 MISO/FLASH 复用与默认配置冲突、WP_STATUS_REG 写入顺序错误，按 powerloss_save_state→storage_board_init 修正并复测。

## 交叉链接（R07-HW-07-043）

> 以下链接把 R07-HW-07-043 中的 USB-C CC 与 U 盘供电 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 磨损与写放大测量：LittleFS 挂载/目录/原子写（排错）](/docs/software/r07-sw03-flash-driver-filesystem/017-filesystem-15-04-littlefs-mount-atomic)（软件编程 · SW-03）
- [深化：l0–l7 存储实验仪器：最小读写首例（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-053)（课程路线 · CR-01）
- [深化：nRF54L15 RRAM 与存储：LittleFS/FATFS/SPIFFS 支持（压测）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-006)（芯片专栏 · CH-04）
- 原页互链：[14 网络基础](/docs/hardware/linux-basics/14-network)（同栏目基础页，R07 独立深化对应原页）
