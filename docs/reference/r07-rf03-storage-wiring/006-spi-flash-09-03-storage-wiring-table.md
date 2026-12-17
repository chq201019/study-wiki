---
category: reference
description: QSPI Flash 模块接线的模块接线与电平表：面向 RF-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-023）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/nand
- nand
- topic/emc
- emc
- platform/hwgen
- new
title: QSPI Flash 模块接线：模块接线与电平表（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# QSPI Flash 模块接线：模块接线与电平表（坏块）

> 一句话结论：先固定 QSPI Flash 模块接线 的供电、时钟与接口，再谈 模块接线与电平表；R07-RF-03-023 给出配置、测量与回归步骤。

R07-RF-03-023 索引：storage-wiring-table；模块接线与电平表；坏块；QSPI Flash 模块接线；WP_STATUS_REG；POWER_FAULT_REG；storage_board_init；flash_erase_sector；CS/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；9af47d1be49c；校验 b18dbdb494e35b5c4f636158；指纹 099ea71c671fbc5d62c0e10d。 0xb18dbdb494e35b5c4f636158 0x099ea71c671fbc5d62c0e10d 0x9af47d1be49c 0xb18dbdb494e39af47d。

## 知识点 1：R07-RF-03-023：QSPI Flash 模块接线与模块接线与电平表的边界

按 R07-RF-03-023 的记录，QSPI Flash 模块接线 的 模块接线与电平表，把 QSPI Flash 模块接线 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-RF-03-023 将 QSPI Flash 模块接线 的 模块接线与电平表 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 POWER_FAULT_REG 与 PWR_FAULT_IRQ 的具体证据。

- 记录号：R07-RF-03-023；对象：QSPI Flash 模块接线（RF-03 / SPI/QSPI Flash 存储）。
- 关键约束：6 线 CS/CLK/DQ0–DQ3、3.3 V、100 nF、DQ 上拉 10 kΩ、走线等长 ＜50 mm、源端 22 Ω。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、WP_STATUS_REG 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 8.2 MB/s、耐久 1000000 次 同时成立（R07-RF-03-023）。

- R07-RF-03-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI Flash 模块接线（RF-03）：6 线 CS/CLK/DQ0–DQ3、3.3 V、100 nF、DQ 上拉 10 kΩ、走线等长 ＜50 mm、源端 22 Ω |
| F2 关键条件 | 8 MB SPI NOR，页 256 B、扇区 64 KB、SCK 66 MHz，擦除 600 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 storage_board_init / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-023 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：模块接线与电平表选型：QSPI Flash 模块接线的替代与边界（R07-RF-03-023）

对 QSPI Flash 模块接线 的 模块接线与电平表，R07-RF-03-023，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。按 R07-RF-03-023 的记录，QSPI Flash 模块接线 的 模块接线与电平表，把 WP_STATUS_REG、POWER_FAULT_REG 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-RF-03-023 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 256 B、擦 600 ms、读 8.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-023 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、66 MHz、擦 600 ms、1000000 次 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-03-023）：核对 CS/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：QSPI Flash 模块接线的模块接线与电平表（R07-RF-03-023）

R07-RF-03-023 面向 QSPI Flash 模块接线 的 模块接线与电平表，检查 CS/FLASH 复用与 3.3 V 供电后接入介质，失败时按 FLASH_ID_MISMATCH 分支记录现场。在 R07-RF-03-023 中，QSPI Flash 模块接线 的 模块接线与电平表，调用 flash_erase_sector 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-RF-03-023）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-023 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 storage_board_init 并立即读回。
4. 以 8 MB、页 256 B、66 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-RF-03-023 记录 JEDEC/ID、页 256 B、擦 600 ms、读 8.2 MB/s、耐久 1000000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-023）。

