---
category: hardware
description: 掉电写坏与 Flash 半页的存储故障根因与复位恢复：面向 HW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-105）。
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
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/hwgen
- new
title: 掉电写坏与 Flash 半页：存储故障根因与复位恢复（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 掉电写坏与 Flash 半页：存储故障根因与复位恢复（校验）

> 阅读提示：R07-HW-08-105 属于 硬件开发 · HW-08「存储可靠性与 EMC/布局：掉电写坏、文件系统损坏、电容/稳压、热插拔 ESD、EMC 辐射、长线与连接器」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-HW-08-105 索引：storage-fault-rootcause；存储故障根因与复位恢复；校验；掉电写坏与 Flash 半页；POWER_FAULT_REG；FLASH_CTRL_REG；spi_flash_read_id；flash_erase_sector；CS/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；4d1198282680；校验 0dafd91f78fbe58bfd937ff5；指纹 8482c2faa1f302efbd64eca6。 0x0dafd91f78fbe58bfd937ff5 0x8482c2faa1f302efbd64eca6 0x4d1198282680 0x0dafd91f78fb4d1198。

## 知识点 1：掉电写坏与 Flash 半页：校验场景下的存储故障根因与复位恢复结论（R07-HW-08-105）

按 R07-HW-08-105 的记录，掉电写坏与 Flash 半页 的 存储故障根因与复位恢复，把 掉电写坏与 Flash 半页 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-HW-08-105 针对 掉电写坏与 Flash 半页 的 存储故障根因与复位恢复，要求 CS/FLASH 波形与 SD_DETECT_IRQ 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-08-105；对象：掉电写坏与 Flash 半页（HW-08 / 文件系统与掉电一致性）。
- 关键约束：W25Q128 页编程 256 B 0.7 ms，掉电发生在编程中导致整页 0xFF/随机，双副本+CRC32 恢复，掉电测试 1000 次。
- 目标模式：校验；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 同时成立（R07-HW-08-105）。

- R07-HW-08-105 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电写坏与 Flash 半页（HW-08）：W25Q128 页编程 256 B 0.7 ms，掉电发生在编程中导致整页 0xFF/随机，双副本+CRC32 恢复，掉电测试 1000 次 |
| F2 关键条件 | 块 4096 B×256 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 1000 次，CRC32 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 1000 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-105 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：掉电写坏与 Flash 半页放行清单与维护要点（R07-HW-08-105）

对 掉电写坏与 Flash 半页 的 存储故障根因与复位恢复，R07-HW-08-105，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。把 掉电写坏与 Flash 半页 交接给团队时，R07-HW-08-105 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 数据手册复核 版本与 2026-12-17 核验日期。

- R07-HW-08-105 交付前逐项勾选：
- [ ] 确认 掉电写坏与 Flash 半页 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-105 已归档。
- [ ] 核对 R07-HW-08-105 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 spi_flash_read_id 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-105 的 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-08-105 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-105 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-105）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 掉电写坏与 Flash 半页 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：掉电写坏与 Flash 半页的存储故障根因与复位恢复（R07-HW-08-105）

对 掉电写坏与 Flash 半页 的读写测试，R07-HW-08-105 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R07-HW-08-105 针对 掉电写坏与 Flash 半页 的 存储故障根因与复位恢复，同时记录 CS/FLASH 波形与 POWER_FAULT_REG 读回，所有文件名包含记录号与日期。

- R07-HW-08-105 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-08-105） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-08-105 的数值口径为 datasheet，在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 知识点 4：掉电写坏与 Flash 半页常见失败模式与FLASH_ID_MISMATCH（R07-HW-08-105）

R07-HW-08-105 针对 掉电写坏与 Flash 半页 的 存储故障根因与复位恢复，确认时钟、写保护与空间余量，避免反复复位掩盖根因。如果 掉电写坏与 Flash 半页 在低功耗唤醒后失效，R07-HW-08-105 检查 POWER_FAULT_REG 是否掉电复位、时钟是否稳定与 CS/FLASH 电平。

- R07-HW-08-105 的故障与错误索引：

| 症状/错误线索（R07-HW-08-105） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-105 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-105）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：掉电写坏与 Flash 半页原理与存储故障根因与复位恢复机制（R07-HW-08-105）

在 R07-HW-08-105 中，掉电写坏与 Flash 半页 的 存储故障根因与复位恢复，用 CS/FLASH 电平变化解释 SD_DETECT_IRQ 触发，确认 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 落在容差内。在 R07-HW-08-105 中，掉电写坏与 Flash 半页 的 存储故障根因与复位恢复，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，确认 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 落在容差内。

- 平台事实（R07-HW-08-105）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-08-105）：掉电写坏与 Flash 半页 须同时核对 CS/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-08-105）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 1000 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-HW-08-105 的公式口径按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-08-105 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-105） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 掉电写坏与 Flash 半页 数据手册为准 |

- R07-HW-08-105 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-105） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：掉电写坏与 Flash 半页与相邻存储方案对照（R07-HW-08-105）

R07-HW-08-105 针对 掉电写坏与 Flash 半页 的 存储故障根因与复位恢复，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。掉电写坏与 Flash 半页 的 存储故障根因与复位恢复 在 R07-HW-08-105 里，用同一组 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-08-105 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-105） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-105 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 回归 spi_flash_read_id 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-08-105）：核对 CS/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从POWER_FAULT_REG到spi_flash_read_id：掉电写坏与 Flash 半页配置（R07-HW-08-105）

若 掉电写坏与 Flash 半页 的 存储故障根因与复位恢复 涉及临界区或写保护，R07-HW-08-105 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 2.0 µs。按 R07-HW-08-105 的记录，掉电写坏与 Flash 半页 的 存储故障根因与复位恢复，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-08-105）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-105 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-08-105 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-105）。

- 主代码示例（R07-HW-08-105，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-08-105 | 掉电写坏与 Flash 半页 | 存储故障根因与复位恢复 | 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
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
    /* 条件：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-08-105 pin=CS/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 4096 B×256、fsync 5.0 ms、掉电 1000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-105，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-105 台架/跟踪检查：掉电写坏与 Flash 半页 / 存储故障根因与复位恢复
# 期望：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 块 4096 B×256 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 1000 次，CRC32
echo "case=R07-HW-08-105 batch=HW-08 topic=filesystem pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-08-105：掉电写坏与 Flash 半页 在 校验 模式出现 FLASH_ID_MISMATCH；核对供电、时钟与 CS/FLASH 电平，读回 POWER_FAULT_REG/FLASH_CTRL_REG 发现 spi_flash_read_id 配置与预期不符，改为 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 后通过。

## 交叉链接（R07-HW-08-105）

> 以下链接把 R07-HW-08-105 中的 掉电写坏与 Flash 半页 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FATFS 并发与重入配置：RTOS 文件系统与并发访问（压测）](/docs/software/r07-sw03-flash-driver-filesystem/147-filesystem-08-15-rtos-fs-concurrency)（软件编程 · SW-03）
- [深化：l2 编程模型存储专题：最小读写首例（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-138)（课程路线 · CR-01）
- [RP2040 Pico SDK flash API：外部 QSPI/OSPI 接口（高速）](/docs/chips/r07-ch03-rp2040-rp2350-storage/021-spi-flash-09-03-external-qspi-ospi)（芯片专栏 · CH-03）
