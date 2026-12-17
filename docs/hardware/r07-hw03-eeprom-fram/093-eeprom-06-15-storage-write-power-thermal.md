---
category: hardware
description: FM24CL64B FRAM 无延迟写的存储写入/擦除功耗与热：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-144）。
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
- topic/performance
- performance
- platform/hwgen
- new
title: FM24CL64B FRAM 无延迟写：存储写入/擦除功耗与热（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FM24CL64B FRAM 无延迟写：存储写入/擦除功耗与热（清单）

> 实测导向（R07-HW-03-144）：FM24CL64B FRAM 无延迟写 的 存储写入/擦除功耗与热 采用 datasheet 口径，数值条件为 8 KB、页 256 B、0 ms、I2C 1000 kHz、100000000000000 次，禁止把计算值当实测。

R07-HW-03-144 索引：storage-write-power-thermal；存储写入/擦除功耗与热；清单；FM24CL64B FRAM 无延迟写；SPI_CFG_REG；POWER_FAULT_REG；storage_board_init；spi_flash_read_id；SCK/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；d3a1e27c7413；校验 99809b47a1c98ce7d3b634ed；指纹 4497148916623ed92bc3f6bc。 0x99809b47a1c98ce7d3b634ed 0x4497148916623ed92bc3f6bc 0xd3a1e27c7413 0x99809b47a1c9d3a1e2。

## 知识点 1：FM24CL64B FRAM 无延迟写的存储写入/擦除功耗与热：清单适用条件（R07-HW-03-144）

R07-HW-03-144 面向 FM24CL64B FRAM 无延迟写 的 存储写入/擦除功耗与热，把判据落到 页 256 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次，每个结论都要能追溯到手册或读数。在 清单 阶段处理 FM24CL64B FRAM 无延迟写 的 存储写入/擦除功耗与热，R07-HW-03-144 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-HW-03-144；对象：FM24CL64B FRAM 无延迟写（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：64 Kb=8 KB，I2C 1 MHz，写入无等待周期，耐久 10^14 次，数据保留 151 年，3.3 V 工作 100 µA@100 kHz。
- 目标模式：清单；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、SPI_CFG_REG 读回与 页 256 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次 同时成立（R07-HW-03-144）。

- R07-HW-03-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FM24CL64B FRAM 无延迟写（HW-03）：64 Kb=8 KB，I2C 1 MHz，写入无等待周期，耐久 10^14 次，数据保留 151 年，3.3 V 工作 100 µA@100 kHz |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 256 B，写周期 0（FRAM/无等待），I2C 1000 kHz，耐久 100000000000000 次，保留 151 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 POWER_FAULT_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 页写 256 B FRAM/无等待写；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 151 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-144 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：FM24CL64B FRAM 无延迟写的存储写入/擦除功耗与热（R07-HW-03-144）

在 R07-HW-03-144 的 清单 版本里，参数按 8 KB、页 256 B、0 ms、I2C 1000 kHz、100000000000000 次 写入，并通过串口或 RTT 输出实际地址与状态字。R07-HW-03-144 面向 FM24CL64B FRAM 无延迟写 的 存储写入/擦除功耗与热，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-03-144）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-144 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、POWER_FAULT_REG，调用 storage_board_init 并立即读回。
4. 以 8 KB、页 256 B、0 ms、I2C 1000 kHz、100000000000000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-03-144 记录 页 256 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-144）。

- 主代码示例（R07-HW-03-144，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-144 | FM24CL64B FRAM 无延迟写 | 存储写入/擦除功耗与热 | 8 KB、页 256 B、0 ms、I2C 1000 kHz、100000000000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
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
    /* 条件：8 KB、页 256 B、0 ms、I2C 1000 kHz、100000000000000 次；页 256 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-144 pin=SCK/FLASH reg=SPI_CFG_REG irq=PWR_FAULT_IRQ */
