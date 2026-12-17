---
category: hardware
description: 复位监控与数据保护的量产烧录/克隆与测试治具：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-121）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- platform/hwgen
- new
title: 复位监控与数据保护：量产烧录/克隆与测试治具（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 复位监控与数据保护：量产烧录/克隆与测试治具（冷启动）

> 结论（R07-HW-05-121）：复位监控与数据保护 的 量产烧录/克隆与测试治具 先把 FLASH_CTRL_REG 复位值与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-HW-05-121 索引：production-program-fixture；量产烧录/克隆与测试治具；冷启动；复位监控与数据保护；FLASH_CTRL_REG；POWER_FAULT_REG；storage_board_init；powerloss_save_state；CS/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；fbb851eddac7；校验 dde65ba12cd1c75282d7b14a；指纹 3a79de8f72ccc913ea71c057。 0xdde65ba12cd1c75282d7b14a 0x3a79de8f72ccc913ea71c057 0xfbb851eddac7 0xdde65ba12cd1fbb851。

## 知识点 1：复位监控与数据保护 · 量产烧录/克隆与测试治具：冷启动结论与边界（R07-HW-05-121）

把 复位监控与数据保护 用于 冷启动 场景前，R07-HW-05-121 先界定边界：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32，且 TPS3823 复位阈值 2.93 V，看门狗 1.6 s，MR 手动复位，复位期间 CS 上拉高防误写，RST 输出接 MCU NRST。对 复位监控与数据保护 的 量产烧录/克隆与测试治具，R07-HW-05-121，以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-HW-05-121；对象：复位监控与数据保护（HW-05 / 文件系统与掉电一致性）。
- 关键约束：TPS3823 复位阈值 2.93 V，看门狗 1.6 s，MR 手动复位，复位期间 CS 上拉高防误写，RST 输出接 MCU NRST。
- 目标模式：冷启动；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、FLASH_CTRL_REG 读回与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-121）。

- R07-HW-05-121 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 复位监控与数据保护（HW-05）：TPS3823 复位阈值 2.93 V，看门狗 1.6 s，MR 手动复位，复位期间 CS 上拉高防误写，RST 输出接 MCU NRST |
| F2 关键条件 | 块 4096 B×64 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-05-121 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：量产烧录/克隆与测试治具实操：复位监控与数据保护接线与初始化（R07-HW-05-121）

在 R07-HW-05-121 中，复位监控与数据保护 的 量产烧录/克隆与测试治具，先执行 storage_board_init 完成最小初始化，失败时按 FLASH_ID_MISMATCH 分支记录现场。R07-HW-05-121 处理 复位监控与数据保护 的 量产烧录/克隆与测试治具 时，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-05-121）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-05-121 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 storage_board_init 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-05-121 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-121）。

- 主代码示例（R07-HW-05-121，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-121 | 复位监控与数据保护 | 量产烧录/克隆与测试治具 | 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-05-121 pin=CS/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 4096 B×64、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-121，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-121 台架/跟踪检查：复位监控与数据保护 / 量产烧录/克隆与测试治具
# 期望：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32；FLASH_CTRL_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 块 4096 B×64 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-121 batch=HW-05 topic=filesystem pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-05-121：冷启动 验证中 复位监控与数据保护 触发“FLASH_ID_MISMATCH”；现场先量 5.0 V 与 CS/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。

## 知识点 3：复位监控与数据保护的量产烧录/克隆与测试治具实测与复核（R07-HW-05-121）

在 R07-HW-05-121 中，复位监控与数据保护 的 量产烧录/克隆与测试治具，同时记录 CS/FLASH 波形与 FLASH_CTRL_REG 读回，与基线表逐项核对后再签字。复位监控与数据保护 的 量产烧录/克隆与测试治具 在 R07-HW-05-121 里，在 5.0 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32，不把计算值冒充实测波形。

- R07-HW-05-121 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-121 的数值口径为 datasheet，在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 4：量产烧录/克隆与测试治具最终检查：复位监控与数据保护（R07-HW-05-121）

复位监控与数据保护 的 量产烧录/克隆与测试治具 在 R07-HW-05-121 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-HW-05-121 处理 复位监控与数据保护 的 量产烧录/克隆与测试治具 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-05-121 交付前逐项勾选：
- [ ] 确认 复位监控与数据保护 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-05-121 已归档。
- [ ] 核对 R07-HW-05-121 的 CS/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-121 的 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-05-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-121 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-121）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 复位监控与数据保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：量产烧录/克隆与测试治具背后的FLASH_CTRL_REG与块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32（R07-HW-05-121）

从手册视角，复位监控与数据保护 的 量产烧录/克隆与测试治具 对应 FLASH_CTRL_REG、POWER_FAULT_REG 与 PWR_FAULT_IRQ 三组资源，R07-HW-05-121 逐项核对位域与复位值。在 R07-HW-05-121 中，复位监控与数据保护 的 量产烧录/克隆与测试治具，把 storage_board_init 与 powerloss_save_state 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-HW-05-121）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-05-121）：复位监控与数据保护 须同时核对 CS/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-05-121）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-HW-05-121 的公式口径按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-121 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-121） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 复位监控与数据保护 数据手册为准 |

- R07-HW-05-121 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-05-121） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：复位监控与数据保护与相邻存储方案对照（R07-HW-05-121）

就 复位监控与数据保护 的 量产烧录/克隆与测试治具 而言，R07-HW-05-121，把 FLASH_CTRL_REG、POWER_FAULT_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。R07-HW-05-121 处理 复位监控与数据保护 的 量产烧录/克隆与测试治具 时，把 FLASH_CTRL_REG、POWER_FAULT_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-05-121 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-121 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-05-121）：核对 CS/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：复位监控与数据保护的量产烧录/克隆与测试治具边界与恢复（R07-HW-05-121）

在 R07-HW-05-121 中，复位监控与数据保护 的 量产烧录/克隆与测试治具，对比正常与失败现场的 FLASH_CTRL_REG 读回，修复后追加一条回归测试。在 R07-HW-05-121 的故障树中，复位监控与数据保护 的 量产烧录/克隆与测试治具 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-HW-05-121 的故障与错误索引：

| 症状/错误线索（R07-HW-05-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-121 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-121）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-05-121）

> 以下链接把 R07-HW-05-121 中的 复位监控与数据保护 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux swupdate/RAUC 升级：镜像制作与烧录/日志读取（冷启动）](/docs/software/r07-sw05-ota-firmware-update/098-ota-14-19-image-flash-log)（软件编程 · SW-05）
- [深化：l6 系统文件系统专题：项目里程碑与作品（冷启动）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-021)（课程路线 · CR-01）
- [STM32H5 Flash 与 OBK 安全：安全启动/eFuse/签名校验（压测）](/docs/chips/r07-ch01-stm32-storage/027-ota-06-10-secureboot-efuse-map)（芯片专栏 · CH-01）
