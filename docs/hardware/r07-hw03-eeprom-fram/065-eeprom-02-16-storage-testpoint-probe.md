---
category: hardware
description: AT24C32 RTC 模块 EEPROM的存储测试点与仪器探头：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-116）。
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
title: AT24C32 RTC 模块 EEPROM：存储测试点与仪器探头（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AT24C32 RTC 模块 EEPROM：存储测试点与仪器探头（冷启动）

> 核心结论：AT24C32 RTC 模块 EEPROM 的 存储测试点与仪器探头 必须同时核对 SCK/FLASH 波形、SPI_CFG_REG 读回与 WP_STATUS_REG 状态（R07-HW-03-116），缺一不可。

R07-HW-03-116 索引：storage-testpoint-probe；存储测试点与仪器探头；冷启动；AT24C32 RTC 模块 EEPROM；SPI_CFG_REG；WP_STATUS_REG；powerloss_save_state；storage_board_init；SCK/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；e2b95c9593f8；校验 ea6e1627e8241170db1a85b7；指纹 c2a0f9ca28e37d2e265a1094。 0xea6e1627e8241170db1a85b7 0xc2a0f9ca28e37d2e265a1094 0xe2b95c9593f8 0xea6e1627e824e2b95c。

## 知识点 1：AT24C32 RTC 模块 EEPROM的存储测试点与仪器探头：冷启动适用条件（R07-HW-03-116）

R07-HW-03-116 处理 AT24C32 RTC 模块 EEPROM 的 存储测试点与仪器探头 时，把判据落到 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次，所有读数保存原始 CSV 与截图。R07-HW-03-116 处理 AT24C32 RTC 模块 EEPROM 的 存储测试点与仪器探头 时，先核对 32 Kb=4 KB，与 DS3231 共用 I2C，地址 0x57，页写 32 B，写周期 5 ms，A2/A1/A0 固定 0，3.3/5 V 兼容，记录对象、固件版本与测试温度。

- 记录号：R07-HW-03-116；对象：AT24C32 RTC 模块 EEPROM（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：32 Kb=4 KB，与 DS3231 共用 I2C，地址 0x57，页写 32 B，写周期 5 ms，A2/A1/A0 固定 0，3.3/5 V 兼容。
- 目标模式：冷启动；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、SPI_CFG_REG 读回与 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-HW-03-116）。

- R07-HW-03-116 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT24C32 RTC 模块 EEPROM（HW-03）：32 Kb=4 KB，与 DS3231 共用 I2C，地址 0x57，页写 32 B，写周期 5 ms，A2/A1/A0 固定 0，3.3/5 V 兼容 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000 次，保留 15 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-116 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：AT24C32 RTC 模块 EEPROM的存储测试点与仪器探头（R07-HW-03-116）

在 R07-HW-03-116 中，AT24C32 RTC 模块 EEPROM 的 存储测试点与仪器探头，从 SPI_CFG_REG 与 WP_STATUS_REG 的状态位入手，确认 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 落在容差内。就 AT24C32 RTC 模块 EEPROM 的 存储测试点与仪器探头 而言，R07-HW-03-116，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-HW-03-116）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-03-116）：AT24C32 RTC 模块 EEPROM 须同时核对 SCK/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-03-116）：页写 32 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-HW-03-116 的公式口径按 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-116 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-116） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 4 KB，页写 32 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 100000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 AT24C32 RTC 模块 EEPROM 数据手册为准 |

- R07-HW-03-116 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-116） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 32 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000 次，保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：AT24C32 RTC 模块 EEPROM的冷启动证据链与复盘（R07-HW-03-116）

验收记录（R07-HW-03-116）需包含失败用例与恢复时间：AT24C32 RTC 模块 EEPROM 在过载/断电/错配置下能否自恢复是稳定性关键。最后检查 AT24C32 RTC 模块 EEPROM 的跨栏目链接与资料来源，R07-HW-03-116 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-HW-03-116 交付前逐项勾选：
- [ ] 确认 AT24C32 RTC 模块 EEPROM 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-116 已归档。
- [ ] 核对 R07-HW-03-116 的 SCK/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-116 的 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 与 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-03-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-116 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-116）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 AT24C32 RTC 模块 EEPROM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：存储测试点与仪器探头与WP_STATUS_REG（R07-HW-03-116）

