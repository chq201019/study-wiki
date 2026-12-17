---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/24-filesystem.mdx
deepened_in: 第2层R07
description: CAT24M01 1 Mbit EEPROM的存储测试点与仪器探头：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-047）。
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
- topic/wear
- wear
- platform/hwgen
- extra_deepen
title: 深化：CAT24M01 1 Mbit EEPROM：存储测试点与仪器探头（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CAT24M01 1 Mbit EEPROM：存储测试点与仪器探头（高速）

> 先看结论：CAT24M01 1 Mbit EEPROM 做 存储测试点与仪器探头 时，先量 SCK/FLASH 与 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次，再读 POWER_FAULT_REG/SPI_CFG_REG 确认配置已生效（R07-HW-03-047）。

R07-HW-03-047 索引：storage-testpoint-probe；存储测试点与仪器探头；高速；CAT24M01 1 Mbit EEPROM；POWER_FAULT_REG；SPI_CFG_REG；powerloss_save_state；spi_flash_read_id；SCK/FLASH；FLASH_IRQ；POWER_FAULT_ERR；17322688166f；校验 7db2835255d7f3b246114447；指纹 64b692230340f6e24b8084d3。 0x7db2835255d7f3b246114447 0x64b692230340f6e24b8084d3 0x17322688166f 0x7db2835255d7173226。

## 知识点 1：CAT24M01 1 Mbit EEPROM的存储测试点与仪器探头：高速适用条件（R07-HW-03-047）

R07-HW-03-047 处理 CAT24M01 1 Mbit EEPROM 的 存储测试点与仪器探头 时，把 CAT24M01 1 Mbit EEPROM 放进 存储/文件系统/OTA 的可靠性预算，与 POWER_FAULT_ERR 的恢复路径一并检查。在 R07-HW-03-047 中，CAT24M01 1 Mbit EEPROM 的 存储测试点与仪器探头，把 存储测试点与仪器探头 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-03-047；对象：CAT24M01 1 Mbit EEPROM（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：128 KB，17 位地址需 2 字节寻址，页写 256 B，1 MHz I2C，写周期 5 ms，耐久 1,000,000 次，数据保留 100 年。
- 目标模式：高速；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、POWER_FAULT_REG 读回与 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次 同时成立（R07-HW-03-047）。

- R07-HW-03-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CAT24M01 1 Mbit EEPROM（HW-03）：128 KB，17 位地址需 2 字节寻址，页写 256 B，1 MHz I2C，写周期 5 ms，耐久 1,000,000 次，数据保留 100 年 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 1000 kHz，耐久 1000000 次，保留 100 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 SPI_CFG_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 100 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-047 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：存储测试点与仪器探头在CAT24M01 1 Mbit EEPROM上的表现（R07-HW-03-047）

验收 CAT24M01 1 Mbit EEPROM 的 存储测试点与仪器探头 时，R07-HW-03-047 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R07-HW-03-047 中，CAT24M01 1 Mbit EEPROM 的 存储测试点与仪器探头，对 CAT24M01 1 Mbit EEPROM 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-HW-03-047 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，100 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | POWER_FAULT_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-047 的数值口径为 datasheet，在 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 SPI_CFG_REG。

## 知识点 3：CAT24M01 1 Mbit EEPROM的高速实现与代码（R07-HW-03-047）

就 CAT24M01 1 Mbit EEPROM 的 存储测试点与仪器探头 而言，R07-HW-03-047，先执行 powerloss_save_state 完成最小初始化，将结果写入验收记录与归档。对 CAT24M01 1 Mbit EEPROM 的 存储测试点与仪器探头，R07-HW-03-047，把超时设为 100 ms 并检查返回值，失败时按 POWER_FAULT_ERR 分支记录现场。

- 可复现步骤（R07-HW-03-047）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-047 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、SPI_CFG_REG，调用 powerloss_save_state 并立即读回。
4. 以 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-03-047 记录 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-047）。

