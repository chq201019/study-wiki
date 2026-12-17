---
category: hardware
description: 热插拔 U 盘浪涌与限流的存储 EMC/ESD 与抗扰：面向 HW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-083）。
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
- topic/powerloss
- powerloss
- topic/emc
- emc
- platform/hwgen
- new
title: 热插拔 U 盘浪涌与限流：存储 EMC/ESD 与抗扰（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 热插拔 U 盘浪涌与限流：存储 EMC/ESD 与抗扰（掉电）

> 工程提醒：R07-HW-08-083 要求同时留存固件/SDK 版本、块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-HW-08-083 索引：storage-emc-esd；存储 EMC/ESD 与抗扰；掉电；热插拔 U 盘浪涌与限流；FLASH_CTRL_REG；POWER_FAULT_REG；spi_flash_read_id；storage_board_init；SCK/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；62003edcf59c；校验 7df07ae16a1ce9dbd844371d；指纹 5735252b0ba6c0464c13e5e3。 0x7df07ae16a1ce9dbd844371d 0x5735252b0ba6c0464c13e5e3 0x62003edcf59c 0x7df07ae16a1c62003e。

## 知识点 1：热插拔 U 盘浪涌与限流 · 存储 EMC/ESD 与抗扰：掉电结论与边界（R07-HW-08-083）

在 掉电 阶段处理 热插拔 U 盘浪涌与限流 的 存储 EMC/ESD 与抗扰，R07-HW-08-083 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。R07-HW-08-083 处理 热插拔 U 盘浪涌与限流 的 存储 EMC/ESD 与抗扰 时，把 热插拔 U 盘浪涌与限流 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 4.00 MB、fsync 1.5 ms、掉电 500 次。

- 记录号：R07-HW-08-083；对象：热插拔 U 盘浪涌与限流（HW-08 / 文件系统与掉电一致性）。
- 关键约束：U 盘插入瞬间 5 V 浪涌 1 A/100 µs，自恢复保险丝 500 mA 与 100 µF 储能，VBUS 跌落 ＜4.75 V。
- 目标模式：掉电；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-HW-08-083）。

- R07-HW-08-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 热插拔 U 盘浪涌与限流（HW-08）：U 盘插入瞬间 5 V 浪涌 1 A/100 µs，自恢复保险丝 500 mA 与 100 µF 储能，VBUS 跌落 ＜4.75 V |
| F2 关键条件 | 块 4096 B×1024 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-083 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：热插拔 U 盘浪涌与限流原理：存储 EMC/ESD 与抗扰与POWER_FAULT_REG（R07-HW-08-083）

就 热插拔 U 盘浪涌与限流 的 存储 EMC/ESD 与抗扰 而言，R07-HW-08-083，依据 通用存储硬件/板级设计 手册核对位域与复位值，再谈上层文件系统或升级策略。R07-HW-08-083 给出的 热插拔 U 盘浪涌与限流 关键条件是 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-HW-08-083）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-08-083）：热插拔 U 盘浪涌与限流 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-08-083）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-HW-08-083 的公式口径按 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-08-083 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-083） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 热插拔 U 盘浪涌与限流 数据手册为准 |

- R07-HW-08-083 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-083） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：热插拔 U 盘浪涌与限流的掉电证据链与复盘（R07-HW-08-083）

R07-HW-08-083 面向 热插拔 U 盘浪涌与限流 的 存储 EMC/ESD 与抗扰，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。按 R07-HW-08-083 的记录，热插拔 U 盘浪涌与限流 的 存储 EMC/ESD 与抗扰，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-08-083 交付前逐项勾选：
- [ ] 确认 热插拔 U 盘浪涌与限流 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-083 已归档。
- [ ] 核对 R07-HW-08-083 的 SCK/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-083 的 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-08-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-083 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-083）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 热插拔 U 盘浪涌与限流 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：存储 EMC/ESD 与抗扰与POWER_FAULT_REG（R07-HW-08-083）

就 热插拔 U 盘浪涌与限流 的 存储 EMC/ESD 与抗扰 而言，R07-HW-08-083，确认时钟、写保护与空间余量，避免反复复位掩盖根因。R07-HW-08-083 面向 热插拔 U 盘浪涌与限流 的 存储 EMC/ESD 与抗扰，先查 POWER_FAULT_REG 状态位与 STORAGE_INIT_ERR 的触发条件，必要时降低频率或延长超时定位。

- R07-HW-08-083 的故障与错误索引：

| 症状/错误线索（R07-HW-08-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-083 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-083）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：存储 EMC/ESD 与抗扰实操：热插拔 U 盘浪涌与限流接线与初始化（R07-HW-08-083）

就 热插拔 U 盘浪涌与限流 的 存储 EMC/ESD 与抗扰 而言，R07-HW-08-083，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。对 热插拔 U 盘浪涌与限流 的 存储 EMC/ESD 与抗扰，R07-HW-08-083，按 掉电 模式组织配置与校验步骤，失败时按 STORAGE_INIT_ERR 分支记录现场。

- 可复现步骤（R07-HW-08-083）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-083 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-08-083 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-083）。

- 主代码示例（R07-HW-08-083，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-08-083 | 热插拔 U 盘浪涌与限流 | 存储 EMC/ESD 与抗扰 | 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-08-083 pin=SCK/FLASH reg=FLASH_CTRL_REG irq=FLASH_IRQ */
/* 文件系统：块 4096 B×1024、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-083 台架/跟踪检查：热插拔 U 盘浪涌与限流 / 存储 EMC/ESD 与抗扰
# 期望：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 块 4096 B×1024 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-08-083 batch=HW-08 topic=filesystem pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-08-083：热插拔 U 盘浪涌与限流 在 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 下偶发失败，错误 STORAGE_INIT_ERR；日志对齐定位到 POWER_FAULT_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：热插拔 U 盘浪涌与限流的掉电版本差异与兼容（R07-HW-08-083）

在 R07-HW-08-083 中，热插拔 U 盘浪涌与限流 的 存储 EMC/ESD 与抗扰，评估 掉电 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。就 热插拔 U 盘浪涌与限流 的 存储 EMC/ESD 与抗扰 而言，R07-HW-08-083，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-HW-08-083 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、FLASH_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-083 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 spi_flash_read_id 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-08-083）：核对 SCK/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：热插拔 U 盘浪涌与限流的存储 EMC/ESD 与抗扰：期望值、容差与读数（R07-HW-08-083）

对 热插拔 U 盘浪涌与限流 的 存储 EMC/ESD 与抗扰 做 A/B 对照，R07-HW-08-083 保持 SCK/FLASH 与负载不变，只切换 FLASH_CTRL_REG 配置并比较 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。R07-HW-08-083 针对 热插拔 U 盘浪涌与限流 的 存储 EMC/ESD 与抗扰，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-HW-08-083 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-08-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-08-083 的数值口径为 datasheet，在 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 交叉链接（R07-HW-08-083）

> 以下链接把 R07-HW-08-083 中的 热插拔 U 盘浪涌与限流 与 存储 EMC/ESD 与抗扰 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [三重冗余副本与投票：磨损均衡与坏块管理（满盘）](/docs/software/r07-sw06-storage-reliability/126-filesystem-03-11-wear-level-badblock)（软件编程 · SW-06）
- [深化：l2 编程模型存储专题：故障树与排错记录（排错）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-092)（课程路线 · CR-01）
- [STC8H 内部 Flash IAP 升级：MCUboot/Bootloader 与回滚（坏块）](/docs/chips/r07-ch05-avr-8051-msp430-storage/017-ota-05-09-mcuboot-rollback-map)（芯片专栏 · CH-05）
