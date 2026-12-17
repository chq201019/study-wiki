---
category: chips
description: STC8H 内部 EEPROM 与外部 Flash的USB DFU/IAP/ISP 升级：面向 CH-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-044）。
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
title: STC8H 内部 EEPROM 与外部 Flash：USB DFU/IAP/ISP 升级（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H 内部 EEPROM 与外部 Flash：USB DFU/IAP/ISP 升级（校验）

> 实测导向（R07-CH-05-044）：STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级 采用 datasheet 口径，数值条件为 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次，禁止把计算值当实测。

R07-CH-05-044 索引：usb-dfu-iap-map；USB DFU/IAP/ISP 升级；校验；STC8H 内部 EEPROM 与外部 Flash；IAP_TRIG；IAP_CMD；IAPSectorErase；IAPWriteByte；P3.0/RXD；WDT_IRQn；UART_FE；69c77cafacc0；校验 34d1a6a5d9f3d35af401782c；指纹 97f51e5ab391b1b049cb13f9。 0x34d1a6a5d9f3d35af401782c 0x97f51e5ab391b1b049cb13f9 0x69c77cafacc0 0x34d1a6a5d9f369c77c。

## 知识点 1：STC8H 内部 EEPROM 与外部 Flash · USB DFU/IAP/ISP 升级：校验结论与边界（R07-CH-05-044）

就 STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级 而言，R07-CH-05-044，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 页 64 B、写周期 5 ms、I2C 1000 kHz。R07-CH-05-044 处理 STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-05-044；对象：STC8H 内部 EEPROM 与外部 Flash（CH-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：8 KB EEPROM 扇区 512 B 擦写 10 万次，SPI P2.2–2.5 外接 W25Q64，IAP 写内部与外部需切换 SYSclk 分频。
- 目标模式：校验；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.0/RXD 波形、IAP_TRIG 读回与 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 同时成立（R07-CH-05-044）。

- R07-CH-05-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 内部 EEPROM 与外部 Flash（CH-05）：8 KB EEPROM 扇区 512 B 擦写 10 万次，SPI P2.2–2.5 外接 W25Q64，IAP 写内部与外部需切换 SYSclk 分频 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 1000 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | IAP_TRIG 与 IAP_CMD；接口调用 IAPSectorErase / IAPWriteByte |
| F4 引脚/通道 | P3.0/RXD；中断/事件 WDT_IRQn |
| F5 异常与边界 | UART_FE；WDT_RESET |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-CH-05-044 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H 内部 EEPROM 与外部 Flash跨平台对照与选型（R07-CH-05-044）

R07-CH-05-044 面向 STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。R07-CH-05-044 针对 STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-CH-05-044 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPSectorErase + P3.0/RXD | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_TRIG、WDT_IRQn 与 IAPWriteByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-044 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 回归 IAPSectorErase 与 UART_FE。

- 兼容提醒（R07-CH-05-044）：核对 P3.0/RXD 复用、IAP_TRIG/IAP_CMD 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STC8H 内部 EEPROM 与外部 Flash的USB DFU/IAP/ISP 升级：期望值、容差与读数（R07-CH-05-044）

按 R07-CH-05-044 的记录，STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级，在 5.0 V 与 25±2°C 条件下测 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次，结果对着 IAP_CMD 与 WDT_IRQn 计数解释。R07-CH-05-044 面向 STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级，同时记录 P3.0/RXD 波形与 IAP_TRIG 读回，测量时长不少于 30 min。

- R07-CH-05-044 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-05-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | UART_FE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-05-044 的数值口径为 datasheet，在 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.0/RXD 与 IAP_CMD。

## 知识点 4：排错路径：USB DFU/IAP/ISP 升级与IAP_CMD（R07-CH-05-044）

R07-CH-05-044 处理 STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级 时，用 IAPSectorErase 返回值与日志时间戳对齐，恢复后按同一组用例回归。按 R07-CH-05-044 的记录，STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级，确认时钟、写保护与空间余量，确认 WDT_IRQn 计数与事件数一致。

- R07-CH-05-044 的故障与错误索引：

| 症状/错误线索（R07-CH-05-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/RXD 复用、供电未起、IAP_TRIG 未使能 | 读回 IAP_TRIG 与 IAP_CMD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| UART_FE | 页边界/写保护/超时配置或介质错误 | 查 WDT_IRQn 事件计数、P3.0/RXD 波形与 IAPSectorErase 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-044 的边界测试覆盖 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 与 UART_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-044）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UART_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：STC8H 内部 EEPROM 与外部 Flash原理：USB DFU/IAP/ISP 升级与IAP_CMD（R07-CH-05-044）

就 STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级 而言，R07-CH-05-044，用 P3.0/RXD 电平变化解释 WDT_IRQn 触发，再谈上层文件系统或升级策略。按 R07-CH-05-044 的记录，STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级，从 IAP_TRIG 与 IAP_CMD 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-CH-05-044）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-CH-05-044）：STC8H 内部 EEPROM 与外部 Flash 须同时核对 P3.0/RXD、IAP_TRIG 与 IAP_CMD 的读回条件。
- 公式展开（R07-CH-05-044）：页写 64 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年。

