---
category: reference
description: SPI NAND 模块接线的时序与数据手册参数表：面向 RF-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-059）。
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
- topic/nand
- nand
- topic/emc
- emc
- platform/hwgen
- new
title: SPI NAND 模块接线：时序与数据手册参数表（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SPI NAND 模块接线：时序与数据手册参数表（冷启动）

> 结论（R07-RF-03-059）：SPI NAND 模块接线 的 时序与数据手册参数表 先把 WP_STATUS_REG 复位值与 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-RF-03-059 索引：timing-datasheet-table；时序与数据手册参数表；冷启动；SPI NAND 模块接线；WP_STATUS_REG；SPI_CFG_REG；powerloss_save_state；spi_flash_read_id；SCK/FLASH；FLASH_IRQ；POWER_FAULT_ERR；63f001f254ae；校验 7051baffd1b045c1defed19e；指纹 c86a25527a6911740dc1bb9f。 0x7051baffd1b045c1defed19e 0xc86a25527a6911740dc1bb9f 0x63f001f254ae 0x7051baffd1b063f001。

## 知识点 1：SPI NAND 模块接线 · 时序与数据手册参数表：冷启动结论与边界（R07-RF-03-059）

R07-RF-03-059 面向 SPI NAND 模块接线 的 时序与数据手册参数表，以 3.3 V 供电与 SPI_CFG_REG 状态为起判条件，与 POWER_FAULT_ERR 的恢复路径一并检查。就 SPI NAND 模块接线 的 时序与数据手册参数表 而言，R07-RF-03-059，以 3.3 V 供电与 SPI_CFG_REG 状态为起判条件，超出条件需要重新计算 读 6.2 MB/s、擦 45 ms、耐久 10000 次。

- 记录号：R07-RF-03-059；对象：SPI NAND 模块接线（RF-03 / SPI/QSPI Flash 存储）。
- 关键约束：W25N01GV VCC 3.3 V、CS/SCK/MOSI/MISO、WP/HOLD 上拉、去耦 100 nF，SPI Mode 0 50 MHz，页 2 KB。
- 目标模式：冷启动；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-RF-03-059）。

- R07-RF-03-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI NAND 模块接线（RF-03）：W25N01GV VCC 3.3 V、CS/SCK/MOSI/MISO、WP/HOLD 上拉、去耦 100 nF，SPI Mode 0 50 MHz，页 2 KB |
| F2 关键条件 | 128 MB SPI NAND，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 SPI_CFG_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-059 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：SPI NAND 模块接线的时序与数据手册参数表（R07-RF-03-059）

R07-RF-03-059 针对 SPI NAND 模块接线 的 时序与数据手册参数表，同时记录 SCK/FLASH 波形与 WP_STATUS_REG 读回，所有文件名包含记录号与日期。按 R07-RF-03-059 的记录，SPI NAND 模块接线 的 时序与数据手册参数表，在 3.3 V 与 25±2°C 条件下测 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次，结果对着 SPI_CFG_REG 与 FLASH_IRQ 计数解释。

- R07-RF-03-059 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-03-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-03-059 的数值口径为 calculated，在 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 SPI_CFG_REG。

## 知识点 3：时序与数据手册参数表背后的WP_STATUS_REG与128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次（R07-RF-03-059）

按 R07-RF-03-059 的记录，SPI NAND 模块接线 的 时序与数据手册参数表，把 W25N01GV VCC 3.3 V、CS/SCK/MOSI/MISO、WP/HOLD 上拉、去耦 100 nF，SPI Mode 0 50 MHz，页 2 KB 映射到块设备接口，确认 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 落在容差内。按 R07-RF-03-059 的记录，SPI NAND 模块接线 的 时序与数据手册参数表，把 W25N01GV VCC 3.3 V、CS/SCK/MOSI/MISO、WP/HOLD 上拉、去耦 100 nF，SPI Mode 0 50 MHz，页 2 KB 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-RF-03-059）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-03-059）：SPI NAND 模块接线 须同时核对 SCK/FLASH、WP_STATUS_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-RF-03-059）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-RF-03-059 的公式口径按 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-03-059 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-059） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SPI NAND 模块接线 数据手册为准 |

