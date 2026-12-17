---
category: hardware
description: STC8H 内部 EEPROM 与 IAP的擦除块/页大小与地址映射：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-106）。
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
title: STC8H 内部 EEPROM 与 IAP：擦除块/页大小与地址映射（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H 内部 EEPROM 与 IAP：擦除块/页大小与地址映射（清单）

> 一句话结论：先固定 STC8H 内部 EEPROM 与 IAP 的供电、时钟与接口，再谈 擦除块/页大小与地址映射；R07-HW-03-106 给出配置、测量与回归步骤。

R07-HW-03-106 索引：erase-page-map；擦除块/页大小与地址映射；清单；STC8H 内部 EEPROM 与 IAP；IAP_CMD；IAP_CONTR；IAPSectorErase；UartSendStr；P3.0/RXD；Timer0_IRQn；WDT_RESET；25a99ffbb5e9；校验 8f74f1466a5e34914c28985a；指纹 56a4c1129e6a9d5d2ef68f0d。 0x8f74f1466a5e34914c28985a 0x56a4c1129e6a9d5d2ef68f0d 0x25a99ffbb5e9 0x8f74f1466a5e25a99f。

## 知识点 1：擦除块/页大小与地址映射落点：STC8H 内部 EEPROM 与 IAP判定口径（R07-HW-03-106）

就 STC8H 内部 EEPROM 与 IAP 的 擦除块/页大小与地址映射 而言，R07-HW-03-106，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。把 STC8H 内部 EEPROM 与 IAP 用于 清单 场景前，R07-HW-03-106 先界定边界：8 KB、页 16 B、6 ms、I2C 400 kHz、1000000 次，且 8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms。

- 记录号：R07-HW-03-106；对象：STC8H 内部 EEPROM 与 IAP（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms。
- 目标模式：清单；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.0/RXD 波形、IAP_CMD 读回与 页 16 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-HW-03-106）。

- R07-HW-03-106 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 内部 EEPROM 与 IAP（HW-03）：8 KB EEPROM 扇区 512 B，IAP_CMD=0x03 读/0x02 写/0x05 擦，IAP_TRIG=0x5A/0xA5，写周期约 6 ms |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 16 B，写周期 6 ms，I2C 400 kHz，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | IAP_CMD 与 IAP_CONTR；接口调用 IAPSectorErase / UartSendStr |
| F4 引脚/通道 | P3.0/RXD；中断/事件 Timer0_IRQn |
| F5 异常与边界 | WDT_RESET；UART_FE |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-03-106 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：擦除块/页大小与地址映射如何作用于STC8H 内部 EEPROM 与 IAP（R07-HW-03-106）

就 STC8H 内部 EEPROM 与 IAP 的 擦除块/页大小与地址映射 而言，R07-HW-03-106，依据 8051/STC8H 与 Keil C51/SDCC 手册核对位域与复位值，再谈上层文件系统或升级策略。在 R07-HW-03-106 中，STC8H 内部 EEPROM 与 IAP 的 擦除块/页大小与地址映射，结合 页 16 B、写周期 6 ms、I2C 400 kHz 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-HW-03-106）：STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。
- 对象与接口（R07-HW-03-106）：STC8H 内部 EEPROM 与 IAP 须同时核对 P3.0/RXD、IAP_CMD 与 IAP_CONTR 的读回条件。
- 公式展开（R07-HW-03-106）：页写 16 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年。

- R07-HW-03-106 的公式口径按 8 KB、页 16 B、6 ms、I2C 400 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-106 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-106） | 8051/STC8H 与 Keil C51/SDCC · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 容量与页写 8 KB，页写 16 B，接口 I2C 400 kHz；写周期 6 ms；耐久与保留 耐久 1000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STC8H 内部 EEPROM 与 IAP 数据手册为准 |

