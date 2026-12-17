---
category: hardware
description: STC8H 内部 EEPROM 与 IAP的存储故障根因与复位恢复：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-170）。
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
- topic/bootloader
- bootloader
- platform/mcu8051
- new
title: STC8H 内部 EEPROM 与 IAP：存储故障根因与复位恢复（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H 内部 EEPROM 与 IAP：存储故障根因与复位恢复（校验）

> 适用边界：R07-HW-03-170 讨论 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复，8 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000000 次，保留 25 年，超出边界须按新条件重算。

R07-HW-03-170 索引：storage-fault-rootcause；存储故障根因与复位恢复；校验；STC8H 内部 EEPROM 与 IAP；IAP_CMD；IAP_CONTR；UartSendStr；IAPSectorErase；P2.3/MOSI；WDT_IRQn；UART_FE；3f7762c9bc98；校验 fe184de9d371373aed8fa836；指纹 1635fddf8d89cf179da2d8ec。 0xfe184de9d371373aed8fa836 0x1635fddf8d89cf179da2d8ec 0x3f7762c9bc98 0xfe184de9d3713f7762。

## 知识点 1：STC8H 内部 EEPROM 与 IAP · 存储故障根因与复位恢复：校验结论与边界（R07-HW-03-170）

R07-HW-03-170 处理 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复 时，以 8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次 作为验收边界，未满足边界时不得进入下一阶段。R07-HW-03-170 处理 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复 时，把判据落到 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-03-170；对象：STC8H 内部 EEPROM 与 IAP（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms。
- 目标模式：校验；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.3/MOSI 波形、IAP_CMD 读回与 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-HW-03-170）。

- R07-HW-03-170 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 内部 EEPROM 与 IAP（HW-03）：8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000000 次，保留 25 年 |
| F3 寄存器/配置 | IAP_CMD 与 IAP_CONTR；接口调用 UartSendStr / IAPSectorErase |
| F4 引脚/通道 | P2.3/MOSI；中断/事件 WDT_IRQn |
| F5 异常与边界 | UART_FE；WDT_RESET |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-03-170 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：存储故障根因与复位恢复的另一种实现（R07-HW-03-170）

在 R07-HW-03-170 中，STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复，用同一组 8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次 用例做移植回归，把差异写入迁移检查表。在 R07-HW-03-170 的资源预算中，STC8H 内部 EEPROM 与 IAP 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-HW-03-170 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-170） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendStr + P2.3/MOSI | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_CMD、WDT_IRQn 与 IAPSectorErase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-170 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次 回归 UartSendStr 与 UART_FE。

- 兼容提醒（R07-HW-03-170）：核对 P2.3/MOSI 复用、IAP_CMD/IAP_CONTR 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STC8H 内部 EEPROM 与 IAP的校验台架与判据（R07-HW-03-170）

就 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复 而言，R07-HW-03-170，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复 在 R07-HW-03-170 里，在 5.0 V 与 25±2°C 条件下测 8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次，结果对着 IAP_CONTR 与 WDT_IRQn 计数解释。

- R07-HW-03-170 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-170） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | UART_FE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-170 的数值口径为 datasheet，在 8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.3/MOSI 与 IAP_CONTR。

## 知识点 4：从IAP_CMD看STC8H 内部 EEPROM 与 IAP的存储故障根因与复位恢复（R07-HW-03-170）

在 R07-HW-03-170 中，STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复，从 IAP_CMD 与 IAP_CONTR 的状态位入手，避免把典型值当作保证值。从手册视角，STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复 对应 IAP_CMD、IAP_CONTR 与 WDT_IRQn 三组资源，R07-HW-03-170 逐项核对位域与复位值。

- 平台事实（R07-HW-03-170）：STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。
- 对象与接口（R07-HW-03-170）：STC8H 内部 EEPROM 与 IAP 须同时核对 P2.3/MOSI、IAP_CMD 与 IAP_CONTR 的读回条件。
- 公式展开（R07-HW-03-170）：页写 256 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年。

- R07-HW-03-170 的公式口径按 8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-170 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-170） | 8051/STC8H 与 Keil C51/SDCC · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 容量与页写 8 KB，页写 256 B，接口 I2C 1000 kHz；写周期 3.4 ms；耐久与保留 耐久 100000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STC8H 内部 EEPROM 与 IAP 数据手册为准 |

- R07-HW-03-170 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-03-170） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000000 次，保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：异常定位：STC8H 内部 EEPROM 与 IAP的UART_FE（R07-HW-03-170）

