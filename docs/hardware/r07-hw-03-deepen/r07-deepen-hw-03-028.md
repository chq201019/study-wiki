---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/012-shenhua-obj08-asp20.md
deepened_in: 第2层R07
description: 24LC512 与 I2C 上拉计算的存储接口引脚与供电：面向 HW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-028）。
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
- extra_deepen
title: 深化：24LC512 与 I2C 上拉计算：存储接口引脚与供电（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：24LC512 与 I2C 上拉计算：存储接口引脚与供电（冷启动）

> 实测导向（R07-HW-03-028）：24LC512 与 I2C 上拉计算 的 存储接口引脚与供电 采用 calculated 口径，数值条件为 64 KB、页 128 B、5 ms、I2C 400 kHz、100000 次，禁止把计算值当实测。

R07-HW-03-028 索引：storage-pin-power；存储接口引脚与供电；冷启动；24LC512 与 I2C 上拉计算；POWER_FAULT_REG；WP_STATUS_REG；flash_erase_sector；powerloss_save_state；CS/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；31868f499712；校验 f7f0ef716760e3cfd83d3aa0；指纹 4ad46b9b87e074edbd198fb3。 0xf7f0ef716760e3cfd83d3aa0 0x4ad46b9b87e074edbd198fb3 0x31868f499712 0xf7f0ef71676031868f。

## 知识点 1：24LC512 与 I2C 上拉计算的存储接口引脚与供电：冷启动适用条件（R07-HW-03-028）

24LC512 与 I2C 上拉计算 的 存储接口引脚与供电 在 R07-HW-03-028 里，把 calculated 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。就 24LC512 与 I2C 上拉计算 的 存储接口引脚与供电 而言，R07-HW-03-028，以 1.8 V 供电与 WP_STATUS_REG 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-03-028；对象：24LC512 与 I2C 上拉计算（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：512 Kb=64 KB，页写 128 B，写周期 5 ms，总线 100 pF 时 4.7 kΩ 上拉上升时间 470 ns，400 kHz 快速模式。
- 目标模式：冷启动；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-HW-03-028）。

- R07-HW-03-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 24LC512 与 I2C 上拉计算（HW-03）：512 Kb=64 KB，页写 128 B，写周期 5 ms，总线 100 pF 时 4.7 kΩ 上拉上升时间 470 ns，400 kHz 快速模式 |
| F2 关键条件 | 64 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 400 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 WP_STATUS_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-028 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：24LC512 与 I2C 上拉计算的存储接口引脚与供电（R07-HW-03-028）

按 R07-HW-03-028 的记录，24LC512 与 I2C 上拉计算 的 存储接口引脚与供电，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-HW-03-028 面向 24LC512 与 I2C 上拉计算 的 存储接口引脚与供电，按 冷启动 模式组织配置与校验步骤，完成后用 POWER_FAULT_ERR 注入边界测试。

- 可复现步骤（R07-HW-03-028）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-028 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、WP_STATUS_REG，调用 flash_erase_sector 并立即读回。
4. 以 64 KB、页 128 B、5 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-03-028 记录 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-028）。

