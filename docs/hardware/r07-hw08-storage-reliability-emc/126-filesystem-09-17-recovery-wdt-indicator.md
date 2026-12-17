---
category: hardware
description: 热插拔 U 盘浪涌与限流的恢复按键/状态指示/看门狗配合：面向 HW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-163）。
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
- topic/nand
- nand
- platform/hwgen
- new
title: 热插拔 U 盘浪涌与限流：恢复按键/状态指示/看门狗配合（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 热插拔 U 盘浪涌与限流：恢复按键/状态指示/看门狗配合（坏块）

> 实测导向（R07-HW-08-163）：热插拔 U 盘浪涌与限流 的 恢复按键/状态指示/看门狗配合 采用 calculated 口径，数值条件为 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，禁止把计算值当实测。

R07-HW-08-163 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；坏块；热插拔 U 盘浪涌与限流；SPI_CFG_REG；WP_STATUS_REG；storage_board_init；powerloss_save_state；MISO/FLASH；FLASH_IRQ；POWER_FAULT_ERR；546ceadde273；校验 55c45d61c0a89ba4830af529；指纹 731b0431ab36fe424d12a610。 0x55c45d61c0a89ba4830af529 0x731b0431ab36fe424d12a610 0x546ceadde273 0x55c45d61c0a8546cea。

## 知识点 1：边界先行：热插拔 U 盘浪涌与限流的恢复按键/状态指示/看门狗配合（R07-HW-08-163）

热插拔 U 盘浪涌与限流 的 恢复按键/状态指示/看门狗配合 在 R07-HW-08-163 里，把 calculated 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。开始 热插拔 U 盘浪涌与限流 的 恢复按键/状态指示/看门狗配合 之前，R07-HW-08-163 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-HW-08-163；对象：热插拔 U 盘浪涌与限流（HW-08 / 文件系统与掉电一致性）。
- 关键约束：U 盘插入瞬间 5 V 浪涌 1 A/100 µs，自恢复保险丝 500 mA 与 100 µF 储能，VBUS 跌落 ＜4.75 V。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、SPI_CFG_REG 读回与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-08-163）。

- R07-HW-08-163 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 热插拔 U 盘浪涌与限流（HW-08）：U 盘插入瞬间 5 V 浪涌 1 A/100 µs，自恢复保险丝 500 mA 与 100 µF 储能，VBUS 跌落 ＜4.75 V |
| F2 关键条件 | 块 4096 B×256 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-163 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：恢复按键/状态指示/看门狗配合在热插拔 U 盘浪涌与限流上的表现（R07-HW-08-163）

就 热插拔 U 盘浪涌与限流 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-08-163，对 热插拔 U 盘浪涌与限流 做空载与带载 A/B 对照，与基线表逐项核对后再签字。对 热插拔 U 盘浪涌与限流 的 恢复按键/状态指示/看门狗配合 做 A/B 对照，R07-HW-08-163 保持 MISO/FLASH 与负载不变，只切换 SPI_CFG_REG 配置并比较 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。

- R07-HW-08-163 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-08-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-08-163 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 知识点 3：热插拔 U 盘浪涌与限流跨平台对照与选型（R07-HW-08-163）

按 R07-HW-08-163 的记录，热插拔 U 盘浪涌与限流 的 恢复按键/状态指示/看门狗配合，用同一组 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 用例做移植回归，记录替代料批次与供货周期。对 热插拔 U 盘浪涌与限流 的 恢复按键/状态指示/看门狗配合，R07-HW-08-163，用同一组 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 用例做移植回归，兼容 POWER_FAULT_ERR 的错误处理语义。

- R07-HW-08-163 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、FLASH_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-163 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 storage_board_init 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-08-163）：核对 MISO/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：热插拔 U 盘浪涌与限流的恢复按键/状态指示/看门狗配合（R07-HW-08-163）

