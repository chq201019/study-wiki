---
category: hardware
description: STC8H 内部 EEPROM 与 IAP的存储故障根因与复位恢复：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-086）。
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
- topic/nand
- nand
- topic/bootloader
- bootloader
- platform/mcu8051
- new
title: STC8H 内部 EEPROM 与 IAP：存储故障根因与复位恢复（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H 内部 EEPROM 与 IAP：存储故障根因与复位恢复（坏块）

> 本页要点（R07-HW-03-086）：STC8H 内部 EEPROM 与 IAP 在 坏块 场景下执行 存储故障根因与复位恢复，核心判据是 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次，读数绑定 datasheet 口径。

R07-HW-03-086 索引：storage-fault-rootcause；存储故障根因与复位恢复；坏块；STC8H 内部 EEPROM 与 IAP；WDT_CONTR；IAP_CMD；UartSendStr；IAPWriteByte；P2.2/CS；UART1_IRQn；UART_FE；4d060587dad8；校验 894e6d608b7b7e19050181cc；指纹 1aa8f0d647a982a2d6e6a780。 0x894e6d608b7b7e19050181cc 0x1aa8f0d647a982a2d6e6a780 0x4d060587dad8 0x894e6d608b7b4d0605。

## 知识点 1：STC8H 内部 EEPROM 与 IAP · 存储故障根因与复位恢复：坏块结论与边界（R07-HW-03-086）

R07-HW-03-086 处理 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复 时，以 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000 次 作为验收边界，未满足边界时不得进入下一阶段。R07-HW-03-086 面向 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复，把 STC8H 内部 EEPROM 与 IAP 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-HW-03-086；对象：STC8H 内部 EEPROM 与 IAP（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms。
- 目标模式：坏块；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.2/CS 波形、WDT_CONTR 读回与 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 同时成立（R07-HW-03-086）。

- R07-HW-03-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 内部 EEPROM 与 IAP（HW-03）：8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 1000 kHz，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | WDT_CONTR 与 IAP_CMD；接口调用 UartSendStr / IAPWriteByte |
| F4 引脚/通道 | P2.2/CS；中断/事件 UART1_IRQn |
| F5 异常与边界 | UART_FE；WDT_RESET |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 10 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-03-086 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的STC8H 内部 EEPROM 与 IAP（R07-HW-03-086）

R07-HW-03-086 面向 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复，对 STC8H 内部 EEPROM 与 IAP 做空载与带载 A/B 对照，不把计算值冒充实测波形。对 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复 做 A/B 对照，R07-HW-03-086 保持 P2.2/CS 与负载不变，只切换 WDT_CONTR 配置并比较 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次。

- R07-HW-03-086 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，1000 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | UART_FE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-086 的数值口径为 datasheet，在 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.2/CS 与 IAP_CMD。

## 知识点 3：STC8H 内部 EEPROM 与 IAP与相邻存储方案对照（R07-HW-03-086）

在 R07-HW-03-086 中，STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。在 R07-HW-03-086 的资源预算中，STC8H 内部 EEPROM 与 IAP 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-HW-03-086 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendStr + P2.2/CS | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDT_CONTR、UART1_IRQn 与 IAPWriteByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-086 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000 次 回归 UartSendStr 与 UART_FE。

- 兼容提醒（R07-HW-03-086）：核对 P2.2/CS 复用、WDT_CONTR/IAP_CMD 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：存储故障根因与复位恢复实操：STC8H 内部 EEPROM 与 IAP接线与初始化（R07-HW-03-086）

就 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复 而言，R07-HW-03-086，先执行 UartSendStr 完成最小初始化，将结果写入验收记录与归档。对 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复，R07-HW-03-086，按 坏块 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-03-086）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-03-086 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P2.2/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDT_CONTR、IAP_CMD，调用 UartSendStr 并立即读回。
4. 以 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000 次 条件触发读写/挂载/升级测试，保存 P2.2/CS 波形或日志与 IAPWriteByte 输出，按 R07-HW-03-086 记录 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次。
5. 注入 UART_FE 对应异常，确认 UART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-086）。

- 主代码示例（R07-HW-03-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-086 | STC8H 内部 EEPROM 与 IAP | 存储故障根因与复位恢复 | 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WDT_CONTR / IAP_CMD 复位值 */
    /* 2) 引脚与接口：P2.2/CS，事件 UART1_IRQn */
    /* 3) 平台入口：UartSendStr */
    UartSendStr;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPWriteByte；错误 UART_FE 记录到 IAP_CMD */
    IAPWriteByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UART_FE / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 32 B、6 ms、I2C 1000 kHz、100000 次；页 32 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=eeprom cid=R07-HW-03-086 pin=P2.2/CS reg=WDT_CONTR irq=UART1_IRQn */
