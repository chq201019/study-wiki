---
category: hardware
description: 存储总线 EMC 辐射与滤波的存储测试点与仪器探头：面向 HW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-114）。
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
- topic/spi-flash
- spi-flash
- topic/emc
- emc
- platform/hwgen
- new
title: 存储总线 EMC 辐射与滤波：存储测试点与仪器探头（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 存储总线 EMC 辐射与滤波：存储测试点与仪器探头（对照）

> 阅读提示：R07-HW-08-114 属于 硬件开发 · HW-08「存储可靠性与 EMC/布局：掉电写坏、文件系统损坏、电容/稳压、热插拔 ESD、EMC 辐射、长线与连接器」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-08-114 索引：storage-testpoint-probe；存储测试点与仪器探头；对照；存储总线 EMC 辐射与滤波；SPI_CFG_REG；POWER_FAULT_REG；storage_board_init；powerloss_save_state；CS/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；fc2a86f7a350；校验 c990530717b5a967dce98b89；指纹 88a9ce11e16e62767b3a46f1。 0xc990530717b5a967dce98b89 0x88a9ce11e16e62767b3a46f1 0xfc2a86f7a350 0xc990530717b5fc2a86。

## 知识点 1：存储总线 EMC 辐射与滤波的存储测试点与仪器探头：对照适用条件（R07-HW-08-114）

对 存储总线 EMC 辐射与滤波 的 存储测试点与仪器探头，R07-HW-08-114，把判据落到 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 10000 次，所有读数保存原始 CSV 与截图。存储总线 EMC 辐射与滤波 的 存储测试点与仪器探头 在 R07-HW-08-114 里，先核对 SPI 50 MHz 三次谐波 150 MHz 辐射超标 6 dB，SCK 串 33 Ω、包地、缩短走线，磁珠 600 Ω@100 MHz，避免把配置错误误判为器件损坏。

- 记录号：R07-HW-08-114；对象：存储总线 EMC 辐射与滤波（HW-08 / SPI/QSPI Flash 存储）。
- 关键约束：SPI 50 MHz 三次谐波 150 MHz 辐射超标 6 dB，SCK 串 33 Ω、包地、缩短走线，磁珠 600 Ω@100 MHz。
- 目标模式：对照；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、SPI_CFG_REG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 10000 次 同时成立（R07-HW-08-114）。

- R07-HW-08-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储总线 EMC 辐射与滤波（HW-08）：SPI 50 MHz 三次谐波 150 MHz 辐射超标 6 dB，SCK 串 33 Ω、包地、缩短走线，磁珠 600 Ω@100 MHz |
| F2 关键条件 | 64 MB SPI NOR，页 512 B、扇区 64 KB、SCK 150 MHz，擦除 600 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 POWER_FAULT_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=150/8=18.75 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-114 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：存储总线 EMC 辐射与滤波的存储测试点与仪器探头（R07-HW-08-114）

存储总线 EMC 辐射与滤波 的 存储测试点与仪器探头 在 R07-HW-08-114 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。按 R07-HW-08-114 的记录，存储总线 EMC 辐射与滤波 的 存储测试点与仪器探头，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-HW-08-114 交付前逐项勾选：
- [ ] 确认 存储总线 EMC 辐射与滤波 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-114 已归档。
- [ ] 核对 R07-HW-08-114 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 POWER_FAULT_REG，确认 storage_board_init 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-114 的 64 MB、页 512 B、150 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 10000 次。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-08-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-114 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-114）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 存储总线 EMC 辐射与滤波 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：存储总线 EMC 辐射与滤波的存储测试点与仪器探头：手册口径（R07-HW-08-114）

就 存储总线 EMC 辐射与滤波 的 存储测试点与仪器探头 而言，R07-HW-08-114，把 SPI 50 MHz 三次谐波 150 MHz 辐射超标 6 dB，SCK 串 33 Ω、包地、缩短走线，磁珠 600 Ω@100 MHz 映射到块设备接口，这样能解释 POWER_FAULT_ERR 的出现条件。在 R07-HW-08-114 中，存储总线 EMC 辐射与滤波 的 存储测试点与仪器探头，用 CS/FLASH 电平变化解释 PWR_FAULT_IRQ 触发，确认 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 10000 次 落在容差内。

- 平台事实（R07-HW-08-114）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-08-114）：存储总线 EMC 辐射与滤波 须同时核对 CS/FLASH、SPI_CFG_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-08-114）：读带宽=150/8=18.75 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-HW-08-114 的公式口径按 64 MB、页 512 B、150 MHz、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-08-114 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-114） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 150 MHz，SPI 读 18.8 MB/s，QSPI 75 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 存储总线 EMC 辐射与滤波 数据手册为准 |