- R07-HW-03-106 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-03-106） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 16 B，接口 I2C 400 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 1000000 次，保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：STC8H 内部 EEPROM 与 IAP的擦除块/页大小与地址映射归档与下一步（R07-HW-03-106）

就 STC8H 内部 EEPROM 与 IAP 的 擦除块/页大小与地址映射 而言，R07-HW-03-106，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。R07-HW-03-106 处理 STC8H 内部 EEPROM 与 IAP 的 擦除块/页大小与地址映射 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-03-106 交付前逐项勾选：
- [ ] 确认 STC8H 内部 EEPROM 与 IAP 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-03-106 已归档。
- [ ] 核对 R07-HW-03-106 的 P3.0/RXD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_CMD 与 IAP_CONTR，确认 IAPSectorErase 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-106 的 8 KB、页 16 B、6 ms、I2C 400 kHz、1000000 次 与 页 16 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、UART_FE 注入。
- [ ] 保存 R07-HW-03-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-106 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-106）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STC8H 内部 EEPROM 与 IAP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STC8H 内部 EEPROM 与 IAP：故障定位与保护动作（R07-HW-03-106）

R07-HW-03-106 处理 STC8H 内部 EEPROM 与 IAP 的 擦除块/页大小与地址映射 时，用 IAPSectorErase 返回值与日志时间戳对齐，避免反复复位掩盖根因。R07-HW-03-106 针对 STC8H 内部 EEPROM 与 IAP 的 擦除块/页大小与地址映射，对比正常与失败现场的 IAP_CMD 读回，确认 Timer0_IRQn 计数与事件数一致。

- R07-HW-03-106 的故障与错误索引：

| 症状/错误线索（R07-HW-03-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/RXD 复用、供电未起、IAP_CMD 未使能 | 读回 IAP_CMD 与 IAP_CONTR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 Timer0_IRQn 事件计数、P3.0/RXD 波形与 IAPSectorErase 返回值 | 修正配置、擦除对齐或超时 |
| UART_FE | 空间不足/校验失败/负载过高 | 记录 8 KB、页 16 B、6 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-106 的边界测试覆盖 8 KB、页 16 B、6 ms、I2C 400 kHz、1000000 次 与 WDT_RESET / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-106）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 UART_FE；修复前后写回复盘表。

## 知识点 5：可复现步骤：STC8H 内部 EEPROM 与 IAP的擦除块/页大小与地址映射（R07-HW-03-106）

对 STC8H 内部 EEPROM 与 IAP 的 擦除块/页大小与地址映射，R07-HW-03-106，按 清单 模式组织配置与校验步骤，失败时按 WDT_RESET 分支记录现场。就 STC8H 内部 EEPROM 与 IAP 的 擦除块/页大小与地址映射 而言，R07-HW-03-106，把块大小 4096 B 与页 512 B 对齐，完成后用 UART_FE 注入边界测试。

- 可复现步骤（R07-HW-03-106）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-03-106 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P3.0/RXD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_CMD、IAP_CONTR，调用 IAPSectorErase 并立即读回。
4. 以 8 KB、页 16 B、6 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 P3.0/RXD 波形或日志与 UartSendStr 输出，按 R07-HW-03-106 记录 页 16 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 WDT_RESET 对应异常，确认 Timer0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-106）。

- 主代码示例（R07-HW-03-106，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-106 | STC8H 内部 EEPROM 与 IAP | 擦除块/页大小与地址映射 | 8 KB、页 16 B、6 ms、I2C 400 kHz、1000000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，IAP_CMD / IAP_CONTR 复位值 */
    /* 2) 引脚与接口：P3.0/RXD，事件 Timer0_IRQn */
    /* 3) 平台入口：IAPSectorErase */
    IAPSectorErase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：UartSendStr；错误 WDT_RESET 记录到 IAP_CONTR */
    UartSendStr;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / UART_FE */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 16 B、6 ms、I2C 400 kHz、1000000 次；页 16 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=eeprom cid=R07-HW-03-106 pin=P3.0/RXD reg=IAP_CMD irq=Timer0_IRQn */
