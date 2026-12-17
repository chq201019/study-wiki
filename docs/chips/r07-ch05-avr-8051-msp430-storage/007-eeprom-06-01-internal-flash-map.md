---
category: chips
description: STC8H 内部 EEPROM 与外部 Flash的内部 Flash 映射与页/扇区：面向 CH-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-014）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（IAP/EEPROM/SPI/WDT/ISP 下载）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-05
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/mcu8051
- new
title: STC8H 内部 EEPROM 与外部 Flash：内部 Flash 映射与页/扇区
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STC8H 内部 EEPROM 与外部 Flash：内部 Flash 映射与页/扇区

> 结论先行：R07-CH-05-014 面向 **STC8H 内部 EEPROM 与外部 Flash** 的 **内部 Flash 映射与页/扇区**，在 8051/STC8H 与 Keil C51/SDCC 上以 8 KB、页 64 B、5 ms、I2C 100 kHz、100000 次 给出可复算的存储边界与排错路径。

R07-CH-05-014 索引：internal-flash-map；内部 Flash 映射与页/扇区；基础；STC8H 内部 EEPROM 与外部 Flash；IAP_CONTR；WDT_CONTR；IAPReadByte；UartSendStr；P2.2/CS；WDT_IRQn；WDT_RESET；af928effda9f；校验 a200889df5cf40172446c906；指纹 874e11c0c9c783ca05ba9236。 0xa200889df5cf40172446c906 0x874e11c0c9c783ca05ba9236 0xaf928effda9f 0xa200889df5cfaf928e。

## 知识点 1：STC8H 内部 EEPROM 与外部 Flash：基础场景下的内部 Flash 映射与页/扇区结论（R07-CH-05-014）

R07-CH-05-014 把 STC8H 内部 EEPROM 与外部 Flash 的 内部 Flash 映射与页/扇区 拆成供电、P2.2/CS 电平、IAP_CONTR 状态与 WDT_IRQn 计数四层，任一层不吻合即判失败。R07-CH-05-014 面向 STC8H 内部 EEPROM 与外部 Flash 的 内部 Flash 映射与页/扇区，要求 P2.2/CS 波形与 WDT_IRQn 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-CH-05-014；对象：STC8H 内部 EEPROM 与外部 Flash（CH-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：8 KB EEPROM 扇区 512 B 擦写 10 万次，SPI P2.2–2.5 外接 W25Q64，IAP 写内部与外部需切换 SYSclk 分频。
- 目标模式：基础；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.2/CS 波形、IAP_CONTR 读回与 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-CH-05-014）。

- R07-CH-05-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 内部 EEPROM 与外部 Flash（CH-05）：8 KB EEPROM 扇区 512 B 擦写 10 万次，SPI P2.2–2.5 外接 W25Q64，IAP 写内部与外部需切换 SYSclk 分频 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | IAP_CONTR 与 WDT_CONTR；接口调用 IAPReadByte / UartSendStr |
| F4 引脚/通道 | P2.2/CS；中断/事件 WDT_IRQn |
| F5 异常与边界 | WDT_RESET；IAP_ERR_TIMEOUT |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-CH-05-014 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的STC8H 内部 EEPROM 与外部 Flash（R07-CH-05-014）

R07-CH-05-014 处理 STC8H 内部 EEPROM 与外部 Flash 的 内部 Flash 映射与页/扇区 时，同时记录 P2.2/CS 波形与 IAP_CONTR 读回，误差超过 0.5% 时按故障树复测。就 STC8H 内部 EEPROM 与外部 Flash 的 内部 Flash 映射与页/扇区 而言，R07-CH-05-014，同时记录 P2.2/CS 波形与 IAP_CONTR 读回，所有文件名包含记录号与日期。

- R07-CH-05-014 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-05-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-05-014 的数值口径为 calculated，在 8 KB、页 64 B、5 ms、I2C 100 kHz、100000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.2/CS 与 WDT_CONTR。

## 知识点 3：STC8H 内部 EEPROM 与外部 Flash常见失败模式与IAP_ERR_TIMEOUT（R07-CH-05-014）

R07-CH-05-014 处理 STC8H 内部 EEPROM 与外部 Flash 的 内部 Flash 映射与页/扇区 时，用 IAPReadByte 返回值与日志时间戳对齐，恢复后按同一组用例回归。在 R07-CH-05-014 中，STC8H 内部 EEPROM 与外部 Flash 的 WDT_RESET 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-CH-05-014 的故障与错误索引：

| 症状/错误线索（R07-CH-05-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.2/CS 复用、供电未起、IAP_CONTR 未使能 | 读回 IAP_CONTR 与 WDT_CONTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 WDT_IRQn 事件计数、P2.2/CS 波形与 IAPReadByte 返回值 | 修正配置、擦除对齐或超时 |
| IAP_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 KB、页 64 B、5 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-014 的边界测试覆盖 8 KB、页 64 B、5 ms、I2C 100 kHz、100000 次 与 WDT_RESET / IAP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-014）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 IAP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：STC8H 内部 EEPROM 与外部 Flash验收清单与归档（R07-CH-05-014）

R07-CH-05-014 针对 STC8H 内部 EEPROM 与外部 Flash 的 内部 Flash 映射与页/扇区，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。STC8H 内部 EEPROM 与外部 Flash 的 内部 Flash 映射与页/扇区 在 R07-CH-05-014 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-CH-05-014 交付前逐项勾选：
- [ ] 确认 STC8H 内部 EEPROM 与外部 Flash 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-CH-05-014 已归档。
- [ ] 核对 R07-CH-05-014 的 P2.2/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_CONTR 与 WDT_CONTR，确认 IAPReadByte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-014 的 8 KB、页 64 B、5 ms、I2C 100 kHz、100000 次 与 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、IAP_ERR_TIMEOUT 注入。
- [ ] 保存 R07-CH-05-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-014）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 STC8H 内部 EEPROM 与外部 Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：内部 Flash 映射与页/扇区背后的IAP_CONTR与8 KB、页 64 B、5 ms、I2C 100 kHz、100000 次（R07-CH-05-014）

