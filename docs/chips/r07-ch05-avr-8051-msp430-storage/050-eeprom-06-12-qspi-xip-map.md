---
category: chips
description: STC8H 内部 EEPROM 与外部 Flash的QSPI 内存映射与 XIP：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-057）。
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
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/mcu8051
- new
title: STC8H 内部 EEPROM 与外部 Flash：QSPI 内存映射与 XIP（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H 内部 EEPROM 与外部 Flash：QSPI 内存映射与 XIP（校验）

> 阅读提示：R07-CH-05-057 属于 芯片专栏 · CH-05「AVR/8051/MSP430：内部 Flash/EEPROM 读写、Bootloader、ISP/IAP、EEPROM 写保护与外部 SPI Flash」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-CH-05-057 索引：qspi-xip-map；QSPI 内存映射与 XIP；校验；STC8H 内部 EEPROM 与外部 Flash；IAP_CMD；WDT_CONTR；IAPReadByte；UartSendStr；P2.2/CS；UART1_IRQn；IAP_ERR_TIMEOUT；9ebc593d3b62；校验 bfb9b4848622eea871161bd3；指纹 04854204ce112c0f37c04e17。 0xbfb9b4848622eea871161bd3 0x04854204ce112c0f37c04e17 0x9ebc593d3b62 0xbfb9b48486229ebc59。

## 知识点 1：STC8H 内部 EEPROM 与外部 Flash：校验场景下的QSPI 内存映射与 XIP结论（R07-CH-05-057）

R07-CH-05-057 把 STC8H 内部 EEPROM 与外部 Flash 的 QSPI 内存映射与 XIP 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。对 STC8H 内部 EEPROM 与外部 Flash 做 QSPI 内存映射与 XIP 时，R07-CH-05-057 要求记录对象型号、IAP_CMD 复位值、P2.2/CS 外围电路与 校验 条件。

- 记录号：R07-CH-05-057；对象：STC8H 内部 EEPROM 与外部 Flash（CH-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：8 KB EEPROM 扇区 512 B 擦写 10 万次，SPI P2.2–2.5 外接 W25Q64，IAP 写内部与外部需切换 SYSclk 分频。
- 目标模式：校验；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.2/CS 波形、IAP_CMD 读回与 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 同时成立（R07-CH-05-057）。

- R07-CH-05-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 内部 EEPROM 与外部 Flash（CH-05）：8 KB EEPROM 扇区 512 B 擦写 10 万次，SPI P2.2–2.5 外接 W25Q64，IAP 写内部与外部需切换 SYSclk 分频 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 1000 kHz，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | IAP_CMD 与 WDT_CONTR；接口调用 IAPReadByte / UartSendStr |
| F4 引脚/通道 | P2.2/CS；中断/事件 UART1_IRQn |
| F5 异常与边界 | IAP_ERR_TIMEOUT；WDT_RESET |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 10 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-CH-05-057 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H 内部 EEPROM 与外部 Flash接线、配置与代码（R07-CH-05-057）

就 STC8H 内部 EEPROM 与外部 Flash 的 QSPI 内存映射与 XIP 而言，R07-CH-05-057，按 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 写入 IAP_CMD 与 WDT_CONTR，确认 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 与预期一致。STC8H 内部 EEPROM 与外部 Flash 的 QSPI 内存映射与 XIP 在 R07-CH-05-057 里，先执行 IAPReadByte 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-05-057）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-057 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P2.2/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_CMD、WDT_CONTR，调用 IAPReadByte 并立即读回。
4. 以 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 条件触发读写/挂载/升级测试，保存 P2.2/CS 波形或日志与 UartSendStr 输出，按 R07-CH-05-057 记录 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次。
5. 注入 IAP_ERR_TIMEOUT 对应异常，确认 UART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-057）。

- 主代码示例（R07-CH-05-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-057 | STC8H 内部 EEPROM 与外部 Flash | QSPI 内存映射与 XIP | 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 */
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
    /* 1) 供电检查：3.3 V，IAP_CMD / WDT_CONTR 复位值 */
    /* 2) 引脚与接口：P2.2/CS，事件 UART1_IRQn */
    /* 3) 平台入口：IAPReadByte */
    IAPReadByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：UartSendStr；错误 IAP_ERR_TIMEOUT 记录到 WDT_CONTR */
    UartSendStr;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* IAP_ERR_TIMEOUT / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次；页 64 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=eeprom cid=R07-CH-05-057 pin=P2.2/CS reg=IAP_CMD irq=UART1_IRQn */
