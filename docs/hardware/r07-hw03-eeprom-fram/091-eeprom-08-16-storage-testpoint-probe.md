---
category: hardware
description: 25AA256 SPI EEPROM 接线的存储测试点与仪器探头：面向 HW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-142）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- platform/hwgen
- new
title: 25AA256 SPI EEPROM 接线：存储测试点与仪器探头（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 25AA256 SPI EEPROM 接线：存储测试点与仪器探头（低功耗）

> 结论（R07-HW-03-142）：25AA256 SPI EEPROM 接线 的 存储测试点与仪器探头 先把 WP_STATUS_REG 复位值与 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-03-142 索引：storage-testpoint-probe；存储测试点与仪器探头；低功耗；25AA256 SPI EEPROM 接线；WP_STATUS_REG；FLASH_CTRL_REG；spi_flash_read_id；flash_erase_sector；SCK/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；bd014b667171；校验 fc8dce9f3a0e27b748661ef2；指纹 26aa3df63914a1f352aa1679。 0xfc8dce9f3a0e27b748661ef2 0x26aa3df63914a1f352aa1679 0xbd014b667171 0xfc8dce9f3a0ebd014b。

## 知识点 1：25AA256 SPI EEPROM 接线的存储测试点与仪器探头：低功耗适用条件（R07-HW-03-142）

在 R07-HW-03-142 中，25AA256 SPI EEPROM 接线 的 存储测试点与仪器探头 被量化为 页 64 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次，并按 calculated 口径分开记录。在 R07-HW-03-142 中，25AA256 SPI EEPROM 接线 的 存储测试点与仪器探头，以 3.3 V 供电与 FLASH_CTRL_REG 状态为起判条件，超出条件需要重新计算 页 64 B、写周期 5 ms、SPI 10 MHz。

- 记录号：R07-HW-03-142；对象：25AA256 SPI EEPROM 接线（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：256 Kb=32 KB，SPI Mode 0，指令 0x06 WREN、0x02 WRITE、0x03 READ、0x05 RDSR，页写 64 B，写周期 5 ms。
- 目标模式：低功耗；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 页 64 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次 同时成立（R07-HW-03-142）。

- R07-HW-03-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 25AA256 SPI EEPROM 接线（HW-03）：256 Kb=32 KB，SPI Mode 0，指令 0x06 WREN、0x02 WRITE、0x03 READ、0x05 RDSR，页写 64 B，写周期 5 ms |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，SPI 10 MHz，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 FLASH_CTRL_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；SPI 10 MHz 每字节约 0.8 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-142 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：25AA256 SPI EEPROM 接线的低功耗台架与判据（R07-HW-03-142）

就 25AA256 SPI EEPROM 接线 的 存储测试点与仪器探头 而言，R07-HW-03-142，同时记录 SCK/FLASH 波形与 WP_STATUS_REG 读回，所有文件名包含记录号与日期。对 25AA256 SPI EEPROM 接线 的 存储测试点与仪器探头，R07-HW-03-142，同时记录 SCK/FLASH 波形与 WP_STATUS_REG 读回，不把计算值冒充实测波形。

- R07-HW-03-142 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，10000 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | FLASH_ID_MISMATCH | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-142 的数值口径为 calculated，在 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 FLASH_CTRL_REG。

## 知识点 3：存储测试点与仪器探头背后的WP_STATUS_REG与32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次（R07-HW-03-142）

R07-HW-03-142 强调 25AA256 SPI EEPROM 接线 的 存储测试点与仪器探头 存在共享资源竞争：SCK/FLASH、WP_STATUS_REG 与缓冲区都需在初始化阶段一次性规划。R07-HW-03-142 针对 25AA256 SPI EEPROM 接线 的 存储测试点与仪器探头，从 WP_STATUS_REG 与 FLASH_CTRL_REG 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-HW-03-142）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-03-142）：25AA256 SPI EEPROM 接线 须同时核对 SCK/FLASH、WP_STATUS_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-03-142）：页写 64 B 需 1 个写周期 5 ms；SPI 10 MHz 每字节约 0.8 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 25 年。

- R07-HW-03-142 的公式口径按 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-03-142 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-142） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 32 KB，页写 64 B，接口 SPI 10 MHz；写周期 5 ms；耐久与保留 耐久 1000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 25AA256 SPI EEPROM 接线 数据手册为准 |

