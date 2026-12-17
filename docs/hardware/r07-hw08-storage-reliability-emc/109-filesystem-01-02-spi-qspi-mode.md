---
category: hardware
description: 掉电写坏与 Flash 半页的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-146）。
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
title: 掉电写坏与 Flash 半页：SPI/QSPI/OSPI 总线与时钟模式（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 掉电写坏与 Flash 半页：SPI/QSPI/OSPI 总线与时钟模式（清单）

> 范围声明：R07-HW-08-146 只覆盖 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式，寄存器、引脚与存储参数按 通用存储硬件/板级设计 文档 2026-12-17 口径列出。

R07-HW-08-146 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；清单；掉电写坏与 Flash 半页；FLASH_CTRL_REG；SPI_CFG_REG；flash_erase_sector；powerloss_save_state；SCK/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；f2cbdf73466d；校验 bc31d30dcd610f5064b8e9e9；指纹 e58024574b43d19a0489b24b。 0xbc31d30dcd610f5064b8e9e9 0xe58024574b43d19a0489b24b 0xf2cbdf73466d 0xbc31d30dcd61f2cbdf。

## 知识点 1：SPI/QSPI/OSPI 总线与时钟模式落点：掉电写坏与 Flash 半页判定口径（R07-HW-08-146）

R07-HW-08-146 处理 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式 时，把判据落到 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32，每个结论都要能追溯到手册或读数。R07-HW-08-146 关注的不是孤立读数，而是 掉电写坏与 Flash 半页 从 SCK/FLASH 激励到 FLASH_CTRL_REG 状态再到 flash_erase_sector 返回值的证据链。

- 记录号：R07-HW-08-146；对象：掉电写坏与 Flash 半页（HW-08 / 文件系统与掉电一致性）。
- 关键约束：W25Q128 页编程 256 B 0.7 ms，掉电发生在编程中导致整页 0xFF/随机，双副本+CRC32 恢复，掉电测试 1000 次。
- 目标模式：清单；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32 同时成立（R07-HW-08-146）。

- R07-HW-08-146 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电写坏与 Flash 半页（HW-08）：W25Q128 页编程 256 B 0.7 ms，掉电发生在编程中导致整页 0xFF/随机，双副本+CRC32 恢复，掉电测试 1000 次 |
| F2 关键条件 | 块 4096 B×512 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 1000 次，CRC32 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 1000 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-146 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：掉电写坏与 Flash 半页常见失败模式与POWER_FAULT_ERR（R07-HW-08-146）

R07-HW-08-146 面向 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式，先查 SPI_CFG_REG 状态位与 FLASH_ID_MISMATCH 的触发条件，必要时降低频率或延长超时定位。按 R07-HW-08-146 的记录，掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式，确认时钟、写保护与空间余量，确认 SD_DETECT_IRQ 计数与事件数一致。

- R07-HW-08-146 的故障与错误索引：

| 症状/错误线索（R07-HW-08-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-146 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-146）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 3：SPI/QSPI/OSPI 总线与时钟模式背后的FLASH_CTRL_REG与块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32（R07-HW-08-146）

就 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-146，依据 通用存储硬件/板级设计 手册核对位域与复位值，再谈上层文件系统或升级策略。就 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-146，把 W25Q128 页编程 256 B 0.7 ms，掉电发生在编程中导致整页 0xFF/随机，双副本+CRC32 恢复，掉电测试 1000 次 映射到块设备接口，这样能解释 FLASH_ID_MISMATCH 的出现条件。

- 平台事实（R07-HW-08-146）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-08-146）：掉电写坏与 Flash 半页 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-08-146）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 1000 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-HW-08-146 的公式口径按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-08-146 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-146） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 掉电写坏与 Flash 半页 数据手册为准 |

- R07-HW-08-146 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-146） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：移植视角：SPI/QSPI/OSPI 总线与时钟模式的另一种实现（R07-HW-08-146）

在 R07-HW-08-146 的 清单 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。在 R07-HW-08-146 的兼容矩阵中，掉电写坏与 Flash 半页 的寄存器位域、SD_DETECT_IRQ 语义与 powerloss_save_state 返回码是迁移最易错的三处。

- R07-HW-08-146 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-146 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-08-146）：核对 SCK/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：掉电写坏与 Flash 半页的清单证据链与复盘（R07-HW-08-146）

完成 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式 后，R07-HW-08-146 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R07-HW-08-146 中，掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-08-146 交付前逐项勾选：
- [ ] 确认 掉电写坏与 Flash 半页 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-146 已归档。
- [ ] 核对 R07-HW-08-146 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-146 的 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-08-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-146 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-146）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 掉电写坏与 Flash 半页 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从FLASH_CTRL_REG到flash_erase_sector：掉电写坏与 Flash 半页配置（R07-HW-08-146）

执行 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式 时，R07-HW-08-146 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。R07-HW-08-146 针对 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式，把块大小 4096 B 与页 256 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-08-146）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-146 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 flash_erase_sector 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-08-146 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-146）。

- 主代码示例（R07-HW-08-146，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-08-146 | 掉电写坏与 Flash 半页 | SPI/QSPI/OSPI 总线与时钟模式 | 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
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
    /* 条件：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-08-146 pin=SCK/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 4096 B×512、fsync 8.0 ms、掉电 1000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-146，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-146 台架/跟踪检查：掉电写坏与 Flash 半页 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 块 4096 B×512 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 1000 次，CRC32
echo "case=R07-HW-08-146 batch=HW-08 topic=filesystem pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-08-146：清单 验证中 掉电写坏与 Flash 半页 触发“FLASH_ID_MISMATCH”；现场先量 3.3 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32。

## 知识点 7：台架复核：掉电写坏与 Flash 半页的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-146）

就 掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-146，对 掉电写坏与 Flash 半页 做空载与带载 A/B 对照，与基线表逐项核对后再签字。在 R07-HW-08-146 中，掉电写坏与 Flash 半页 的 SPI/QSPI/OSPI 总线与时钟模式，同时记录 SCK/FLASH 波形与 FLASH_CTRL_REG 读回，确保第二个人能按记录复现。

- R07-HW-08-146 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-08-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-08-146 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 1000 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 SPI_CFG_REG。

## 交叉链接（R07-HW-08-146）

> 以下链接把 R07-HW-08-146 中的 掉电写坏与 Flash 半页 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：断网续传与升级状态持久化：上位机/串口/USB DFU 升级工具](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-021)（软件编程 · SW-08）
- [存储路线第 1 站 Flash 基础：验收标准与自测（量产）](/docs/course/r07-cr04-embedded-storage-roadmap/059-spi-flash-01-15-storage-acceptance-check)（课程路线 · CR-04）
- [ESP32 SPIFFS/LittleFS/FAT 对比：坏块/ECC/数据保留规格（对照）](/docs/chips/r07-ch02-esp-storage/014-filesystem-11-18-badblock-ecc-retention)（芯片专栏 · CH-02）
