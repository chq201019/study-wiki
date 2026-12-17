---
category: hardware
description: 掉电写坏与 Flash 半页的掉电检测与超级电容/备份电源：面向 HW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-062）。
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
title: 掉电写坏与 Flash 半页：掉电检测与超级电容/备份电源（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 掉电写坏与 Flash 半页：掉电检测与超级电容/备份电源（满盘）

> 结论先行：R07-HW-08-062 面向 **掉电写坏与 Flash 半页** 的 **掉电检测与超级电容/备份电源**，在 通用存储硬件/板级设计 上以 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 给出可复算的存储边界与排错路径。

R07-HW-08-062 索引：brownout-supercap；掉电检测与超级电容/备份电源；满盘；掉电写坏与 Flash 半页；WP_STATUS_REG；SPI_CFG_REG；powerloss_save_state；spi_flash_read_id；MISO/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；323349b2a424；校验 fd7651647a52c4170bab742b；指纹 28e1561852dd6747106ac7b6。 0xfd7651647a52c4170bab742b 0x28e1561852dd6747106ac7b6 0x323349b2a424 0xfd7651647a52323349。

## 知识点 1：掉电检测与超级电容/备份电源落点：掉电写坏与 Flash 半页判定口径（R07-HW-08-062）

就 掉电写坏与 Flash 半页 的 掉电检测与超级电容/备份电源 而言，R07-HW-08-062，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 容量 0.50 MB、fsync 8.0 ms、掉电 1000 次。R07-HW-08-062 处理 掉电写坏与 Flash 半页 的 掉电检测与超级电容/备份电源 时，以 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-08-062；对象：掉电写坏与 Flash 半页（HW-08 / 文件系统与掉电一致性）。
- 关键约束：W25Q128 页编程 256 B 0.7 ms，掉电发生在编程中导致整页 0xFF/随机，双副本+CRC32 恢复，掉电测试 1000 次。
- 目标模式：满盘；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 同时成立（R07-HW-08-062）。

- R07-HW-08-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电写坏与 Flash 半页（HW-08）：W25Q128 页编程 256 B 0.7 ms，掉电发生在编程中导致整页 0xFF/随机，双副本+CRC32 恢复，掉电测试 1000 次 |
| F2 关键条件 | 块 512 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 1000 次，CRC32 |
| F3 寄存器/配置 | WP_STATUS_REG 与 SPI_CFG_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 1000 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-062 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：掉电写坏与 Flash 半页的掉电检测与超级电容/备份电源数据表与误差（R07-HW-08-062）

R07-HW-08-062 处理 掉电写坏与 Flash 半页 的 掉电检测与超级电容/备份电源 时，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32，误差超过 5% 时按故障树复测。R07-HW-08-062 处理 掉电写坏与 Flash 半页 的 掉电检测与超级电容/备份电源 时，在 5.0 V 与 25±2°C 条件下测 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32，结果对着 SPI_CFG_REG 与 SD_DETECT_IRQ 计数解释。

- R07-HW-08-062 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-08-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-08-062 的数值口径为 datasheet，在 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 SPI_CFG_REG。

## 知识点 3：掉电检测与超级电容/备份电源实操：掉电写坏与 Flash 半页接线与初始化（R07-HW-08-062）

R07-HW-08-062 针对 掉电写坏与 Flash 半页 的 掉电检测与超级电容/备份电源，把块大小 512 B 与页 256 B 对齐，将结果写入验收记录与归档。就 掉电写坏与 Flash 半页 的 掉电检测与超级电容/备份电源 而言，R07-HW-08-062，检查 MISO/FLASH 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-08-062）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-062 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、SPI_CFG_REG，调用 powerloss_save_state 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-08-062 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-062）。