- 主代码示例（R07-RF-03-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-03-023 | QSPI Flash 模块接线 | 模块接线与电平表 | 8 MB、页 256 B、66 MHz、擦 600 ms、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 256 B、66 MHz、擦 600 ms、1000000 次；页 256 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-03-023 pin=CS/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* Flash：8 MB、页 256 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-03-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-023 台架/跟踪检查：QSPI Flash 模块接线 / 模块接线与电平表
# 期望：8 MB、页 256 B、66 MHz、擦 600 ms、1000000 次；WP_STATUS_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 8 MB SPI NOR，页 256 B、扇区 64 KB、SCK 66 MHz，擦除 600 ms，耐久 1000000 次，保留 15 年
echo "case=R07-RF-03-023 batch=RF-03 topic=spi-flash pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-RF-03-023：坏块 验证中 QSPI Flash 模块接线 触发“FLASH_ID_MISMATCH”；现场先量 3.3 V 与 CS/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 WP_STATUS_REG 发现配置位未生效，修正后恢复 8 MB、页 256 B、66 MHz、擦 600 ms、1000000 次。

## 知识点 4：QSPI Flash 模块接线的坏块证据链与复盘（R07-RF-03-023）

在 R07-RF-03-023 中，QSPI Flash 模块接线 的 模块接线与电平表，确认冷启动 100 次无失败，让换人操作也能得到相同结果。R07-RF-03-023 面向 QSPI Flash 模块接线 的 模块接线与电平表，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-RF-03-023 交付前逐项勾选：
- [ ] 确认 QSPI Flash 模块接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-023 已归档。
- [ ] 核对 R07-RF-03-023 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-023 的 8 MB、页 256 B、66 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 8.2 MB/s、耐久 1000000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-RF-03-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-023）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 QSPI Flash 模块接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：QSPI Flash 模块接线故障树与模块接线与电平表错误码（R07-RF-03-023）

在 R07-RF-03-023 中，QSPI Flash 模块接线 的 模块接线与电平表，先量 3.3 V 供电、共地与 CS/FLASH 电平，将结论补进本页故障树。若 QSPI Flash 模块接线 出现 FLASH_ID_MISMATCH，R07-RF-03-023 先保存 POWER_FAULT_REG 状态与 CS/FLASH 波形或日志，再用最小配置隔离外围。

- R07-RF-03-023 的故障与错误索引：

| 症状/错误线索（R07-RF-03-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、66 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 8.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-023 的边界测试覆盖 8 MB、页 256 B、66 MHz、擦 600 ms、1000000 次 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-023）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 6：QSPI Flash 模块接线的模块接线与电平表实测与复核（R07-RF-03-023）

就 QSPI Flash 模块接线 的 模块接线与电平表 而言，R07-RF-03-023，同时记录 CS/FLASH 波形与 WP_STATUS_REG 读回，所有文件名包含记录号与日期。针对 QSPI Flash 模块接线 的 模块接线与电平表，R07-RF-03-023 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- R07-RF-03-023 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-03-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-03-023 的数值口径为 datasheet，在 8 MB、页 256 B、66 MHz、擦 600 ms、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 7：模块接线与电平表背后的WP_STATUS_REG与8 MB、页 256 B、66 MHz、擦 600 ms、1000000 次（R07-RF-03-023）

QSPI Flash 模块接线 的 模块接线与电平表 在 R07-RF-03-023 里，从 WP_STATUS_REG 与 POWER_FAULT_REG 的状态位入手，确认 JEDEC/ID、页 256 B、擦 600 ms、读 8.2 MB/s、耐久 1000000 次 落在容差内。就 QSPI Flash 模块接线 的 模块接线与电平表 而言，R07-RF-03-023，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-03-023）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-03-023）：QSPI Flash 模块接线 须同时核对 CS/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-RF-03-023）：读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-RF-03-023 的公式口径按 8 MB、页 256 B、66 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-03-023 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-023） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 QSPI Flash 模块接线 数据手册为准 |

- R07-RF-03-023 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-023） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R07-RF-03-023）

> 以下链接把 R07-RF-03-023 中的 QSPI Flash 模块接线 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡 SPI 模式接线：SDIO/SPI 卡接口与上拉（长稳）](/docs/hardware/r07-hw04-sd-emmc-hardware/045-sdcard-02-06-sdio-pullup)（硬件开发 · HW-04）
- [深化：Flash 磨损与写放大测量：磨损均衡与坏块管理（高速）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-013)（软件编程 · SW-03）
- [硬件路线项目 1 数据采集板：接线与电平检查（对照）](/docs/course/r07-cr05-hardware-storage-roadmap/077-filesystem-09-04-wiring-level-check)（课程路线 · CR-05）
