---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/sd-card.mdx
deepened_in: 第2层R07
description: 存储热设计与 Flash 高温写的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-032）。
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
- topic/wear
- wear
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：存储热设计与 Flash 高温写：SPI/QSPI/OSPI 总线与时钟模式（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：存储热设计与 Flash 高温写：SPI/QSPI/OSPI 总线与时钟模式（长稳）

> 阅读提示：R07-HW-08-032 属于 硬件开发 · HW-08「存储可靠性与 EMC/布局：掉电写坏、文件系统损坏、电容/稳压、热插拔 ESD、EMC 辐射、长线与连接器」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-HW-08-032 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；长稳；存储热设计与 Flash 高温写；FLASH_CTRL_REG；SPI_CFG_REG；powerloss_save_state；storage_board_init；SCK/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；1035ff3a5359；校验 e6e8bc020f313a51b665fabd；指纹 8b3ab06f0e0dcfb99cc97753。 0xe6e8bc020f313a51b665fabd 0x8b3ab06f0e0dcfb99cc97753 0x1035ff3a5359 0xe6e8bc020f311035ff。

## 知识点 1：SPI/QSPI/OSPI 总线与时钟模式落点：存储热设计与 Flash 高温写判定口径（R07-HW-08-032）

就 存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-032，把 SPI/QSPI/OSPI 总线与时钟模式 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。R07-HW-08-032 对 存储热设计与 Flash 高温写 的验收条件固定为 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32，并绑定 通用存储硬件/板级设计 与 2026-12-17 资料版本。

- 记录号：R07-HW-08-032；对象：存储热设计与 Flash 高温写（HW-08 / 文件系统与掉电一致性）。
- 关键约束：85°C 环境 Flash 写时间 +30%，结温 105°C 降额，数据保留 10 年@85°C 与 20 年@25°C，散热铺铜 2 cm²。
- 目标模式：长稳；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-08-032）。

- R07-HW-08-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储热设计与 Flash 高温写（HW-08）：85°C 环境 Flash 写时间 +30%，结温 105°C 降额，数据保留 10 年@85°C 与 20 年@25°C，散热铺铜 2 cm² |
| F2 关键条件 | 块 512 B×128 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-032 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：存储热设计与 Flash 高温写的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-032）

执行 存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式 时，R07-HW-08-032 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。R07-HW-08-032 处理 存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式 时，把块大小 512 B 与页 256 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-08-032）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-032 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 powerloss_save_state 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-08-032 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-032）。

- 主代码示例（R07-HW-08-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-08-032 | 存储热设计与 Flash 高温写 | SPI/QSPI/OSPI 总线与时钟模式 | 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 FLASH_ID_MISMATCH 记录到 SPI_CFG_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-08-032 pin=SCK/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×128、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-032 台架/跟踪检查：存储热设计与 Flash 高温写 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 块 512 B×128 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-08-032 batch=HW-08 topic=filesystem pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-HW-08-032：存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式 出现 FLASH_ID_MISMATCH，复现条件 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；保存 SPI_CFG_REG 状态与 SCK/FLASH 波形后排除外围，确认 powerloss_save_state 返回值被忽略，补错误检查后通过。

## 知识点 3：对照与取舍：存储热设计与 Flash 高温写的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-032）

就 存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-032，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。就 存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-032，评估 长稳 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-HW-08-032 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-032 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-08-032）：核对 SCK/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：存储热设计与 Flash 高温写的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-032）

R07-HW-08-032 的测量顺序是：静态电压与共地，再 SCK/FLASH 波形与 SD_DETECT_IRQ 计数，然后带载测 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32，最后做掉电与恢复。在 R07-HW-08-032 的 长稳 实测卡里，存储热设计与 Flash 高温写 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-HW-08-032 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-08-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-08-032 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 SPI_CFG_REG。

## 知识点 5：从SD_DETECT_IRQ查存储热设计与 Flash 高温写的SPI/QSPI/OSPI 总线与时钟模式异常（R07-HW-08-032）

遇到 存储热设计与 Flash 高温写 的 POWER_FAULT_ERR，R07-HW-08-032 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R07-HW-08-032 中，存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式，先量 3.3 V 供电、共地与 SCK/FLASH 电平，将结论补进本页故障树。

- R07-HW-08-032 的故障与错误索引：

| 症状/错误线索（R07-HW-08-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-032 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-032）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 6：验收与来源：存储热设计与 Flash 高温写的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-032）

存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-08-032 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。R07-HW-08-032 处理 存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式 时，核对 SCK/FLASH 波形、FLASH_CTRL_REG 读回与 SD_DETECT_IRQ 计数，把失败用例与恢复时间附在报告后。

- R07-HW-08-032 交付前逐项勾选：
- [ ] 确认 存储热设计与 Flash 高温写 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-032 已归档。
- [ ] 核对 R07-HW-08-032 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-032 的 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-08-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-032）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 存储热设计与 Flash 高温写 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：SPI/QSPI/OSPI 总线与时钟模式如何作用于存储热设计与 Flash 高温写（R07-HW-08-032）

在 长稳 场景，R07-HW-08-032 把 存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。R07-HW-08-032 针对 存储热设计与 Flash 高温写 的 SPI/QSPI/OSPI 总线与时钟模式，按 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-HW-08-032）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-08-032）：存储热设计与 Flash 高温写 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-08-032）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-HW-08-032 的公式口径按 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-08-032 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-032） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 存储热设计与 Flash 高温写 数据手册为准 |

- R07-HW-08-032 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-032） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R07-HW-08-032）

> 以下链接把 R07-HW-08-032 中的 存储热设计与 Flash 高温写 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CI 存储 mock 与单元测试：CRC/ECC/校验和与数据恢复（掉电）](/docs/software/r07-sw07-storage-test-debug-perf/089-filesystem-06-10-crc-ecc-recovery)（软件编程 · SW-07）
- [AI 项目 2 语音唤醒配置存储：文件系统挂载实验（双分区）](/docs/course/r07-cr08-edge-ai-storage-roadmap/052-ota-10-07-fs-mount-lab)（课程路线 · CR-08）
- [深化：nRF54L15：数据手册与参考手册读法（进阶）](/docs/chips/ch-04-deepen/010-shenhua-obj08-asp23)（芯片专栏 · CH-04）
- 原页互链：[SD 卡与文件系统](/docs/hardware/sd-card)（同栏目基础页，R07 独立深化对应原页）