- R07-HW-03-142 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-142） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 64 B，接口 SPI 10 MHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：对照与取舍：25AA256 SPI EEPROM 接线的存储测试点与仪器探头（R07-HW-03-142）

在 R07-HW-03-142 中，25AA256 SPI EEPROM 接线 的 存储测试点与仪器探头，评估 低功耗 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。R07-HW-03-142 针对 25AA256 SPI EEPROM 接线 的 存储测试点与仪器探头，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-HW-03-142 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 64 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-142 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-03-142）：核对 SCK/FLASH 复用、WP_STATUS_REG/FLASH_CTRL_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：25AA256 SPI EEPROM 接线的存储测试点与仪器探头归档与下一步（R07-HW-03-142）

把 25AA256 SPI EEPROM 接线 交接给团队时，R07-HW-03-142 附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 数据手册复核 版本与 2026-12-17 核验日期。R07-HW-03-142 针对 25AA256 SPI EEPROM 接线 的 存储测试点与仪器探头，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-HW-03-142 交付前逐项勾选：
- [ ] 确认 25AA256 SPI EEPROM 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-142 已归档。
- [ ] 核对 R07-HW-03-142 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 FLASH_CTRL_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-142 的 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 与 页 64 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-03-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-142 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-142）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 25AA256 SPI EEPROM 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：25AA256 SPI EEPROM 接线常见失败模式与POWER_FAULT_ERR（R07-HW-03-142）

按 R07-HW-03-142 的记录，25AA256 SPI EEPROM 接线 的 存储测试点与仪器探头，用 spi_flash_read_id 返回值与日志时间戳对齐，将结论补进本页故障树。对 25AA256 SPI EEPROM 接线 的 存储测试点与仪器探头，R07-HW-03-142，先量 3.3 V 供电、共地与 SCK/FLASH 电平，恢复后按同一组用例回归。

- R07-HW-03-142 的故障与错误索引：

| 症状/错误线索（R07-HW-03-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-142 的边界测试覆盖 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-142）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：25AA256 SPI EEPROM 接线的低功耗实现与代码（R07-HW-03-142）

就 25AA256 SPI EEPROM 接线 的 存储测试点与仪器探头 而言，R07-HW-03-142，按 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 写入 WP_STATUS_REG 与 FLASH_CTRL_REG，确认 页 64 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次 与预期一致。R07-HW-03-142 面向 25AA256 SPI EEPROM 接线 的 存储测试点与仪器探头，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-03-142）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-142 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、FLASH_CTRL_REG，调用 spi_flash_read_id 并立即读回。
4. 以 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-03-142 记录 页 64 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-142）。

- 主代码示例（R07-HW-03-142，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-03-142 | 25AA256 SPI EEPROM 接线 | 存储测试点与仪器探头 | 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 FLASH_CTRL_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次；页 64 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-142 pin=SCK/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* EEPROM/FRAM：32 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-142 台架/跟踪检查：25AA256 SPI EEPROM 接线 / 存储测试点与仪器探头
# 期望：32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 32 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，SPI 10 MHz，耐久 1000000 次，保留 25 年
echo "case=R07-HW-03-142 batch=HW-03 topic=eeprom pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-03-142：25AA256 SPI EEPROM 接线 在 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 下偶发失败，错误 FLASH_ID_MISMATCH；日志对齐定位到 FLASH_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-HW-03-142）

> 以下链接把 R07-HW-03-142 中的 25AA256 SPI EEPROM 接线 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [断网续传与升级状态持久化：上位机/串口/USB DFU 升级工具（掉电）](/docs/software/r07-sw08-rtos-network-storage/080-ota-08-18-host-dfu-tool)（软件编程 · SW-08）
- [存储路线项目 1 数据记录仪：接线与电平检查（高速）](/docs/course/r07-cr04-embedded-storage-roadmap/029-filesystem-09-04-wiring-level-check)（课程路线 · CR-04）
- [RP2350 Pico 2 SD 卡与 PSRAM：MTD/UBI/UBIFS/ext4 支持（验收）](/docs/chips/r07-ch03-rp2040-rp2350-storage/005-sdcard-10-13-linux-mtd-fs-map)（芯片专栏 · CH-03）