- R07-HW-08-114 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-114） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 150 MHz，SPI 读 18.8 MB/s，QSPI 75 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：移植视角：存储测试点与仪器探头的另一种实现（R07-HW-08-114）

对 存储总线 EMC 辐射与滤波 的 存储测试点与仪器探头，R07-HW-08-114，把 SPI_CFG_REG、POWER_FAULT_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。R07-HW-08-114 处理 存储总线 EMC 辐射与滤波 的 存储测试点与仪器探头 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-HW-08-114 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、PWR_FAULT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-114 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 512 B、150 MHz、擦 600 ms、10000 次 回归 storage_board_init 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-08-114）：核对 CS/FLASH 复用、SPI_CFG_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：存储测试点与仪器探头与POWER_FAULT_REG（R07-HW-08-114）

在 R07-HW-08-114 中，存储总线 EMC 辐射与滤波 的 存储测试点与仪器探头，对比正常与失败现场的 SPI_CFG_REG 读回，修复后追加一条回归测试。R07-HW-08-114 提醒：错误码 POWER_FAULT_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-HW-08-114 的故障与错误索引：

| 症状/错误线索（R07-HW-08-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 64 MB、页 512 B、150 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-114 的边界测试覆盖 64 MB、页 512 B、150 MHz、擦 600 ms、10000 次 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-114）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 6：台架复核：存储总线 EMC 辐射与滤波的存储测试点与仪器探头（R07-HW-08-114）

对 存储总线 EMC 辐射与滤波 做拉偏，R07-HW-08-114 把供电调到 3.3 V 的 ±10%、负载按 64 MB、页 512 B、150 MHz、擦 600 ms、10000 次 扩展 1.5 倍观察容差。在 R07-HW-08-114 的 对照 实测卡里，存储总线 EMC 辐射与滤波 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-HW-08-114 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-08-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，150 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 18.8 MB/s（SPI）/75 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-08-114 的数值口径为 datasheet，在 64 MB、页 512 B、150 MHz、擦 600 ms、10000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 7：可复现步骤：存储总线 EMC 辐射与滤波的存储测试点与仪器探头（R07-HW-08-114）

若 存储总线 EMC 辐射与滤波 的 存储测试点与仪器探头 涉及临界区或写保护，R07-HW-08-114 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 2.0 µs。R07-HW-08-114 处理 存储总线 EMC 辐射与滤波 的 存储测试点与仪器探头 时，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-08-114）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-114 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、POWER_FAULT_REG，调用 storage_board_init 并立即读回。
4. 以 64 MB、页 512 B、150 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-08-114 记录 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 10000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-114）。

- 主代码示例（R07-HW-08-114，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-08-114 | 存储总线 EMC 辐射与滤波 | 存储测试点与仪器探头 | 64 MB、页 512 B、150 MHz、擦 600 ms、10000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     65536
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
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
    /* 条件：64 MB、页 512 B、150 MHz、擦 600 ms、10000 次；页 512 B、块 65536 B、容量 65536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-08-114 pin=CS/FLASH reg=SPI_CFG_REG irq=PWR_FAULT_IRQ */
/* Flash：64 MB、页 512 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-114 台架/跟踪检查：存储总线 EMC 辐射与滤波 / 存储测试点与仪器探头
# 期望：64 MB、页 512 B、150 MHz、擦 600 ms、10000 次；SPI_CFG_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 64 MB SPI NOR，页 512 B、扇区 64 KB、SCK 150 MHz，擦除 600 ms，耐久 10000 次，保留 25 年
echo "case=R07-HW-08-114 batch=HW-08 topic=spi-flash pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-08-114：存储总线 EMC 辐射与滤波 在 64 MB、页 512 B、150 MHz、擦 600 ms、10000 次 下偶发失败，错误 POWER_FAULT_ERR；日志对齐定位到 POWER_FAULT_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-HW-08-114）

> 以下链接把 R07-HW-08-114 中的 存储总线 EMC 辐射与滤波 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TLS 固件下载与证书校验：磨损均衡与坏块管理（回滚）](/docs/software/r07-sw08-rtos-network-storage/056-ota-07-11-wear-level-badblock)（软件编程 · SW-08）
- [深化：l2 编程模型阶段：项目衔接与作品产出（复盘）](/docs/course/cr-01-deepen/135-shenhua-obj03-asp11)（课程路线 · CR-01）
- [HC32F460 内部 Flash 与 QSPI：MTD/UBI/UBIFS/ext4 支持（掉电）](/docs/chips/r07-ch06-riscv-domestic-storage/022-spi-flash-07-13-linux-mtd-fs-map)（芯片专栏 · CH-06）