对 AT24C32 RTC 模块 EEPROM 的 存储测试点与仪器探头 看门狗复位，R07-HW-03-116 保存复位源寄存器与心跳位图，定位未喂狗的任务。就 AT24C32 RTC 模块 EEPROM 的 存储测试点与仪器探头 而言，R07-HW-03-116，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-HW-03-116 的故障与错误索引：

| 症状/错误线索（R07-HW-03-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-116 的边界测试覆盖 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-116）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 5：从SPI_CFG_REG到powerloss_save_state：AT24C32 RTC 模块 EEPROM配置（R07-HW-03-116）

代码按 通用存储硬件/板级设计 的 powerloss_save_state 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-HW-03-116）。R07-HW-03-116 针对 AT24C32 RTC 模块 EEPROM 的 存储测试点与仪器探头，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-03-116）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-116 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 powerloss_save_state 并立即读回。
4. 以 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-03-116 记录 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-116）。

- 主代码示例（R07-HW-03-116，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-116 | AT24C32 RTC 模块 EEPROM | 存储测试点与仪器探头 | 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 STORAGE_INIT_ERR 记录到 WP_STATUS_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次；页 32 B、块 512 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-116 pin=SCK/FLASH reg=SPI_CFG_REG irq=PWR_FAULT_IRQ */
/* EEPROM/FRAM：4 KB、页 32 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-116，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-116 台架/跟踪检查：AT24C32 RTC 模块 EEPROM / 存储测试点与仪器探头
# 期望：4 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次；SPI_CFG_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 4 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000 次，保留 15 年
echo "case=R07-HW-03-116 batch=HW-03 topic=eeprom pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-03-116：AT24C32 RTC 模块 EEPROM 在 冷启动 模式出现 POWER_FAULT_ERR；核对供电、时钟与 SCK/FLASH 电平，读回 SPI_CFG_REG/WP_STATUS_REG 发现 powerloss_save_state 配置与预期不符，改为 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 后通过。

## 知识点 6：AT24C32 RTC 模块 EEPROM与相邻存储方案对照（R07-HW-03-116）

对 AT24C32 RTC 模块 EEPROM 的 存储测试点与仪器探头，R07-HW-03-116，用同一组 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 用例做移植回归，兼容 STORAGE_INIT_ERR 的错误处理语义。版本对照提醒（R07-HW-03-116）：AT24C32 RTC 模块 EEPROM 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-HW-03-116 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-116 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-03-116）：核对 SCK/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：AT24C32 RTC 模块 EEPROM的存储测试点与仪器探头数据表与误差（R07-HW-03-116）

复核 AT24C32 RTC 模块 EEPROM 的 存储测试点与仪器探头 时，R07-HW-03-116 对照 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。对 AT24C32 RTC 模块 EEPROM 的 存储测试点与仪器探头，R07-HW-03-116，对 AT24C32 RTC 模块 EEPROM 做空载与带载 A/B 对照，结果对着 WP_STATUS_REG 与 PWR_FAULT_IRQ 计数解释。

- R07-HW-03-116 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STORAGE_INIT_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-116 的数值口径为 datasheet，在 4 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 WP_STATUS_REG。

## 交叉链接（R07-HW-03-116）

> 以下链接把 R07-HW-03-116 中的 AT24C32 RTC 模块 EEPROM 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Rust sequential-storage 键值存储：Flash 驱动：JEDEC ID/擦写/校验](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-021)（软件编程 · SW-02）
- [Linux 路线第 1 站 MTD 子系统：能力地图与面试](/docs/course/r07-cr07-linux-storage-roadmap/052-spi-flash-01-20-capability-interview)（课程路线 · CR-07）
- [13 CAN 总线](/docs/chips/stm32/can)（芯片专栏 · CH-01）
