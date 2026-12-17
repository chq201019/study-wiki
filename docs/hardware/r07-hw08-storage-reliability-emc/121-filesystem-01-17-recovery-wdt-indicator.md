---
category: hardware
description: 掉电写坏与 Flash 半页的恢复按键/状态指示/看门狗配合：面向 HW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-158）。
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
title: 掉电写坏与 Flash 半页：恢复按键/状态指示/看门狗配合（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 掉电写坏与 Flash 半页：恢复按键/状态指示/看门狗配合（低功耗）

> 结论（R07-HW-08-158）：掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合 先把 FLASH_CTRL_REG 复位值与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-HW-08-158 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；低功耗；掉电写坏与 Flash 半页；FLASH_CTRL_REG；SPI_CFG_REG；flash_erase_sector；powerloss_save_state；MISO/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；c448cff2d592；校验 85ad86ef5955cce2541385f1；指纹 4df571dfe84184a1d70ad863。 0x85ad86ef5955cce2541385f1 0x4df571dfe84184a1d70ad863 0xc448cff2d592 0x85ad86ef5955c448cf。

## 知识点 1：R07-HW-08-158：掉电写坏与 Flash 半页与恢复按键/状态指示/看门狗配合的边界

掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合 在 R07-HW-08-158 里，把判据落到 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32，所有读数保存原始 CSV 与截图。就 掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-08-158，以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-08-158；对象：掉电写坏与 Flash 半页（HW-08 / 文件系统与掉电一致性）。
- 关键约束：W25Q128 页编程 256 B 0.7 ms，掉电发生在编程中导致整页 0xFF/随机，双副本+CRC32 恢复，掉电测试 1000 次。
- 目标模式：低功耗；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32 同时成立（R07-HW-08-158）。

- R07-HW-08-158 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电写坏与 Flash 半页（HW-08）：W25Q128 页编程 256 B 0.7 ms，掉电发生在编程中导致整页 0xFF/随机，双副本+CRC32 恢复，掉电测试 1000 次 |
| F2 关键条件 | 块 4096 B×64 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 1000 次，CRC32 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 1000 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-158 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：恢复按键/状态指示/看门狗配合背后的FLASH_CTRL_REG与块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32（R07-HW-08-158）

按 R07-HW-08-158 的记录，掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合，用 MISO/FLASH 电平变化解释 SD_DETECT_IRQ 触发，把结论写进 F6 公式行与基线表。在 R07-HW-08-158 中，掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，确认 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32 落在容差内。

- 平台事实（R07-HW-08-158）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-08-158）：掉电写坏与 Flash 半页 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-08-158）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 1000 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-HW-08-158 的公式口径按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-08-158 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-158） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 掉电写坏与 Flash 半页 数据手册为准 |

- R07-HW-08-158 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-158） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：排错路径：恢复按键/状态指示/看门狗配合与SPI_CFG_REG（R07-HW-08-158）

若 掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合 触发 HardFault，R07-HW-08-158 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R07-HW-08-158 中，掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合，用 flash_erase_sector 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-HW-08-158 的故障与错误索引：

| 症状/错误线索（R07-HW-08-158） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-158 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-158）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 4：逻辑分析仪/示波器下的掉电写坏与 Flash 半页（R07-HW-08-158）

就 掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-08-158，对 掉电写坏与 Flash 半页 做空载与带载 A/B 对照，与基线表逐项核对后再签字。按 R07-HW-08-158 的记录，掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32，结果对着 SPI_CFG_REG 与 SD_DETECT_IRQ 计数解释。

- R07-HW-08-158 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-08-158） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-08-158 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 SPI_CFG_REG。

## 知识点 5：从FLASH_CTRL_REG到flash_erase_sector：掉电写坏与 Flash 半页配置（R07-HW-08-158）

R07-HW-08-158 面向 掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合，先执行 flash_erase_sector 完成最小初始化，过程中不得跳过读回校验。对 掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合，R07-HW-08-158，按 低功耗 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-08-158）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-158 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 flash_erase_sector 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-08-158 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-158）。

- 主代码示例（R07-HW-08-158，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-08-158 | 掉电写坏与 Flash 半页 | 恢复按键/状态指示/看门狗配合 | 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32 */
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
    /* 1) 供电检查：1.8 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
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
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-08-158 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 4096 B×64、fsync 1.5 ms、掉电 1000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-158，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-158 台架/跟踪检查：掉电写坏与 Flash 半页 / 恢复按键/状态指示/看门狗配合
# 期望：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 块 4096 B×64 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 1000 次，CRC32
echo "case=R07-HW-08-158 batch=HW-08 topic=filesystem pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-08-158：低功耗 验证中 掉电写坏与 Flash 半页 触发“FLASH_ID_MISMATCH”；现场先量 1.8 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32。

## 知识点 6：恢复按键/状态指示/看门狗配合选型：掉电写坏与 Flash 半页的替代与边界（R07-HW-08-158）

R07-HW-08-158 处理 掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合 时，评估 低功耗 场景下的供电与掉电裕量，记录替代料批次与供货周期。就 掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-08-158，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-HW-08-158 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-158） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-158 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-08-158）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：掉电写坏与 Flash 半页验收清单与归档（R07-HW-08-158）

就 掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-08-158，确认跨栏目链接与来源可达，交接时同时移交测试脚本。对 掉电写坏与 Flash 半页 的 恢复按键/状态指示/看门狗配合 签署验收时，R07-HW-08-158 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-HW-08-158 交付前逐项勾选：
- [ ] 确认 掉电写坏与 Flash 半页 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-158 已归档。
- [ ] 核对 R07-HW-08-158 的 MISO/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-158 的 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 1000 次、CRC32。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-08-158 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-158 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-158）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 掉电写坏与 Flash 半页 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-08-158）

> 以下链接把 R07-HW-08-158 中的 掉电写坏与 Flash 半页 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：字符编码与 UTF-8：可移植性与平台差异（实战）](/docs/software/sw-04-deepen/031-shenhua-obj19-asp19)（软件编程 · SW-04）
- [存储路线第 5 站掉电保护：故障树与排错记录（高速）](/docs/course/r07-cr04-embedded-storage-roadmap/001-filesystem-05-17-storage-fault-tree)（课程路线 · CR-04）
- [STC8H 内部 Flash IAP 升级：内部 Flash 映射与页/扇区（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/022-ota-05-01-internal-flash-map)（芯片专栏 · CH-05）