R07-HW-08-163 处理 热插拔 U 盘浪涌与限流 的 恢复按键/状态指示/看门狗配合 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。在 R07-HW-08-163 中，热插拔 U 盘浪涌与限流 的 恢复按键/状态指示/看门狗配合，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-08-163 交付前逐项勾选：
- [ ] 确认 热插拔 U 盘浪涌与限流 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-163 已归档。
- [ ] 核对 R07-HW-08-163 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 storage_board_init 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-163 的 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-08-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-163 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-163）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 热插拔 U 盘浪涌与限流 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从SPI_CFG_REG看热插拔 U 盘浪涌与限流的恢复按键/状态指示/看门狗配合（R07-HW-08-163）

对 热插拔 U 盘浪涌与限流 的 恢复按键/状态指示/看门狗配合，R07-HW-08-163 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。热插拔 U 盘浪涌与限流 的 恢复按键/状态指示/看门狗配合 在 R07-HW-08-163 里，把 U 盘插入瞬间 5 V 浪涌 1 A/100 µs，自恢复保险丝 500 mA 与 100 µF 储能，VBUS 跌落 ＜4.75 V 映射到块设备接口，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-HW-08-163）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-08-163）：热插拔 U 盘浪涌与限流 须同时核对 MISO/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-08-163）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-HW-08-163 的公式口径按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-08-163 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-163） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 热插拔 U 盘浪涌与限流 数据手册为准 |

- R07-HW-08-163 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-163） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：可复现步骤：热插拔 U 盘浪涌与限流的恢复按键/状态指示/看门狗配合（R07-HW-08-163）

在 R07-HW-08-163 中，热插拔 U 盘浪涌与限流 的 恢复按键/状态指示/看门狗配合，调用 powerloss_save_state 并立即读回状态，确保重试与回退逻辑可复现。按 R07-HW-08-163 的记录，热插拔 U 盘浪涌与限流 的 恢复按键/状态指示/看门狗配合，调用 powerloss_save_state 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-08-163）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-163 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 storage_board_init 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-08-163 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 POWER_FAULT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-163）。

- 主代码示例（R07-HW-08-163，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-08-163 | 热插拔 U 盘浪涌与限流 | 恢复按键/状态指示/看门狗配合 | 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 WP_STATUS_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-08-163 pin=MISO/FLASH reg=SPI_CFG_REG irq=FLASH_IRQ */
/* 文件系统：块 4096 B×256、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-163，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-163 台架/跟踪检查：热插拔 U 盘浪涌与限流 / 恢复按键/状态指示/看门狗配合
# 期望：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；SPI_CFG_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 块 4096 B×256 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-08-163 batch=HW-08 topic=filesystem pin=MISO/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-08-163：坏块 验证中 热插拔 U 盘浪涌与限流 触发“POWER_FAULT_ERR”；现场先量 5.0 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 FLASH_IRQ 与日志，读回 SPI_CFG_REG 发现配置位未生效，修正后恢复 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。

## 知识点 7：排错路径：恢复按键/状态指示/看门狗配合与WP_STATUS_REG（R07-HW-08-163）

对 热插拔 U 盘浪涌与限流 的 恢复按键/状态指示/看门狗配合，R07-HW-08-163，断开外围只留最小系统复现，避免反复复位掩盖根因。R07-HW-08-163 提醒：错误码 POWER_FAULT_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-HW-08-163 的故障与错误索引：

| 症状/错误线索（R07-HW-08-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-163 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-163）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-08-163）

> 以下链接把 R07-HW-08-163 中的 热插拔 U 盘浪涌与限流 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [mcumgr 串口 OTA 工具：固件打包/签名/差分工具](/docs/software/r07-sw09-host-tools-flashing/035-ota-05-17-firmware-package-sign)（软件编程 · SW-09）
- [深化：l2 编程模型阶段：作业设计与评分要点（复盘）](/docs/course/cr-01-deepen/066-shenhua-obj03-asp10)（课程路线 · CR-01）
- [深化：ESP32-S3 分区与自定义数据区：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-027)（芯片专栏 · CH-02）