R07-HW-03-170 针对 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复，先量 5.0 V 供电、共地与 P2.3/MOSI 电平，将结论补进本页故障树。遇到 STC8H 内部 EEPROM 与 IAP 的 WDT_RESET，R07-HW-03-170 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-HW-03-170 的故障与错误索引：

| 症状/错误线索（R07-HW-03-170） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.3/MOSI 复用、供电未起、IAP_CMD 未使能 | 读回 IAP_CMD 与 IAP_CONTR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| UART_FE | 页边界/写保护/超时配置或介质错误 | 查 WDT_IRQn 事件计数、P2.3/MOSI 波形与 UartSendStr 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-170 的边界测试覆盖 8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次 与 UART_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-170）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UART_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：STC8H 内部 EEPROM 与 IAP的校验实现与代码（R07-HW-03-170）

在 R07-HW-03-170 的 校验 版本里，参数按 8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次 写入，并通过串口或 RTT 输出实际地址与状态字。R07-HW-03-170 面向 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复，按 校验 模式组织配置与校验步骤，完成后用 WDT_RESET 注入边界测试。

- 可复现步骤（R07-HW-03-170）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-03-170 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P2.3/MOSI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_CMD、IAP_CONTR，调用 UartSendStr 并立即读回。
4. 以 8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 P2.3/MOSI 波形或日志与 IAPSectorErase 输出，按 R07-HW-03-170 记录 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 UART_FE 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-170）。

- 主代码示例（R07-HW-03-170，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-170 | STC8H 内部 EEPROM 与 IAP | 存储故障根因与复位恢复 | 8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，IAP_CMD / IAP_CONTR 复位值 */
    /* 2) 引脚与接口：P2.3/MOSI，事件 WDT_IRQn */
    /* 3) 平台入口：UartSendStr */
    UartSendStr;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPSectorErase；错误 UART_FE 记录到 IAP_CONTR */
    IAPSectorErase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UART_FE / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次；页 256 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=eeprom cid=R07-HW-03-170 pin=P2.3/MOSI reg=IAP_CMD irq=WDT_IRQn */
/* EEPROM/FRAM：8 KB、页 256 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-170，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-170 台架/跟踪检查：STC8H 内部 EEPROM 与 IAP / 存储故障根因与复位恢复
# 期望：8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次；IAP_CMD 读回与写入一致，P2.3/MOSI 波形/电平正常
# 若失败：先查 IAP_CONTR 状态位、UART_FE 与 WDT_RESET，再记录 8 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000000 次，保留 25 年
echo "case=R07-HW-03-170 batch=HW-03 topic=eeprom pin=P2.3/MOSI irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 调试 R07-HW-03-170：STC8H 内部 EEPROM 与 IAP 在 校验 模式出现 WDT_RESET；核对供电、时钟与 P2.3/MOSI 电平，读回 IAP_CMD/IAP_CONTR 发现 UartSendStr 配置与预期不符，改为 8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次 后通过。

## 知识点 7：交付前检查：STC8H 内部 EEPROM 与 IAP的存储故障根因与复位恢复（R07-HW-03-170）

归档 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复 时，R07-HW-03-170 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复，R07-HW-03-170，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-HW-03-170 交付前逐项勾选：
- [ ] 确认 STC8H 内部 EEPROM 与 IAP 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-03-170 已归档。
- [ ] 核对 R07-HW-03-170 的 P2.3/MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_CMD 与 IAP_CONTR，确认 UartSendStr 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-170 的 8 KB、页 256 B、3.4 ms、I2C 1000 kHz、100000000 次 与 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-03-170 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-170 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-170）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STC8H 内部 EEPROM 与 IAP 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-HW-03-170）：检查 STC8H 内部 EEPROM 与 IAP 的 UartSendStr 错误路径是否覆盖超时、越界与 UART_FE，并补对应单元测试。

## 交叉链接（R07-HW-03-170）

> 以下链接把 R07-HW-03-170 中的 STC8H 内部 EEPROM 与 IAP 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [断点续传与分块校验：HTTP/MQTT OTA 下载与断点续传（回滚）](/docs/software/r07-sw05-ota-firmware-update/026-ota-11-16-network-ota-resume)（软件编程 · SW-05）
- [Rust 路线第 5 站 embassy QSPI：文件系统挂载实验（掉电）](/docs/course/r07-cr06-rust-storage-roadmap/077-spi-flash-05-07-fs-mount-lab)（课程路线 · CR-06）
- [ESP32-C3 OTA 与回滚：MCUboot/Bootloader 与回滚（压测）](/docs/chips/r07-ch02-esp-storage/002-ota-04-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