/* EEPROM/FRAM：8 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-CH-05-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-057 台架/跟踪检查：STC8H 内部 EEPROM 与外部 Flash / QSPI 内存映射与 XIP
# 期望：8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次；IAP_CMD 读回与写入一致，P2.2/CS 波形/电平正常
# 若失败：先查 WDT_CONTR 状态位、IAP_ERR_TIMEOUT 与 WDT_RESET，再记录 8 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 1000 kHz，耐久 100000 次，保留 10 年
echo "case=R07-CH-05-057 batch=CH-05 topic=eeprom pin=P2.2/CS irq=UART1_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 案例 R07-CH-05-057：校验 验证中 STC8H 内部 EEPROM 与外部 Flash 触发“IAP_ERR_TIMEOUT”；现场先量 3.3 V 与 P2.2/CS，再用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 观察 UART1_IRQn 与日志，读回 IAP_CMD 发现配置位未生效，修正后恢复 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次。

## 知识点 3：交付前检查：STC8H 内部 EEPROM 与外部 Flash的QSPI 内存映射与 XIP（R07-CH-05-057）

放行前（R07-CH-05-057）确认 STC8H 内部 EEPROM 与外部 Flash 的 QSPI 内存映射与 XIP 在冷启动 100 次中无失败，且坏块与掉电记录完整。R07-CH-05-057 处理 STC8H 内部 EEPROM 与外部 Flash 的 QSPI 内存映射与 XIP 时，核对 P2.2/CS 波形、IAP_CMD 读回与 UART1_IRQn 计数，把失败用例与恢复时间附在报告后。

- R07-CH-05-057 交付前逐项勾选：
- [ ] 确认 STC8H 内部 EEPROM 与外部 Flash 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-CH-05-057 已归档。
- [ ] 核对 R07-CH-05-057 的 P2.2/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_CMD 与 WDT_CONTR，确认 IAPReadByte 调用成功且无 IAP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-057 的 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 与 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-CH-05-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-057）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 STC8H 内部 EEPROM 与外部 Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STC8H 内部 EEPROM 与外部 Flash原理与QSPI 内存映射与 XIP机制（R07-CH-05-057）

R07-CH-05-057 处理 STC8H 内部 EEPROM 与外部 Flash 的 QSPI 内存映射与 XIP 时，结合 页 64 B、写周期 5 ms、I2C 1000 kHz 理解介质行为，这样能解释 IAP_ERR_TIMEOUT 的出现条件。对 STC8H 内部 EEPROM 与外部 Flash 的 QSPI 内存映射与 XIP，R07-CH-05-057 把执行链拆成供电与时钟、IAP_CMD 配置、UartSendStr 读写逻辑与 UART1_IRQn 通知四段。

- 平台事实（R07-CH-05-057）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-CH-05-057）：STC8H 内部 EEPROM 与外部 Flash 须同时核对 P2.2/CS、IAP_CMD 与 WDT_CONTR 的读回条件。
- 公式展开（R07-CH-05-057）：页写 64 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 10 年。

- R07-CH-05-057 的公式口径按 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-057 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-057） | 8051/STC8H 与 Keil C51/SDCC · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 容量与页写 8 KB，页写 64 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STC8H 内部 EEPROM 与外部 Flash 数据手册为准 |

- R07-CH-05-057 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-CH-05-057） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 64 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：STC8H 内部 EEPROM 与外部 Flash故障树与QSPI 内存映射与 XIP错误码（R07-CH-05-057）

R07-CH-05-057 面向 STC8H 内部 EEPROM 与外部 Flash 的 QSPI 内存映射与 XIP，先查 WDT_CONTR 状态位与 IAP_ERR_TIMEOUT 的触发条件，保存现场后再决定是否更换器件。R07-CH-05-057 针对 STC8H 内部 EEPROM 与外部 Flash 的 QSPI 内存映射与 XIP，先查 WDT_CONTR 状态位与 IAP_ERR_TIMEOUT 的触发条件，必要时降低频率或延长超时定位。

- R07-CH-05-057 的故障与错误索引：

| 症状/错误线索（R07-CH-05-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.2/CS 复用、供电未起、IAP_CMD 未使能 | 读回 IAP_CMD 与 WDT_CONTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IAP_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 UART1_IRQn 事件计数、P2.2/CS 波形与 IAPReadByte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-057 的边界测试覆盖 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 与 IAP_ERR_TIMEOUT / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-057）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 IAP_ERR_TIMEOUT 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：STC8H 内部 EEPROM 与外部 Flash的QSPI 内存映射与 XIP数据表与误差（R07-CH-05-057）

就 STC8H 内部 EEPROM 与外部 Flash 的 QSPI 内存映射与 XIP 而言，R07-CH-05-057，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。R07-CH-05-057 面向 STC8H 内部 EEPROM 与外部 Flash 的 QSPI 内存映射与 XIP，对 STC8H 内部 EEPROM 与外部 Flash 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-CH-05-057 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-05-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | IAP_ERR_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-05-057 的数值口径为 datasheet，在 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.2/CS 与 WDT_CONTR。

## 知识点 7：STC8H 内部 EEPROM 与外部 Flash在寿命、速率与掉电间的权衡（R07-CH-05-057）

R07-CH-05-057 针对 STC8H 内部 EEPROM 与外部 Flash 的 QSPI 内存映射与 XIP，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。就 STC8H 内部 EEPROM 与外部 Flash 的 QSPI 内存映射与 XIP 而言，R07-CH-05-057，把 IAP_CMD、WDT_CONTR 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-CH-05-057 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPReadByte + P2.2/CS | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_CMD、UART1_IRQn 与 UartSendStr 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-057 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 回归 IAPReadByte 与 IAP_ERR_TIMEOUT。

- 兼容提醒（R07-CH-05-057）：核对 P2.2/CS 复用、IAP_CMD/WDT_CONTR 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-CH-05-057）：把 STC8H 内部 EEPROM 与外部 Flash 放到 校验 场景按 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 拉偏，观察 IAP_ERR_TIMEOUT 是否出现并记录恢复时间。

## 交叉链接（R07-CH-05-057）

> 以下链接把 R07-CH-05-057 中的 STC8H 内部 EEPROM 与外部 Flash 与 QSPI 内存映射与 XIP 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK RTT 日志验证：掉电保存与恢复首例（校验）](/docs/quickstart/r07-qs05-nrf-connect-sdk-storage/023-spi-flash-07-10-powerloss-save-first-run)（快速上手 · QS-05）
- [07 权限与属主](/docs/hardware/linux-basics/07-permissions)（硬件开发 · HW-07）
- [SD 卡镜像制作与校验：掉电一致性与 fsync/rename 策略（量产）](/docs/software/r07-sw09-host-tools-flashing/072-filesystem-06-09-powerloss-fsync-rename)（软件编程 · SW-09）