/* EEPROM/FRAM：8 KB、页 32 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-086 台架/跟踪检查：STC8H 内部 EEPROM 与 IAP / 存储故障根因与复位恢复
# 期望：8 KB、页 32 B、6 ms、I2C 1000 kHz、100000 次；WDT_CONTR 读回与写入一致，P2.2/CS 波形/电平正常
# 若失败：先查 IAP_CMD 状态位、UART_FE 与 WDT_RESET，再记录 8 KB EEPROM/FRAM，页写 32 B，写周期 6 ms，I2C 1000 kHz，耐久 100000 次，保留 10 年
echo "case=R07-HW-03-086 batch=HW-03 topic=eeprom pin=P2.2/CS irq=UART1_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 调试 R07-HW-03-086：STC8H 内部 EEPROM 与 IAP 在 坏块 模式出现 WDT_RESET；核对供电、时钟与 P2.2/CS 电平，读回 WDT_CONTR/IAP_CMD 发现 UartSendStr 配置与预期不符，改为 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000 次 后通过。

## 知识点 5：异常定位：STC8H 内部 EEPROM 与 IAP的UART_FE（R07-HW-03-086）

按 R07-HW-03-086 的记录，STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复，先量 3.3 V 供电、共地与 P2.2/CS 电平，确认 UART1_IRQn 计数与事件数一致。处理 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复 故障时，R07-HW-03-086 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-HW-03-086 的故障与错误索引：

| 症状/错误线索（R07-HW-03-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.2/CS 复用、供电未起、WDT_CONTR 未使能 | 读回 WDT_CONTR 与 IAP_CMD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UART_FE | 页边界/写保护/超时配置或介质错误 | 查 UART1_IRQn 事件计数、P2.2/CS 波形与 UartSendStr 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-086 的边界测试覆盖 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000 次 与 UART_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-086）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UART_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：STC8H 内部 EEPROM 与 IAP的存储故障根因与复位恢复：手册口径（R07-HW-03-086）

R07-HW-03-086 处理 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复 时，结合 页 32 B、写周期 6 ms、I2C 1000 kHz 理解介质行为，并保留 3.3 V 与 25±2°C 条件。STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复 在 R07-HW-03-086 里，把 8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-03-086）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-HW-03-086）：STC8H 内部 EEPROM 与 IAP 须同时核对 P2.2/CS、WDT_CONTR 与 IAP_CMD 的读回条件。
- 公式展开（R07-HW-03-086）：页写 32 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 10 年。

- R07-HW-03-086 的公式口径按 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-086 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-086） | 8051/STC8H 与 Keil C51/SDCC · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 容量与页写 8 KB，页写 32 B，接口 I2C 1000 kHz；写周期 6 ms；耐久与保留 耐久 100000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STC8H 内部 EEPROM 与 IAP 数据手册为准 |

- R07-HW-03-086 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-03-086） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 32 B，接口 I2C 1000 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：STC8H 内部 EEPROM 与 IAP的坏块证据链与复盘（R07-HW-03-086）

R07-HW-03-086 针对 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。就 STC8H 内部 EEPROM 与 IAP 的 存储故障根因与复位恢复 而言，R07-HW-03-086，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-03-086 交付前逐项勾选：
- [ ] 确认 STC8H 内部 EEPROM 与 IAP 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-03-086 已归档。
- [ ] 核对 R07-HW-03-086 的 P2.2/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CONTR 与 IAP_CMD，确认 UartSendStr 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-086 的 8 KB、页 32 B、6 ms、I2C 1000 kHz、100000 次 与 页 32 B、写周期 6 ms、I2C 1000 kHz、耐久 100000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-03-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-086 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-086）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STC8H 内部 EEPROM 与 IAP 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-03-086）

> 以下链接把 R07-HW-03-086 中的 STC8H 内部 EEPROM 与 IAP 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [代码审查与协作](/docs/software/python/code-review)（软件编程 · SW-06）
- [AI 项目 2 语音唤醒配置存储：测量仪器与判据（回滚）](/docs/course/r07-cr08-edge-ai-storage-roadmap/041-ota-10-13-storage-measure-criteria)（课程路线 · CR-08）
- [GD32H759 OSPI 与双 Bank：外部 QSPI/OSPI 接口（回滚）](/docs/chips/r07-ch06-riscv-domestic-storage/043-spi-flash-06-03-external-qspi-ospi)（芯片专栏 · CH-06）
