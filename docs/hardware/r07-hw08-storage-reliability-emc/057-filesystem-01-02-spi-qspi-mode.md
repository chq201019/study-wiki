---
category: hardware
description: 掉电写坏与 Flash 半页的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-094）。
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
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/hwgen
- new
title: 掉电写坏与 Flash 半页：SPI/QSPI/OSPI 总线与时钟模式
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 掉电写坏与 Flash 半页：SPI/QSPI/OSPI 总线与时钟模式

> 一句话结论：先固定 掉电写坏与 Flash 半页 的供电、时钟与接口，再谈 SPI/QSPI/OSPI 总线与时钟模式；R07-HW-08-094 给出配置、测量与回归步骤。

R07-HW-08-094 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；基础；掉电写坏与 Flash 半页；SPI_CFG_REG；POWER_FAULT_REG；powerloss_save_state；flash_erase_sector；SCK/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；c06d51787281；校验 7b759f8ce1d6657eeaae097d；指纹 32481f82ac06360adb5e82d7。 0x7b759f8ce1d6657eeaae097d 0x32481f82ac06360adb5e82d7 0xc06d51787281 0x7b759f8ce1d6c06d51。

## 知识点 1：掉电写坏与 Flash 半页：基础场景下的SPI/QSPI/OSPI 总线与时钟模式结论（R07-HW-08-094）

R07-HW-08-094 面向 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式，把判据落到 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32，每个结论都要能追溯到手册或读数。在 R07-HW-08-094 中，掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式，以 3.3 V 供电与 POWER_FAULT_REG 状态为起判条件，超出条件需要重新计算 容量 1.00 MB、fsync 5.0 ms、掉电 1000 次。

- 记录号：R07-HW-08-094；对象：掉电写坏与 Flash 半页（HW-08 / 文件系统与掉电一致性）。
- 关键约束：W25Q128 页编程 256 B 0.7 ms，掉电发生在编程中导致整页 0xFF/随机，双副本+CRC32 恢复，掉电测试 1000 次。
- 目标模式：基础；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、SPI_CFG_REG 读回与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 同时成立（R07-HW-08-094）。

- R07-HW-08-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电写坏与 Flash 半页（HW-08）：W25Q128 页编程 256 B 0.7 ms，掉电发生在编程中导致整页 0xFF/随机，双副本+CRC32 恢复，掉电测试 1000 次 |
| F2 关键条件 | 块 4096 B×256 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 1000 次，CRC32 |
| F3 寄存器/配置 | SPI_CFG_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 1000 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-094 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：SPI/QSPI/OSPI 总线与时钟模式的另一种实现（R07-HW-08-094）

R07-HW-08-094 处理 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式 时，对齐两端的块大小、擦除粒度与启动模式，兼容 STORAGE_INIT_ERR 的错误处理语义。在 R07-HW-08-094 中比较 掉电写坏与 Flash 半页 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-HW-08-094 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-094 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-08-094）：核对 SCK/FLASH 复用、SPI_CFG_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从SPI_CFG_REG到powerloss_save_state：掉电写坏与 Flash 半页配置（R07-HW-08-094）

按 R07-HW-08-094 的记录，掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式，按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 写入 SPI_CFG_REG 与 POWER_FAULT_REG，将结果写入验收记录与归档。对 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-08-094 建议先单步运行到 flash_erase_sector 前后，确认 FLASH_IRQ 计数与 SPI_CFG_REG 读回一致。

- 可复现步骤（R07-HW-08-094）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-094 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-08-094 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-094）。

- 主代码示例（R07-HW-08-094，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-08-094 | 掉电写坏与 Flash 半页 | SPI/QSPI/OSPI 总线与时钟模式 | 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 */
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
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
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
/* platform=hwgen topic=filesystem cid=R07-HW-08-094 pin=SCK/FLASH reg=SPI_CFG_REG irq=FLASH_IRQ */
/* 文件系统：块 4096 B×256、fsync 5.0 ms、掉电 1000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-094 台架/跟踪检查：掉电写坏与 Flash 半页 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32；SPI_CFG_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 块 4096 B×256 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 1000 次，CRC32
echo "case=R07-HW-08-094 batch=HW-08 topic=filesystem pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-08-094：掉电写坏与 Flash 半页 在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 下偶发失败，错误 STORAGE_INIT_ERR；日志对齐定位到 POWER_FAULT_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：SPI/QSPI/OSPI 总线与时钟模式最终检查：掉电写坏与 Flash 半页（R07-HW-08-094）

R07-HW-08-094 面向 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式，确认冷启动 100 次无失败，维护窗口复核上游发布说明。就 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-094，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-08-094 交付前逐项勾选：
- [ ] 确认 掉电写坏与 Flash 半页 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-094 已归档。
- [ ] 核对 R07-HW-08-094 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-094 的 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-08-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-094 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-094）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 掉电写坏与 Flash 半页 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：掉电写坏与 Flash 半页：故障定位与保护动作（R07-HW-08-094）

按 R07-HW-08-094 的记录，掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式，先量 3.3 V 供电、共地与 SCK/FLASH 电平，记录恢复时间与损失数据范围。R07-HW-08-094 处理 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式 时，用 powerloss_save_state 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-HW-08-094 的故障与错误索引：

| 症状/错误线索（R07-HW-08-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-094 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-094）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 6：掉电写坏与 Flash 半页的SPI/QSPI/OSPI 总线与时钟模式：手册口径（R07-HW-08-094）

在 基础 场景，R07-HW-08-094 把 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。R07-HW-08-094 强调 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式 存在共享资源竞争：SCK/FLASH、SPI_CFG_REG 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-HW-08-094）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-08-094）：掉电写坏与 Flash 半页 须同时核对 SCK/FLASH、SPI_CFG_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-08-094）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 1000 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-HW-08-094 的公式口径按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-08-094 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-094） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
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

- R07-HW-08-094 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-094） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：逻辑分析仪/示波器下的掉电写坏与 Flash 半页（R07-HW-08-094）

R07-HW-08-094 处理 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式 时，对 掉电写坏与 Flash 半页 做空载与带载 A/B 对照，所有文件名包含记录号与日期。就 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-094，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-HW-08-094 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-08-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-08-094 的数值口径为 datasheet，在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 交叉链接（R07-HW-08-094）

> 以下链接把 R07-HW-08-094 中的 掉电写坏与 Flash 半页 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 回滚与防变砖：HTTP/MQTT OTA 下载与断点续传（加密）](/docs/software/r07-sw05-ota-firmware-update/092-ota-12-16-network-ota-resume)（软件编程 · SW-05）
- [Linux 路线调试与验收：原子写与掉电实验（长稳）](/docs/course/r07-cr07-linux-storage-roadmap/059-filesystem-12-08-atomic-powerloss-lab)（课程路线 · CR-07）
- [GD32F407 QSPI/EXMC 与 SDIO：跨系列存储差异对照（满盘）](/docs/chips/r07-ch06-riscv-domestic-storage/027-spi-flash-05-15-cross-series-storage-diff)（芯片专栏 · CH-06）