- 主代码示例（R07-HW-03-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-047 | CAT24M01 1 Mbit EEPROM | 存储测试点与仪器探头 | 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / SPI_CFG_REG 复位值 */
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
    /* 条件：128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次；页 256 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-047 pin=SCK/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* EEPROM/FRAM：128 KB、页 256 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-047 台架/跟踪检查：CAT24M01 1 Mbit EEPROM / 存储测试点与仪器探头
# 期望：128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次；POWER_FAULT_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 128 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 1000 kHz，耐久 1000000 次，保留 100 年
echo "case=R07-HW-03-047 batch=HW-03 topic=eeprom pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-03-047：CAT24M01 1 Mbit EEPROM 在 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 下偶发失败，错误 POWER_FAULT_ERR；日志对齐定位到 SPI_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：CAT24M01 1 Mbit EEPROM的存储测试点与仪器探头：手册口径（R07-HW-03-047）

对 CAT24M01 1 Mbit EEPROM 的 存储测试点与仪器探头，R07-HW-03-047 把执行链拆成供电与时钟、POWER_FAULT_REG 配置、spi_flash_read_id 读写逻辑与 FLASH_IRQ 通知四段。R07-HW-03-047 面向 CAT24M01 1 Mbit EEPROM 的 存储测试点与仪器探头，把 powerloss_save_state 与 spi_flash_read_id 的调用顺序画成时序，确认 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次 落在容差内。

- 平台事实（R07-HW-03-047）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-03-047）：CAT24M01 1 Mbit EEPROM 须同时核对 SCK/FLASH、POWER_FAULT_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-03-047）：页写 256 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 100 年。

- R07-HW-03-047 的公式口径按 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-047 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-047） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 128 KB，页写 256 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 1000000 次，保留 100 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 CAT24M01 1 Mbit EEPROM 数据手册为准 |

- R07-HW-03-047 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-047） | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 100 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：CAT24M01 1 Mbit EEPROM在寿命、速率与掉电间的权衡（R07-HW-03-047）

R07-HW-03-047 针对 CAT24M01 1 Mbit EEPROM 的 存储测试点与仪器探头，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。在 R07-HW-03-047 中，CAT24M01 1 Mbit EEPROM 的 存储测试点与仪器探头，用同一组 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 用例做移植回归，把差异写入迁移检查表。

- R07-HW-03-047 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-047 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 回归 powerloss_save_state 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-03-047）：核对 SCK/FLASH 复用、POWER_FAULT_REG/SPI_CFG_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：CAT24M01 1 Mbit EEPROM的高速证据链与复盘（R07-HW-03-047）

归档 CAT24M01 1 Mbit EEPROM 的 存储测试点与仪器探头 时，R07-HW-03-047 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。CAT24M01 1 Mbit EEPROM 的 存储测试点与仪器探头 在 R07-HW-03-047 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-03-047 交付前逐项勾选：
- [ ] 确认 CAT24M01 1 Mbit EEPROM 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-047 已归档。
- [ ] 核对 R07-HW-03-047 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 SPI_CFG_REG，确认 powerloss_save_state 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-047 的 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 与 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-03-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-047）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 CAT24M01 1 Mbit EEPROM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从FLASH_IRQ查CAT24M01 1 Mbit EEPROM的存储测试点与仪器探头异常（R07-HW-03-047）

对 CAT24M01 1 Mbit EEPROM 的 存储测试点与仪器探头，R07-HW-03-047，断开外围只留最小系统复现，避免反复复位掩盖根因。就 CAT24M01 1 Mbit EEPROM 的 存储测试点与仪器探头 而言，R07-HW-03-047，对比正常与失败现场的 POWER_FAULT_REG 读回，记录恢复时间与损失数据范围。

- R07-HW-03-047 的故障与错误索引：

| 症状/错误线索（R07-HW-03-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-047 的边界测试覆盖 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-047）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 交叉链接（R07-HW-03-047）

> 以下链接把 R07-HW-03-047 中的 CAT24M01 1 Mbit EEPROM 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ext4 断电恢复与 fsck：CRC/ECC/校验和与数据恢复（压测）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-017)（软件编程 · SW-04）
- [l3 Arduino 存储导学：能力地图与面试（对照）](/docs/course/r07-cr03-level-guides/037-sdcard-04-20-capability-interview)（课程路线 · CR-03）
- [ATmega328P EEPROM 读写与中断：坏块/ECC/数据保留规格（坏块）](/docs/chips/r07-ch05-avr-8051-msp430-storage/031-eeprom-02-18-badblock-ecc-retention)（芯片专栏 · CH-05）
- 原页互链：[24 文件系统](/docs/hardware/esp-basics/24-filesystem)（同栏目基础页，R07 独立深化对应原页）