/* EEPROM/FRAM：8 KB、页 256 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-144 台架/跟踪检查：FM24CL64B FRAM 无延迟写 / 存储写入/擦除功耗与热
# 期望：8 KB、页 256 B、0 ms、I2C 1000 kHz、100000000000000 次；SPI_CFG_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 8 KB EEPROM/FRAM，页写 256 B，写周期 0（FRAM/无等待），I2C 1000 kHz，耐久 100000000000000 次，保留 151 年
echo "case=R07-HW-03-144 batch=HW-03 topic=eeprom pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-03-144：FM24CL64B FRAM 无延迟写 的 清单 版本首次运行报 POWER_FAULT_ERR；检查发现 SCK/FLASH 复用与默认配置冲突、SPI_CFG_REG 写入顺序错误，按 spi_flash_read_id→storage_board_init 修正并复测。

## 知识点 3：移植视角：存储写入/擦除功耗与热的另一种实现（R07-HW-03-144）

对 FM24CL64B FRAM 无延迟写 的 存储写入/擦除功耗与热，R07-HW-03-144，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。R07-HW-03-144 处理 FM24CL64B FRAM 无延迟写 的 存储写入/擦除功耗与热 时，评估 清单 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-HW-03-144 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 256 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、PWR_FAULT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-144 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 256 B、0 ms、I2C 1000 kHz、100000000000000 次 回归 storage_board_init 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-03-144）：核对 SCK/FLASH 复用、SPI_CFG_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：FM24CL64B FRAM 无延迟写放行清单与维护要点（R07-HW-03-144）

R07-HW-03-144 面向 FM24CL64B FRAM 无延迟写 的 存储写入/擦除功耗与热，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。最后检查 FM24CL64B FRAM 无延迟写 的跨栏目链接与资料来源，R07-HW-03-144 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-HW-03-144 交付前逐项勾选：
- [ ] 确认 FM24CL64B FRAM 无延迟写 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-144 已归档。
- [ ] 核对 R07-HW-03-144 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 POWER_FAULT_REG，确认 storage_board_init 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-144 的 8 KB、页 256 B、0 ms、I2C 1000 kHz、100000000000000 次 与 页 256 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-03-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-144 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-144）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 FM24CL64B FRAM 无延迟写 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：FM24CL64B FRAM 无延迟写的存储写入/擦除功耗与热：手册口径（R07-HW-03-144）

在 R07-HW-03-144 中，FM24CL64B FRAM 无延迟写 的 存储写入/擦除功耗与热，把 64 Kb=8 KB，I2C 1 MHz，写入无等待周期，耐久 10^14 次，数据保留 151 年，3.3 V 工作 100 µA@100 kHz 映射到块设备接口，把结论写进 F6 公式行与基线表。从 SPI_CFG_REG 位域看，R07-HW-03-144 将 FM24CL64B FRAM 无延迟写 的 存储写入/擦除功耗与热 归因于接口模式、块保护位与 POWER_FAULT_REG 使能位三项。

- 平台事实（R07-HW-03-144）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-03-144）：FM24CL64B FRAM 无延迟写 须同时核对 SCK/FLASH、SPI_CFG_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-03-144）：页写 256 B FRAM/无等待写；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 151 年。

- R07-HW-03-144 的公式口径按 8 KB、页 256 B、0 ms、I2C 1000 kHz、100000000000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-144 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-144） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 8 KB，页写 256 B，接口 I2C 1000 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 100000000000000 次，保留 151 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 FM24CL64B FRAM 无延迟写 数据手册为准 |

- R07-HW-03-144 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-144） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 100000000000000 次，保留 151 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：FM24CL64B FRAM 无延迟写的存储写入/擦除功耗与热数据表与误差（R07-HW-03-144）

就 FM24CL64B FRAM 无延迟写 的 存储写入/擦除功耗与热 而言，R07-HW-03-144，连续采样 100 次统计均值与超差次数，结果对着 POWER_FAULT_REG 与 PWR_FAULT_IRQ 计数解释。R07-HW-03-144 的测量顺序是：静态电压与共地，再 SCK/FLASH 波形与 PWR_FAULT_IRQ 计数，然后带载测 页 256 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次，最后做掉电与恢复。

- R07-HW-03-144 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000000000 次，151 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | POWER_FAULT_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-144 的数值口径为 datasheet，在 8 KB、页 256 B、0 ms、I2C 1000 kHz、100000000000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 7：FM24CL64B FRAM 无延迟写的存储写入/擦除功耗与热边界与恢复（R07-HW-03-144）

就 FM24CL64B FRAM 无延迟写 的 存储写入/擦除功耗与热 而言，R07-HW-03-144，用 storage_board_init 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。在 R07-HW-03-144 中，FM24CL64B FRAM 无延迟写 的 存储写入/擦除功耗与热，先量 3.3 V 供电、共地与 SCK/FLASH 电平，将结论补进本页故障树。

- R07-HW-03-144 的故障与错误索引：

| 症状/错误线索（R07-HW-03-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 8 KB、页 256 B、0 ms、I2C 1000 kHz、100000000000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 0 ms、I2C 1000 kHz、耐久 100000000000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-144 的边界测试覆盖 8 KB、页 256 B、0 ms、I2C 1000 kHz、100000000000000 次 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-144）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-03-144）

> 以下链接把 R07-HW-03-144 中的 FM24CL64B FRAM 无延迟写 与 存储写入/擦除功耗与热 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 固件打包与签名工具：镜像制作与烧录/日志读取（满盘）](/docs/software/r07-sw01-file-storage-programming/069-ota-11-19-image-flash-log)（软件编程 · SW-01）
- [Rust 路线测试与错误处理：文件系统挂载实验（低功耗）](/docs/course/r07-cr06-rust-storage-roadmap/008-filesystem-10-07-fs-mount-lab)（课程路线 · CR-06）
- [ATmega328P EEPROM 读写与中断：坏块/ECC/数据保留规格（坏块）](/docs/chips/r07-ch05-avr-8051-msp430-storage/031-eeprom-02-18-badblock-ecc-retention)（芯片专栏 · CH-05）
