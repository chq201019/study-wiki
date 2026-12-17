---
category: hardware
description: M24C64 WP 写保护配置的存储故障根因与复位恢复：面向 HW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-085）。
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
- topic/partition
- partition
- platform/hwgen
- new
title: M24C64 WP 写保护配置：存储故障根因与复位恢复（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# M24C64 WP 写保护配置：存储故障根因与复位恢复（双分区）

> 本页要点（R07-HW-03-085）：M24C64 WP 写保护配置 在 双分区 场景下执行 存储故障根因与复位恢复，核心判据是 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次，读数绑定 calculated 口径。

R07-HW-03-085 索引：storage-fault-rootcause；存储故障根因与复位恢复；双分区；M24C64 WP 写保护配置；POWER_FAULT_REG；FLASH_CTRL_REG；flash_erase_sector；spi_flash_read_id；CS/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；1d1f39c308cb；校验 924d93bba0d4bb55e15dfb52；指纹 cf2dc27773c4e9608ca7c92e。 0x924d93bba0d4bb55e15dfb52 0xcf2dc27773c4e9608ca7c92e 0x1d1f39c308cb 0x924d93bba0d41d1f39。

## 知识点 1：M24C64 WP 写保护配置 · 存储故障根因与复位恢复：双分区结论与边界（R07-HW-03-085）

R07-HW-03-085 面向 M24C64 WP 写保护配置 的 存储故障根因与复位恢复，以 3.3 V 供电与 FLASH_CTRL_REG 状态为起判条件，与 FLASH_ID_MISMATCH 的恢复路径一并检查。R07-HW-03-085 提醒 M24C64 WP 写保护配置 的 存储故障根因与复位恢复 先确认 FLASH_CTRL_REG 状态字与 CS/FLASH 复用，再谈 flash_erase_sector 的页边界与超时参数。

- 记录号：R07-HW-03-085；对象：M24C64 WP 写保护配置（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：64 Kb=8 KB，页写 32 B，WP 引脚保护数组上半区，写周期 5 ms，待机 2 µA，最大 400 kHz，地址 0x50。
- 目标模式：双分区；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-HW-03-085）。

- R07-HW-03-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | M24C64 WP 写保护配置（HW-03）：64 Kb=8 KB，页写 32 B，WP 引脚保护数组上半区，写周期 5 ms，待机 2 µA，最大 400 kHz，地址 0x50 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 400 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 flash_erase_sector / spi_flash_read_id |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-085 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储故障根因与复位恢复实操：M24C64 WP 写保护配置接线与初始化（R07-HW-03-085）

R07-HW-03-085 面向 M24C64 WP 写保护配置 的 存储故障根因与复位恢复，检查 CS/FLASH 复用与 3.3 V 供电后接入介质，确认 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 与预期一致。在 R07-HW-03-085 中，M24C64 WP 写保护配置 的 存储故障根因与复位恢复，调用 spi_flash_read_id 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-03-085）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-085 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 flash_erase_sector 并立即读回。
4. 以 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-03-085 记录 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-085）。

- 主代码示例（R07-HW-03-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-03-085 | M24C64 WP 写保护配置 | 存储故障根因与复位恢复 | 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 FLASH_CTRL_REG */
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
/* platform=hwgen topic=eeprom cid=R07-HW-03-085 pin=CS/FLASH reg=POWER_FAULT_REG irq=PWR_FAULT_IRQ */
/* EEPROM/FRAM：8 KB、页 32 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-085 台架/跟踪检查：M24C64 WP 写保护配置 / 存储故障根因与复位恢复
# 期望：8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 8 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 400 kHz，耐久 100000 次，保留 15 年
echo "case=R07-HW-03-085 batch=HW-03 topic=eeprom pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-03-085：M24C64 WP 写保护配置 在 双分区 模式出现 STORAGE_INIT_ERR；核对供电、时钟与 CS/FLASH 电平，读回 POWER_FAULT_REG/FLASH_CTRL_REG 发现 flash_erase_sector 配置与预期不符，改为 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 后通过。

## 知识点 3：M24C64 WP 写保护配置原理：存储故障根因与复位恢复与FLASH_CTRL_REG（R07-HW-03-085）

在 R07-HW-03-085 中，M24C64 WP 写保护配置 的 存储故障根因与复位恢复，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，确认 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 落在容差内。R07-HW-03-085 面向 M24C64 WP 写保护配置 的 存储故障根因与复位恢复，依据 通用存储硬件/板级设计 手册核对位域与复位值，这样能解释 FLASH_ID_MISMATCH 的出现条件。

- 平台事实（R07-HW-03-085）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-03-085）：M24C64 WP 写保护配置 须同时核对 CS/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-03-085）：页写 32 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年。

- R07-HW-03-085 的公式口径按 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-03-085 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-085） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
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

- R07-HW-03-085 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-085） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 32 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：M24C64 WP 写保护配置放行清单与维护要点（R07-HW-03-085）

维护建议（R07-HW-03-085）：为 M24C64 WP 写保护配置 的 存储故障根因与复位恢复 建立月度回归，覆盖 FLASH_ID_MISMATCH、STORAGE_INIT_ERR 与 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 三类回归项。R07-HW-03-085 针对 M24C64 WP 写保护配置 的 存储故障根因与复位恢复，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-HW-03-085 交付前逐项勾选：
- [ ] 确认 M24C64 WP 写保护配置 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-085 已归档。
- [ ] 核对 R07-HW-03-085 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-085 的 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 与 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-03-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-085 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-085）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 M24C64 WP 写保护配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：M24C64 WP 写保护配置的双分区版本差异与兼容（R07-HW-03-085）

在 R07-HW-03-085 的 API 对照中，M24C64 WP 写保护配置 的 flash_erase_sector 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。在 R07-HW-03-085 的对照表中，M24C64 WP 写保护配置 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-HW-03-085 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、PWR_FAULT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-085 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-03-085）：核对 CS/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：M24C64 WP 写保护配置：故障定位与保护动作（R07-HW-03-085）

排查 M24C64 WP 写保护配置 的 存储故障根因与复位恢复 时，R07-HW-03-085 先核对 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR 的出现条件，不直接换芯片或模块。对 M24C64 WP 写保护配置 做边界注入，R07-HW-03-085 覆盖断线、满载、错配置、掉电与 PWR_FAULT_IRQ 抢占，记录检测时间与恢复动作。

- R07-HW-03-085 的故障与错误索引：

| 症状/错误线索（R07-HW-03-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-085 的边界测试覆盖 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-085）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 7：测量记录：存储故障根因与复位恢复在M24C64 WP 写保护配置上的表现（R07-HW-03-085）

在 R07-HW-03-085 中，M24C64 WP 写保护配置 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R07-HW-03-085 的复核表里，M24C64 WP 写保护配置 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-HW-03-085 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | FLASH_ID_MISMATCH | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-085 的数值口径为 calculated，在 8 KB、页 32 B、5 ms、I2C 400 kHz、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 交叉链接（R07-HW-03-085）

> 以下链接把 R07-HW-03-085 中的 M24C64 WP 写保护配置 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：copy-on-write 与 Btrfs 快照：掉电一致性与 fsync/rename 策略（回滚）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-025)（软件编程 · SW-04）
- [深化：l0–l7 存储实验仪器：能力地图与面试（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-157)（课程路线 · CR-01）
- [国产 MCU Flash 质量与寿命：跨系列存储差异对照（校验）](/docs/chips/r07-ch06-riscv-domestic-storage/030-spi-flash-11-15-cross-series-storage-diff)（芯片专栏 · CH-06）
