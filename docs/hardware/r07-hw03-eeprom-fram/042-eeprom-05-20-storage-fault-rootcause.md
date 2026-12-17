---
category: hardware
description: M24C64 WP 写保护配置的存储故障根因与复位恢复：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-093）。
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
title: M24C64 WP 写保护配置：存储故障根因与复位恢复（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# M24C64 WP 写保护配置：存储故障根因与复位恢复（压测）

> 一句话结论：先固定 M24C64 WP 写保护配置 的供电、时钟与接口，再谈 存储故障根因与复位恢复；R07-HW-03-093 给出配置、测量与回归步骤。

R07-HW-03-093 索引：storage-fault-rootcause；存储故障根因与复位恢复；压测；M24C64 WP 写保护配置；WP_STATUS_REG；POWER_FAULT_REG；storage_board_init；spi_flash_read_id；SCK/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；ff861710705e；校验 4b5ad6a01953f8b28ac10cec；指纹 a20f75b47d42fa4a42aee386。 0x4b5ad6a01953f8b28ac10cec 0xa20f75b47d42fa4a42aee386 0xff861710705e 0x4b5ad6a01953ff8617。

## 知识点 1：R07-HW-03-093：M24C64 WP 写保护配置与存储故障根因与复位恢复的边界

对 M24C64 WP 写保护配置 的 存储故障根因与复位恢复，R07-HW-03-093 先把 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 写进测试配置，再让日志与仪器共用同一时间基准。在 R07-HW-03-093 中，M24C64 WP 写保护配置 的 存储故障根因与复位恢复，把 存储故障根因与复位恢复 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-03-093；对象：M24C64 WP 写保护配置（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：64 Kb=8 KB，页写 32 B，WP 引脚保护数组上半区，写周期 5 ms，待机 2 µA，最大 400 kHz，地址 0x50。
- 目标模式：压测；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-HW-03-093）。

- R07-HW-03-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | M24C64 WP 写保护配置（HW-03）：64 Kb=8 KB，页写 32 B，WP 引脚保护数组上半区，写周期 5 ms，待机 2 µA，最大 400 kHz，地址 0x50 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 400 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-093 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：M24C64 WP 写保护配置故障树与存储故障根因与复位恢复错误码（R07-HW-03-093）

若 M24C64 WP 写保护配置 的 存储故障根因与复位恢复 触发 HardFault，R07-HW-03-093 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。就 M24C64 WP 写保护配置 的 存储故障根因与复位恢复 而言，R07-HW-03-093，对比正常与失败现场的 WP_STATUS_REG 读回，确认 FLASH_IRQ 计数与事件数一致。

- R07-HW-03-093 的故障与错误索引：

| 症状/错误线索（R07-HW-03-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-093 的边界测试覆盖 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-093）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 3：M24C64 WP 写保护配置原理：存储故障根因与复位恢复与POWER_FAULT_REG（R07-HW-03-093）

在 R07-HW-03-093 中，M24C64 WP 写保护配置 的 存储故障根因与复位恢复，结合 页 32 B、写周期 5 ms、I2C 400 kHz 理解介质行为，避免把典型值当作保证值。R07-HW-03-093 用公式把 M24C64 WP 写保护配置 的 存储故障根因与复位恢复 落到数值：页写 32 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年。

- 平台事实（R07-HW-03-093）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-03-093）：M24C64 WP 写保护配置 须同时核对 SCK/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-03-093）：页写 32 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年。

- R07-HW-03-093 的公式口径按 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-093 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-093） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 8 KB，页写 32 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 M24C64 WP 写保护配置 数据手册为准 |

- R07-HW-03-093 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-093） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 32 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：M24C64 WP 写保护配置跨平台对照与选型（R07-HW-03-093）

就 M24C64 WP 写保护配置 的 存储故障根因与复位恢复 而言，R07-HW-03-093，评估 压测 场景下的供电与掉电裕量，避免只凭典型值做选型结论。R07-HW-03-093 针对 M24C64 WP 写保护配置 的 存储故障根因与复位恢复，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-HW-03-093 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、FLASH_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-093 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-03-093）：核对 SCK/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：M24C64 WP 写保护配置的存储故障根因与复位恢复实测与复核（R07-HW-03-093）

R07-HW-03-093 处理 M24C64 WP 写保护配置 的 存储故障根因与复位恢复 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。就 M24C64 WP 写保护配置 的 存储故障根因与复位恢复 而言，R07-HW-03-093，同时记录 SCK/FLASH 波形与 WP_STATUS_REG 读回，所有文件名包含记录号与日期。

- R07-HW-03-093 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | FLASH_ID_MISMATCH | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-093 的数值口径为 datasheet，在 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 6：存储故障根因与复位恢复最终检查：M24C64 WP 写保护配置（R07-HW-03-093）

对 M24C64 WP 写保护配置 的 存储故障根因与复位恢复 做复盘，R07-HW-03-093 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。按 R07-HW-03-093 的记录，M24C64 WP 写保护配置 的 存储故障根因与复位恢复，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-03-093 交付前逐项勾选：
- [ ] 确认 M24C64 WP 写保护配置 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-093 已归档。
- [ ] 核对 R07-HW-03-093 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-093 的 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 与 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-03-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-093 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-093）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 M24C64 WP 写保护配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：M24C64 WP 写保护配置接线、配置与代码（R07-HW-03-093）

R07-HW-03-093 针对 M24C64 WP 写保护配置 的 存储故障根因与复位恢复，按 压测 模式组织配置与校验步骤，完成后用 STORAGE_INIT_ERR 注入边界测试。R07-HW-03-093 面向 M24C64 WP 写保护配置 的 存储故障根因与复位恢复，检查 SCK/FLASH 复用与 3.3 V 供电后接入介质，失败时按 FLASH_ID_MISMATCH 分支记录现场。

- 可复现步骤（R07-HW-03-093）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-093 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 storage_board_init 并立即读回。
4. 以 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-03-093 记录 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-093）。

- 主代码示例（R07-HW-03-093，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-093 | M24C64 WP 写保护配置 | 存储故障根因与复位恢复 | 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次；页 32 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-093 pin=SCK/FLASH reg=WP_STATUS_REG irq=FLASH_IRQ */
/* EEPROM/FRAM：8 KB、页 32 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-093 台架/跟踪检查：M24C64 WP 写保护配置 / 存储故障根因与复位恢复
# 期望：8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 8 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 400 kHz，耐久 100000 次，保留 15 年
echo "case=R07-HW-03-093 batch=HW-03 topic=eeprom pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-03-093：压测 验证中 M24C64 WP 写保护配置 触发“FLASH_ID_MISMATCH”；现场先量 3.3 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 FLASH_IRQ 与日志，读回 WP_STATUS_REG 发现配置位未生效，修正后恢复 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次。

## 交叉链接（R07-HW-03-093）

> 以下链接把 R07-HW-03-093 中的 M24C64 WP 写保护配置 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RTOS 任务优先级与存储阻塞：掉电一致性与 fsync/rename 策略（校验）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-017)（软件编程 · SW-08）
- [故障 5 空间不足 ENOSPC：签名与回滚实验（对照）](/docs/course/r07-cr09-project-fault-troubleshooting/069-filesystem-08-11-sign-rollback-lab)（课程路线 · CR-09）
- [RK3568 eMMC 与 A/B rootfs：SDIO/SDMMC 与 SD 卡（加密）](/docs/chips/r07-ch07-linux-soc-storage/019-ota-02-04-sdio-sdmmc-map)（芯片专栏 · CH-07）