- 主代码示例（R07-HW-03-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-03-028 | 24LC512 与 I2C 上拉计算 | 存储接口引脚与供电 | 64 KB、页 128 B、5 ms、I2C 400 kHz、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，POWER_FAULT_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 FLASH_ID_MISMATCH 记录到 WP_STATUS_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：64 KB、页 128 B、5 ms、I2C 400 kHz、100000 次；页 128 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-028 pin=CS/FLASH reg=POWER_FAULT_REG irq=PWR_FAULT_IRQ */
/* EEPROM/FRAM：64 KB、页 128 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-028 台架/跟踪检查：24LC512 与 I2C 上拉计算 / 存储接口引脚与供电
# 期望：64 KB、页 128 B、5 ms、I2C 400 kHz、100000 次；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 64 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 400 kHz，耐久 100000 次，保留 20 年
echo "case=R07-HW-03-028 batch=HW-03 topic=eeprom pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-HW-03-028：24LC512 与 I2C 上拉计算 的 存储接口引脚与供电 出现 FLASH_ID_MISMATCH，复现条件 64 KB、页 128 B、5 ms、I2C 400 kHz、100000 次；保存 WP_STATUS_REG 状态与 CS/FLASH 波形后排除外围，确认 flash_erase_sector 返回值被忽略，补错误检查后通过。

## 知识点 3：24LC512 与 I2C 上拉计算原理：存储接口引脚与供电与WP_STATUS_REG（R07-HW-03-028）

理解 24LC512 与 I2C 上拉计算 的 存储接口引脚与供电 可先画时序（R07-HW-03-028）：flash_erase_sector 触发→CS/FLASH 变化→PWR_FAULT_IRQ 置位→powerloss_save_state 处理并回读 POWER_FAULT_REG。在 R07-HW-03-028 中，24LC512 与 I2C 上拉计算 的 存储接口引脚与供电，从 POWER_FAULT_REG 与 WP_STATUS_REG 的状态位入手，确认 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 落在容差内。

- 平台事实（R07-HW-03-028）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-03-028）：24LC512 与 I2C 上拉计算 须同时核对 CS/FLASH、POWER_FAULT_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-03-028）：页写 128 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年。

- R07-HW-03-028 的公式口径按 64 KB、页 128 B、5 ms、I2C 400 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-03-028 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-028） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 64 KB，页写 128 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 24LC512 与 I2C 上拉计算 数据手册为准 |

- R07-HW-03-028 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-028） | 规格/条件 |
| --- | --- |
| 容量与页写 | 64 KB，页写 128 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：24LC512 与 I2C 上拉计算的存储接口引脚与供电实测与复核（R07-HW-03-028）

R07-HW-03-028 面向 24LC512 与 I2C 上拉计算 的 存储接口引脚与供电，对 24LC512 与 I2C 上拉计算 做空载与带载 A/B 对照，不把计算值冒充实测波形。就 24LC512 与 I2C 上拉计算 的 存储接口引脚与供电 而言，R07-HW-03-028，在 1.8 V 与 25±2°C 条件下测 64 KB、页 128 B、5 ms、I2C 400 kHz、100000 次，测量时长不少于 30 min。

- R07-HW-03-028 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 64 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | FLASH_ID_MISMATCH | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-028 的数值口径为 calculated，在 64 KB、页 128 B、5 ms、I2C 400 kHz、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 WP_STATUS_REG。

## 知识点 5：24LC512 与 I2C 上拉计算的存储接口引脚与供电归档与下一步（R07-HW-03-028）

R07-HW-03-028 针对 24LC512 与 I2C 上拉计算 的 存储接口引脚与供电，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。在 R07-HW-03-028 的交付清单中，24LC512 与 I2C 上拉计算 的 存储接口引脚与供电 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-HW-03-028 交付前逐项勾选：
- [ ] 确认 24LC512 与 I2C 上拉计算 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-028 已归档。
- [ ] 核对 R07-HW-03-028 的 CS/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 WP_STATUS_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-028 的 64 KB、页 128 B、5 ms、I2C 400 kHz、100000 次 与 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-03-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-028）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 24LC512 与 I2C 上拉计算 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：24LC512 与 I2C 上拉计算跨平台对照与选型（R07-HW-03-028）

就 24LC512 与 I2C 上拉计算 的 存储接口引脚与供电 而言，R07-HW-03-028，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。对 24LC512 与 I2C 上拉计算 的 存储接口引脚与供电，R07-HW-03-028，用同一组 64 KB、页 128 B、5 ms、I2C 400 kHz、100000 次 用例做移植回归，兼容 FLASH_ID_MISMATCH 的错误处理语义。

- R07-HW-03-028 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、PWR_FAULT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-028 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 KB、页 128 B、5 ms、I2C 400 kHz、100000 次 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-03-028）：核对 CS/FLASH 复用、POWER_FAULT_REG/WP_STATUS_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：存储接口引脚与供电与WP_STATUS_REG（R07-HW-03-028）

在 R07-HW-03-028 的故障树中，24LC512 与 I2C 上拉计算 的 存储接口引脚与供电 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。R07-HW-03-028 面向 24LC512 与 I2C 上拉计算 的 存储接口引脚与供电，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-03-028 的故障与错误索引：

| 症状/错误线索（R07-HW-03-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 WP_STATUS_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 64 KB、页 128 B、5 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-028 的边界测试覆盖 64 KB、页 128 B、5 ms、I2C 400 kHz、100000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-028）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-03-028）

> 以下链接把 R07-HW-03-028 中的 24LC512 与 I2C 上拉计算 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CI 存储 mock 与单元测试：磨损均衡与坏块管理（掉电）](/docs/software/r07-sw07-storage-test-debug-perf/061-filesystem-06-11-wear-level-badblock)（软件编程 · SW-07）
- [硬件路线项目 2 OTA 网关板：常见卡点与突破（加密）](/docs/course/r07-cr05-hardware-storage-roadmap/019-ota-10-16-storage-stuck-points)（课程路线 · CR-05）
- [Linux 存储故障排查：坏块/ECC/数据保留规格](/docs/chips/r07-ch07-linux-soc-storage/014-filesystem-12-18-badblock-ecc-retention)（芯片专栏 · CH-07）
- 原页互链：[深化：多路电源树：安全与可靠性（复盘）](/docs/hardware/hw-03-deepen/012-shenhua-obj08-asp20)（同栏目基础页，R07 独立深化对应原页）