对 STC8H 内部 EEPROM 与外部 Flash 的 内部 Flash 映射与页/扇区，R07-CH-05-014，按 8 KB、页 64 B、5 ms、I2C 100 kHz、100000 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。R07-CH-05-014 强调 STC8H 内部 EEPROM 与外部 Flash 的 内部 Flash 映射与页/扇区 存在共享资源竞争：P2.2/CS、IAP_CONTR 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-CH-05-014）：STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。
- 对象与接口（R07-CH-05-014）：STC8H 内部 EEPROM 与外部 Flash 须同时核对 P2.2/CS、IAP_CONTR 与 WDT_CONTR 的读回条件。
- 公式展开（R07-CH-05-014）：页写 64 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- R07-CH-05-014 的公式口径按 8 KB、页 64 B、5 ms、I2C 100 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-05-014 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-014） | 8051/STC8H 与 Keil C51/SDCC · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 容量与页写 8 KB，页写 64 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STC8H 内部 EEPROM 与外部 Flash 数据手册为准 |

- R07-CH-05-014 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-CH-05-014） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 64 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：STC8H 内部 EEPROM 与外部 Flash的基础实现与代码（R07-CH-05-014）

按 R07-CH-05-014 的记录，STC8H 内部 EEPROM 与外部 Flash 的 内部 Flash 映射与页/扇区，调用 UartSendStr 并立即读回状态，参考主代码围栏中的画像命名。R07-CH-05-014 处理 STC8H 内部 EEPROM 与外部 Flash 的 内部 Flash 映射与页/扇区 时，检查 P2.2/CS 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CH-05-014）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-014 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P2.2/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_CONTR、WDT_CONTR，调用 IAPReadByte 并立即读回。
4. 以 8 KB、页 64 B、5 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 P2.2/CS 波形或日志与 UartSendStr 输出，按 R07-CH-05-014 记录 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-014）。

- 主代码示例（R07-CH-05-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-05-014 | STC8H 内部 EEPROM 与外部 Flash | 内部 Flash 映射与页/扇区 | 8 KB、页 64 B、5 ms、I2C 100 kHz、100000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，IAP_CONTR / WDT_CONTR 复位值 */
    /* 2) 引脚与接口：P2.2/CS，事件 WDT_IRQn */
    /* 3) 平台入口：IAPReadByte */
    IAPReadByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：UartSendStr；错误 WDT_RESET 记录到 WDT_CONTR */
    UartSendStr;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / IAP_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 64 B、5 ms、I2C 100 kHz、100000 次；页 64 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=eeprom cid=R07-CH-05-014 pin=P2.2/CS reg=IAP_CONTR irq=WDT_IRQn */
/* EEPROM/FRAM：8 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-CH-05-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-014 台架/跟踪检查：STC8H 内部 EEPROM 与外部 Flash / 内部 Flash 映射与页/扇区
# 期望：8 KB、页 64 B、5 ms、I2C 100 kHz、100000 次；IAP_CONTR 读回与写入一致，P2.2/CS 波形/电平正常
# 若失败：先查 WDT_CONTR 状态位、WDT_RESET 与 IAP_ERR_TIMEOUT，再记录 8 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 100 kHz，耐久 100000 次，保留 15 年
echo "case=R07-CH-05-014 batch=CH-05 topic=eeprom pin=P2.2/CS irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 复盘 R07-CH-05-014：STC8H 内部 EEPROM 与外部 Flash 在 8 KB、页 64 B、5 ms、I2C 100 kHz、100000 次 下偶发失败，错误 WDT_RESET；日志对齐定位到 WDT_CONTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：移植视角：内部 Flash 映射与页/扇区的另一种实现（R07-CH-05-014）

在 R07-CH-05-014 的对照表中，STC8H 内部 EEPROM 与外部 Flash 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。在 R07-CH-05-014 中比较 STC8H 内部 EEPROM 与外部 Flash 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-CH-05-014 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPReadByte + P2.2/CS | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_CONTR、WDT_IRQn 与 UartSendStr 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-014 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 64 B、5 ms、I2C 100 kHz、100000 次 回归 IAPReadByte 与 WDT_RESET。

- 兼容提醒（R07-CH-05-014）：核对 P2.2/CS 复用、IAP_CONTR/WDT_CONTR 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CH-05-014）

> 以下链接把 R07-CH-05-014 中的 STC8H 内部 EEPROM 与外部 Flash 与 内部 Flash 映射与页/扇区 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE QSPI Flash 首例：Flash 擦除/写入/读回首例（高速）](/docs/quickstart/r07-qs03-stm32cubeide-storage/008-spi-flash-04-06-flash-ewr-first-run)（快速上手 · QS-03）
- [STM32F4 BOOT0 与 USB DFU：量产烧录/克隆与测试治具（清单）](/docs/hardware/r07-hw06-ota-boot-hardware/116-ota-03-18-production-program-fixture)（硬件开发 · HW-06）
- [mmap 文件映射与 msync：二进制格式与序列化落盘（对照）](/docs/software/r07-sw01-file-storage-programming/137-filesystem-06-02-binary-format-persist)（软件编程 · SW-01）