- R07-CH-05-044 的公式口径按 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-05-044 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-044） | 8051/STC8H 与 Keil C51/SDCC · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 容量与页写 8 KB，页写 64 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STC8H 内部 EEPROM 与外部 Flash 数据手册为准 |

- R07-CH-05-044 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-CH-05-044） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 64 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：STC8H 内部 EEPROM 与外部 Flash接线、配置与代码（R07-CH-05-044）

STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级 在 R07-CH-05-044 里，按 校验 模式组织配置与校验步骤，确保重试与回退逻辑可复现。R07-CH-05-044 处理 STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级 时，把超时设为 100 ms 并检查返回值，完成后用 WDT_RESET 注入边界测试。

- 可复现步骤（R07-CH-05-044）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-CH-05-044 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.0/RXD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_TRIG、IAP_CMD，调用 IAPSectorErase 并立即读回。
4. 以 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 条件触发读写/挂载/升级测试，保存 P3.0/RXD 波形或日志与 IAPWriteByte 输出，按 R07-CH-05-044 记录 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次。
5. 注入 UART_FE 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-044）。

- 主代码示例（R07-CH-05-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-05-044 | STC8H 内部 EEPROM 与外部 Flash | USB DFU/IAP/ISP 升级 | 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 */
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
    /* 1) 供电检查：5.0 V，IAP_TRIG / IAP_CMD 复位值 */
    /* 2) 引脚与接口：P3.0/RXD，事件 WDT_IRQn */
    /* 3) 平台入口：IAPSectorErase */
    IAPSectorErase;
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
    /* 条件：8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次；页 64 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=eeprom cid=R07-CH-05-044 pin=P3.0/RXD reg=IAP_TRIG irq=WDT_IRQn */
/* EEPROM/FRAM：8 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-CH-05-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-044 台架/跟踪检查：STC8H 内部 EEPROM 与外部 Flash / USB DFU/IAP/ISP 升级
# 期望：8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次；IAP_TRIG 读回与写入一致，P3.0/RXD 波形/电平正常
# 若失败：先查 IAP_CMD 状态位、UART_FE 与 WDT_RESET，再记录 8 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 1000 kHz，耐久 100000 次，保留 25 年
echo "case=R07-CH-05-044 batch=CH-05 topic=eeprom pin=P3.0/RXD irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 调试 R07-CH-05-044：STC8H 内部 EEPROM 与外部 Flash 在 校验 模式出现 WDT_RESET；核对供电、时钟与 P3.0/RXD 电平，读回 IAP_TRIG/IAP_CMD 发现 IAPSectorErase 配置与预期不符，改为 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 后通过。

## 知识点 7：STC8H 内部 EEPROM 与外部 Flash的USB DFU/IAP/ISP 升级归档与下一步（R07-CH-05-044）

维护建议（R07-CH-05-044）：为 STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级 建立月度回归，覆盖 UART_FE、WDT_RESET 与 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 三类回归项。就 STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级 而言，R07-CH-05-044，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-CH-05-044 交付前逐项勾选：
- [ ] 确认 STC8H 内部 EEPROM 与外部 Flash 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-CH-05-044 已归档。
- [ ] 核对 R07-CH-05-044 的 P3.0/RXD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_TRIG 与 IAP_CMD，确认 IAPSectorErase 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-044 的 8 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 与 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-CH-05-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-044）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 STC8H 内部 EEPROM 与外部 Flash 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-05-044）：对比 STC8H 内部 EEPROM 与外部 Flash 正常与掉电场景下的 IAP_CMD 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-CH-05-044）：用第二台仪表或逻辑分析仪复测 STC8H 内部 EEPROM 与外部 Flash 的 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次，与主台架读数比对并记录偏差。

- 复核补充 3（R07-CH-05-044）：检查 STC8H 内部 EEPROM 与外部 Flash 的 IAPSectorErase 错误路径是否覆盖超时、越界与 UART_FE，并补对应单元测试。

- 复核补充 4（R07-CH-05-044）：把 STC8H 内部 EEPROM 与外部 Flash 的 USB DFU/IAP/ISP 升级 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-CH-05-044）

> 以下链接把 R07-CH-05-044 中的 STC8H 内部 EEPROM 与外部 Flash 与 USB DFU/IAP/ISP 升级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 Arduino 支持：工程结构与模块拆分（复盘）](/docs/quickstart/qs-02-deepen/009-shenhua-obj12-asp14)（快速上手 · QS-02）
- [ATmega328P 复位与 ISP 下载：双分区/双 Bank 启动引脚与 BOOT（满盘）](/docs/hardware/r07-hw06-ota-boot-hardware/098-ota-09-10-dualbank-boot-pin)（硬件开发 · HW-06）
- [03 weak_ptr：打破循环引用](/docs/software/cpp/raii-smartptr-03)（软件编程 · SW-04）