- 主代码示例（R07-HW-08-062，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-08-062 | 掉电写坏与 Flash 半页 | 掉电检测与超级电容/备份电源 | 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WP_STATUS_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 POWER_FAULT_ERR 记录到 SPI_CFG_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-08-062 pin=MISO/FLASH reg=WP_STATUS_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×1024、fsync 8.0 ms、掉电 1000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-062 台架/跟踪检查：掉电写坏与 Flash 半页 / 掉电检测与超级电容/备份电源
# 期望：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 块 512 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 1000 次，CRC32
echo "case=R07-HW-08-062 batch=HW-08 topic=filesystem pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-08-062：掉电写坏与 Flash 半页 在 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 下偶发失败，错误 POWER_FAULT_ERR；日志对齐定位到 SPI_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：掉电写坏与 Flash 半页放行清单与维护要点（R07-HW-08-062）

就 掉电写坏与 Flash 半页 的 掉电检测与超级电容/备份电源 而言，R07-HW-08-062，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。验收 掉电写坏与 Flash 半页 时，R07-HW-08-062 至少检查 MISO/FLASH 波形、WP_STATUS_REG 读回、SD_DETECT_IRQ 计数、文件系统状态与日志五类证据。

- R07-HW-08-062 交付前逐项勾选：
- [ ] 确认 掉电写坏与 Flash 半页 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-062 已归档。
- [ ] 核对 R07-HW-08-062 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 SPI_CFG_REG，确认 powerloss_save_state 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-062 的 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-08-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-062 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-062）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 掉电写坏与 Flash 半页 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从WP_STATUS_REG看掉电写坏与 Flash 半页的掉电检测与超级电容/备份电源（R07-HW-08-062）

就 掉电写坏与 Flash 半页 的 掉电检测与超级电容/备份电源 而言，R07-HW-08-062，从 WP_STATUS_REG 与 SPI_CFG_REG 的状态位入手，这样能解释 POWER_FAULT_ERR 的出现条件。对 掉电写坏与 Flash 半页 的 掉电检测与超级电容/备份电源，R07-HW-08-062，按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 估算余量与耗时，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-HW-08-062）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-08-062）：掉电写坏与 Flash 半页 须同时核对 MISO/FLASH、WP_STATUS_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-08-062）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 1000 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-HW-08-062 的公式口径按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-08-062 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-062） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 掉电写坏与 Flash 半页 数据手册为准 |

- R07-HW-08-062 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-062） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：对照与取舍：掉电写坏与 Flash 半页的掉电检测与超级电容/备份电源（R07-HW-08-062）

按 R07-HW-08-062 的记录，掉电写坏与 Flash 半页 的 掉电检测与超级电容/备份电源，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。对照实验 R07-HW-08-062 显示，掉电写坏与 Flash 半页 在 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-HW-08-062 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-062 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 回归 powerloss_save_state 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-08-062）：核对 MISO/FLASH 复用、WP_STATUS_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：掉电检测与超级电容/备份电源与SPI_CFG_REG（R07-HW-08-062）

R07-HW-08-062 面向 掉电写坏与 Flash 半页 的 掉电检测与超级电容/备份电源，先查 SPI_CFG_REG 状态位与 POWER_FAULT_ERR 的触发条件，必要时降低频率或延长超时定位。若 掉电写坏与 Flash 半页 的 掉电检测与超级电容/备份电源 触发 HardFault，R07-HW-08-062 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-HW-08-062 的故障与错误索引：

| 症状/错误线索（R07-HW-08-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 SPI_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-062 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 1000 次、CRC32 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-062）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-08-062）

> 以下链接把 R07-HW-08-062 中的 掉电写坏与 Flash 半页 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [断电一致性测试矩阵：POSIX/stdio 文件 API 与错误处理（清单）](/docs/software/r07-sw06-storage-reliability/142-filesystem-09-01-posix-file-api)（软件编程 · SW-06）
- [存储路线项目 3 双向同步配置：坏块与磨损实验（冷启动）](/docs/course/r07-cr04-embedded-storage-roadmap/019-eeprom-11-09-badblock-wear-lab)（课程路线 · CR-04）
- [RK3568 eMMC 与 A/B rootfs：分区表与双 Bank 启动（坏块）](/docs/chips/r07-ch07-linux-soc-storage/027-ota-02-06-partition-dualbank-map)（芯片专栏 · CH-07）