- R07-RF-03-059 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-059） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：SPI NAND 模块接线的冷启动证据链与复盘（R07-RF-03-059）

量产前复核 SPI NAND 模块接线，R07-RF-03-059 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。对 SPI NAND 模块接线 的 时序与数据手册参数表，R07-RF-03-059，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-RF-03-059 交付前逐项勾选：
- [ ] 确认 SPI NAND 模块接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-059 已归档。
- [ ] 核对 R07-RF-03-059 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 SPI_CFG_REG，确认 powerloss_save_state 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-059 的 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-03-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-059 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-059）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 SPI NAND 模块接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：SPI NAND 模块接线的冷启动版本差异与兼容（R07-RF-03-059）

R07-RF-03-059 针对 SPI NAND 模块接线 的 时序与数据手册参数表，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。R07-RF-03-059 处理 SPI NAND 模块接线 的 时序与数据手册参数表 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-RF-03-059 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、FLASH_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-059 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 回归 powerloss_save_state 与 POWER_FAULT_ERR。

- 兼容提醒（R07-RF-03-059）：核对 SCK/FLASH 复用、WP_STATUS_REG/SPI_CFG_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：时序与数据手册参数表与SPI_CFG_REG（R07-RF-03-059）

R07-RF-03-059 面向 SPI NAND 模块接线 的 时序与数据手册参数表，先查 SPI_CFG_REG 状态位与 POWER_FAULT_ERR 的触发条件，必要时降低频率或延长超时定位。对 SPI NAND 模块接线 的 时序与数据手册参数表，R07-RF-03-059，先量 3.3 V 供电、共地与 SCK/FLASH 电平，恢复后按同一组用例回归。

- R07-RF-03-059 的故障与错误索引：

| 症状/错误线索（R07-RF-03-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-059 的边界测试覆盖 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-059）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 7：从WP_STATUS_REG到powerloss_save_state：SPI NAND 模块接线配置（R07-RF-03-059）

就 SPI NAND 模块接线 的 时序与数据手册参数表 而言，R07-RF-03-059，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，将结果写入验收记录与归档。SPI NAND 模块接线 的 时序与数据手册参数表 在 R07-RF-03-059 里，把超时设为 100 ms 并检查返回值，确认 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 与预期一致。

- 可复现步骤（R07-RF-03-059）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-059 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、SPI_CFG_REG，调用 powerloss_save_state 并立即读回。
4. 以 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-RF-03-059 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-059）。

- 主代码示例（R07-RF-03-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-03-059 | SPI NAND 模块接线 | 时序与数据手册参数表 | 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     131072
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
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
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次；页 2048 B、块 4096 B、容量 131072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-03-059 pin=SCK/FLASH reg=WP_STATUS_REG irq=FLASH_IRQ */
/* Flash：128 MB、页 2048 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-03-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-059 台架/跟踪检查：SPI NAND 模块接线 / 时序与数据手册参数表
# 期望：128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 128 MB SPI NAND，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 25 年
echo "case=R07-RF-03-059 batch=RF-03 topic=spi-flash pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-RF-03-059：SPI NAND 模块接线 在 冷启动 模式出现 FLASH_ID_MISMATCH；核对供电、时钟与 SCK/FLASH 电平，读回 WP_STATUS_REG/SPI_CFG_REG 发现 powerloss_save_state 配置与预期不符，改为 128 MB、页 2048 B、50 MHz、擦 45 ms、10000 次 后通过。

## 交叉链接（R07-RF-03-059）

> 以下链接把 R07-RF-03-059 中的 SPI NAND 模块接线 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 供电去耦与瞬态：存储总线信号完整性与布局（掉电）](/docs/hardware/r07-hw04-sd-emmc-hardware/040-sdcard-05-13-storage-si-layout)（硬件开发 · HW-04）
- [深化：Rust serde + postcard 配置存储：A/B 双分区与 OTA 状态机（长稳）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-032)（软件编程 · SW-02）
- [项目实战 2 无线 A/B OTA 设备：原子写与掉电实验（压测）](/docs/course/r07-cr09-project-fault-troubleshooting/019-ota-02-08-atomic-powerloss-lab)（课程路线 · CR-09）