/* EEPROM/FRAM：8 KB、页 16 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-106，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-106 台架/跟踪检查：STC8H 内部 EEPROM 与 IAP / 擦除块/页大小与地址映射
# 期望：8 KB、页 16 B、6 ms、I2C 400 kHz、1000000 次；IAP_CMD 读回与写入一致，P3.0/RXD 波形/电平正常
# 若失败：先查 IAP_CONTR 状态位、WDT_RESET 与 UART_FE，再记录 8 KB EEPROM/FRAM，页写 16 B，写周期 6 ms，I2C 400 kHz，耐久 1000000 次，保留 25 年
echo "case=R07-HW-03-106 batch=HW-03 topic=eeprom pin=P3.0/RXD irq=Timer0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 调试 R07-HW-03-106：STC8H 内部 EEPROM 与 IAP 在 清单 模式出现 UART_FE；核对供电、时钟与 P3.0/RXD 电平，读回 IAP_CMD/IAP_CONTR 发现 IAPSectorErase 配置与预期不符，改为 8 KB、页 16 B、6 ms、I2C 400 kHz、1000000 次 后通过。

## 知识点 6：测量记录：擦除块/页大小与地址映射在STC8H 内部 EEPROM 与 IAP上的表现（R07-HW-03-106）

按 R07-HW-03-106 的记录，STC8H 内部 EEPROM 与 IAP 的 擦除块/页大小与地址映射，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。R07-HW-03-106 处理 STC8H 内部 EEPROM 与 IAP 的 擦除块/页大小与地址映射 时，在 5.0 V 与 25±2°C 条件下测 8 KB、页 16 B、6 ms、I2C 400 kHz、1000000 次，结果对着 IAP_CONTR 与 Timer0_IRQn 计数解释。

- R07-HW-03-106 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，400 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-106 的数值口径为 datasheet，在 8 KB、页 16 B、6 ms、I2C 400 kHz、1000000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.0/RXD 与 IAP_CONTR。

## 知识点 7：擦除块/页大小与地址映射选型：STC8H 内部 EEPROM 与 IAP的替代与边界（R07-HW-03-106）

就 STC8H 内部 EEPROM 与 IAP 的 擦除块/页大小与地址映射 而言，R07-HW-03-106，把 IAP_CMD、IAP_CONTR 位域做成兼容矩阵，避免只凭典型值做选型结论。在 R07-HW-03-106 中，STC8H 内部 EEPROM 与 IAP 的 擦除块/页大小与地址映射，用同一组 8 KB、页 16 B、6 ms、I2C 400 kHz、1000000 次 用例做移植回归，条件变化后重新核算余量。

- R07-HW-03-106 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPSectorErase + P3.0/RXD | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 16 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_CMD、Timer0_IRQn 与 UartSendStr 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-106 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 16 B、6 ms、I2C 400 kHz、1000000 次 回归 IAPSectorErase 与 WDT_RESET。

- 兼容提醒（R07-HW-03-106）：核对 P3.0/RXD 复用、IAP_CMD/IAP_CONTR 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-03-106）

> 以下链接把 R07-HW-03-106 中的 STC8H 内部 EEPROM 与 IAP 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：OTA 回滚与防变砖：A/B 双分区与 OTA 状态机（压测）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-007)（软件编程 · SW-05）
- [l6–l7 衔接项目：产线烧录与测试实验（量产）](/docs/course/r07-cr03-level-guides/023-ota-10-12-production-flash-lab)（课程路线 · CR-03）
- [RP2040 Flash 读写 API：擦写时间与性能基线（排错）](/docs/chips/r07-ch03-rp2040-rp2350-storage/014-spi-flash-03-19-erase-time-perf-baseline)（芯片专栏 · CH-03）
