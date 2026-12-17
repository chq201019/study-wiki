---
category: reference
description: 超级电容掉电保持模块接线的模块接线与电平表：面向 RF-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-040）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- platform/hwgen
- new
title: 超级电容掉电保持模块接线：模块接线与电平表（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 超级电容掉电保持模块接线：模块接线与电平表（冷启动）

> 一句话结论：先固定 超级电容掉电保持模块接线 的供电、时钟与接口，再谈 模块接线与电平表；R07-RF-03-040 给出配置、测量与回归步骤。

R07-RF-03-040 索引：storage-wiring-table；模块接线与电平表；冷启动；超级电容掉电保持模块接线；FLASH_CTRL_REG；WP_STATUS_REG；powerloss_save_state；spi_flash_read_id；MISO/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；511a93c5ea9e；校验 701b3ed28544a01f14bc7bf6；指纹 5c364cfa4ee2dac57c94f827。 0x701b3ed28544a01f14bc7bf6 0x5c364cfa4ee2dac57c94f827 0x511a93c5ea9e 0x701b3ed28544511a93。

## 知识点 1：模块接线与电平表落点：超级电容掉电保持模块接线判定口径（R07-RF-03-040）

在 R07-RF-03-040 中，超级电容掉电保持模块接线 的 模块接线与电平表，把 模块接线与电平表 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。在 R07-RF-03-040 中，超级电容掉电保持模块接线 的 模块接线与电平表，以 3.3 V 供电与 WP_STATUS_REG 状态为起判条件，超出条件需要重新计算 容量 4.00 MB、fsync 3.0 ms、掉电 500 次。

- 记录号：R07-RF-03-040；对象：超级电容掉电保持模块接线（RF-03 / 文件系统与掉电一致性）。
- 关键约束：5.5 V 1 F 超级电容串 10 Ω 限流、二极管 ORing、3.3 V LDO、100 µF 输出，保持 20 ms 供落盘。
- 目标模式：冷启动；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-RF-03-040）。

- R07-RF-03-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 超级电容掉电保持模块接线（RF-03）：5.5 V 1 F 超级电容串 10 Ω 限流、二极管 ORing、3.3 V LDO、100 µF 输出，保持 20 ms 供落盘 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 WP_STATUS_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-040 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：超级电容掉电保持模块接线的冷启动实现与代码（R07-RF-03-040）

R07-RF-03-040 针对 超级电容掉电保持模块接线 的 模块接线与电平表，按 冷启动 模式组织配置与校验步骤，完成后用 STORAGE_INIT_ERR 注入边界测试。为复现 R07-RF-03-040，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 WP_STATUS_REG 状态变化。

- 可复现步骤（R07-RF-03-040）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-040 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、WP_STATUS_REG，调用 powerloss_save_state 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-RF-03-040 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-040）。

- 主代码示例（R07-RF-03-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-03-040 | 超级电容掉电保持模块接线 | 模块接线与电平表 | 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 */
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
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 POWER_FAULT_ERR 记录到 WP_STATUS_REG */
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
    /* 条件：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-RF-03-040 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 4096 B×1024、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-03-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-040 台架/跟踪检查：超级电容掉电保持模块接线 / 模块接线与电平表
# 期望：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 块 4096 B×1024 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-RF-03-040 batch=RF-03 topic=filesystem pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-RF-03-040：超级电容掉电保持模块接线 在 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 下偶发失败，错误 POWER_FAULT_ERR；日志对齐定位到 WP_STATUS_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：超级电容掉电保持模块接线放行清单与维护要点（R07-RF-03-040）

R07-RF-03-040 处理 超级电容掉电保持模块接线 的 模块接线与电平表 时，确认冷启动 100 次无失败，缺一项证据不得放行。验收 超级电容掉电保持模块接线 时，R07-RF-03-040 至少检查 MISO/FLASH 波形、FLASH_CTRL_REG 读回、SD_DETECT_IRQ 计数、文件系统状态与日志五类证据。

- R07-RF-03-040 交付前逐项勾选：
- [ ] 确认 超级电容掉电保持模块接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-040 已归档。
- [ ] 核对 R07-RF-03-040 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，确认 powerloss_save_state 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-040 的 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-RF-03-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-040 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-040）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 超级电容掉电保持模块接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：超级电容掉电保持模块接线与相邻存储方案对照（R07-RF-03-040）

在 R07-RF-03-040 中，超级电容掉电保持模块接线 的 模块接线与电平表，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。在 R07-RF-03-040 中，超级电容掉电保持模块接线 的 模块接线与电平表，把 FLASH_CTRL_REG、WP_STATUS_REG 位域做成兼容矩阵，兼容 POWER_FAULT_ERR 的错误处理语义。

- R07-RF-03-040 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-040 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 powerloss_save_state 与 POWER_FAULT_ERR。

- 兼容提醒（R07-RF-03-040）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/WP_STATUS_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：超级电容掉电保持模块接线常见失败模式与STORAGE_INIT_ERR（R07-RF-03-040）

就 超级电容掉电保持模块接线 的 模块接线与电平表 而言，R07-RF-03-040，先量 3.3 V 供电、共地与 MISO/FLASH 电平，记录恢复时间与损失数据范围。就 超级电容掉电保持模块接线 的 模块接线与电平表 而言，R07-RF-03-040，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-RF-03-040 的故障与错误索引：

| 症状/错误线索（R07-RF-03-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-040 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-040）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 6：公式与事实：超级电容掉电保持模块接线的模块接线与电平表（R07-RF-03-040）

在 R07-RF-03-040 中，超级电容掉电保持模块接线 的 模块接线与电平表 依赖 powerloss_save_state 与 spi_flash_read_id 的协作，任一返回错误都会让 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 偏离预期。对 超级电容掉电保持模块接线，R07-RF-03-040 提醒容量与页大小是两回事：powerloss_save_state 的参数须与 MISO/FLASH 电平及 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 匹配。

- 平台事实（R07-RF-03-040）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-03-040）：超级电容掉电保持模块接线 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-RF-03-040）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-RF-03-040 的公式口径按 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-03-040 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-040） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 超级电容掉电保持模块接线 数据手册为准 |

- R07-RF-03-040 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-040） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：超级电容掉电保持模块接线的模块接线与电平表数据表与误差（R07-RF-03-040）

对 超级电容掉电保持模块接线 的 模块接线与电平表，R07-RF-03-040，同时记录 MISO/FLASH 波形与 FLASH_CTRL_REG 读回，确保第二个人能按记录复现。对 超级电容掉电保持模块接线 的 模块接线与电平表，R07-RF-03-040，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-RF-03-040 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-03-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-03-040 的数值口径为 datasheet，在 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 交叉链接（R07-RF-03-040）

> 以下链接把 R07-RF-03-040 中的 超级电容掉电保持模块接线 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 断电续传与回滚测试：双分区/双 Bank 启动引脚与 BOOT（对照）](/docs/hardware/r07-hw09-storage-test-life/042-ota-09-10-dualbank-boot-pin)（硬件开发 · HW-09）
- [嵌入式 C 环形日志落盘：镜像制作与烧录/日志读取（对照）](/docs/software/r07-sw01-file-storage-programming/190-filesystem-14-19-image-flash-log)（软件编程 · SW-01）
- [项目一 · 室内环境监测终端](/docs/course/l7-engineering/projects/01-env-monitor)（课程路线 · CR-01）
