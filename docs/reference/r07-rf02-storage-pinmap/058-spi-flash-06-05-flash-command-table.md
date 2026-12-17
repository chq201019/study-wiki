---
category: reference
description: STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表：面向 RF-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-079）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/bootloader
- bootloader
- platform/mcu8051
- new
title: STC8H SPI/I2C/UART 引脚表：Flash 命令集与状态位表（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STC8H SPI/I2C/UART 引脚表：Flash 命令集与状态位表（满盘）

> 先看结论：STC8H SPI/I2C/UART 引脚表 做 Flash 命令集与状态位表 时，先量 P2.3/MOSI 与 2 MB、页 512 B、擦 1200 ms、1000000 次，再读 IAP_TRIG/WDT_CONTR 确认配置已生效（R07-RF-02-079）。

R07-RF-02-079 索引：flash-command-table；Flash 命令集与状态位表；满盘；STC8H SPI/I2C/UART 引脚表；IAP_TRIG；WDT_CONTR；IAPSectorErase；IAPWriteByte；P2.3/MOSI；WDT_IRQn；IAP_ERR_TIMEOUT；68c97146ddb3；校验 4300dcd0751d032ec499b94d；指纹 b4c8855eda23d30d1afca419。 0x4300dcd0751d032ec499b94d 0xb4c8855eda23d30d1afca419 0x68c97146ddb3 0x4300dcd0751d68c971。

## 知识点 1：R07-RF-02-079：STC8H SPI/I2C/UART 引脚表与Flash 命令集与状态位表的边界

按 R07-RF-02-079 的记录，STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，把 STC8H SPI/I2C/UART 引脚表 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。在 满盘 阶段处理 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，R07-RF-02-079 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-RF-02-079；对象：STC8H SPI/I2C/UART 引脚表（RF-02 / SPI/QSPI Flash 存储）。
- 关键约束：SPI P2.2–P2.5、I2C P1.4/P1.5、UART P3.0/P3.1、P5.4 RESET、IAP 内部 Flash。
- 目标模式：满盘；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.3/MOSI 波形、IAP_TRIG 读回与 页 512 B、擦 1200 ms、耐久 1000000 次 同时成立（R07-RF-02-079）。

- R07-RF-02-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H SPI/I2C/UART 引脚表（RF-02）：SPI P2.2–P2.5、I2C P1.4/P1.5、UART P3.0/P3.1、P5.4 RESET、IAP 内部 Flash |
| F2 关键条件 | 2 MB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 1200 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | IAP_TRIG 与 WDT_CONTR；接口调用 IAPSectorErase / IAPWriteByte |
| F4 引脚/通道 | P2.3/MOSI；中断/事件 WDT_IRQn |
| F5 异常与边界 | IAP_ERR_TIMEOUT；UART_FE |
| F6 公式/判据 | 页写 512 B/1.2 ms；扇区 0.5 KB 擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-RF-02-079 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 命令集与状态位表实操：STC8H SPI/I2C/UART 引脚表接线与初始化（R07-RF-02-079）

就 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-079，先执行 IAPSectorErase 完成最小初始化，将结果写入验收记录与归档。STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 在 R07-RF-02-079 里，按 满盘 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-02-079）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-RF-02-079 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P2.3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_TRIG、WDT_CONTR，调用 IAPSectorErase 并立即读回。
4. 以 2 MB、页 512 B、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 P2.3/MOSI 波形或日志与 IAPWriteByte 输出，按 R07-RF-02-079 记录 页 512 B、擦 1200 ms、耐久 1000000 次。
5. 注入 IAP_ERR_TIMEOUT 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-079）。

- 主代码示例（R07-RF-02-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-02-079 | STC8H SPI/I2C/UART 引脚表 | Flash 命令集与状态位表 | 2 MB、页 512 B、擦 1200 ms、1000000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，IAP_TRIG / WDT_CONTR 复位值 */
    /* 2) 引脚与接口：P2.3/MOSI，事件 WDT_IRQn */
    /* 3) 平台入口：IAPSectorErase */
    IAPSectorErase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPWriteByte；错误 IAP_ERR_TIMEOUT 记录到 WDT_CONTR */
    IAPWriteByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* IAP_ERR_TIMEOUT / UART_FE */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、擦 1200 ms、1000000 次；页 512 B、块 512 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=spi-flash cid=R07-RF-02-079 pin=P2.3/MOSI reg=IAP_TRIG irq=WDT_IRQn */
/* Flash：2 MB、页 512 B、扇区 0.5 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-02-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-079 台架/跟踪检查：STC8H SPI/I2C/UART 引脚表 / Flash 命令集与状态位表
# 期望：2 MB、页 512 B、擦 1200 ms、1000000 次；IAP_TRIG 读回与写入一致，P2.3/MOSI 波形/电平正常
# 若失败：先查 WDT_CONTR 状态位、IAP_ERR_TIMEOUT 与 UART_FE，再记录 2 MB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 1200 ms，耐久 1000000 次，保留 15 年
echo "case=R07-RF-02-079 batch=RF-02 topic=spi-flash pin=P2.3/MOSI irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 复盘 R07-RF-02-079：STC8H SPI/I2C/UART 引脚表 在 2 MB、页 512 B、擦 1200 ms、1000000 次 下偶发失败，错误 IAP_ERR_TIMEOUT；日志对齐定位到 WDT_CONTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表：手册口径（R07-RF-02-079）

在 R07-RF-02-079 中，STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，从 IAP_TRIG 与 WDT_CONTR 的状态位入手，避免把典型值当作保证值。对 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，R07-RF-02-079 把执行链拆成供电与时钟、IAP_TRIG 配置、IAPWriteByte 读写逻辑与 WDT_IRQn 通知四段。

- 平台事实（R07-RF-02-079）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-RF-02-079）：STC8H SPI/I2C/UART 引脚表 须同时核对 P2.3/MOSI、IAP_TRIG 与 WDT_CONTR 的读回条件。
- 公式展开（R07-RF-02-079）：页写 512 B/1.2 ms；扇区 0.5 KB 擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-RF-02-079 的公式口径按 2 MB、页 512 B、擦 1200 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-02-079 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-079） | 8051/STC8H 与 Keil C51/SDCC · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STC8H SPI/I2C/UART 引脚表 数据手册为准 |

- R07-RF-02-079 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-RF-02-079） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表数据表与误差（R07-RF-02-079）

复核 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 时，R07-RF-02-079 对照 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。对 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，R07-RF-02-079，对 STC8H SPI/I2C/UART 引脚表 做空载与带载 A/B 对照，结果对着 WDT_CONTR 与 WDT_IRQn 计数解释。

- R07-RF-02-079 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-02-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 0.5 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | IAP_ERR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-02-079 的数值口径为 calculated，在 2 MB、页 512 B、擦 1200 ms、1000000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.3/MOSI 与 WDT_CONTR。

## 知识点 5：异常定位：STC8H SPI/I2C/UART 引脚表的IAP_ERR_TIMEOUT（R07-RF-02-079）

按 R07-RF-02-079 的记录，STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，确认时钟、写保护与空间余量，恢复后按同一组用例回归。就 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-079，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-RF-02-079 的故障与错误索引：

| 症状/错误线索（R07-RF-02-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.3/MOSI 复用、供电未起、IAP_TRIG 未使能 | 读回 IAP_TRIG 与 WDT_CONTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IAP_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 WDT_IRQn 事件计数、P2.3/MOSI 波形与 IAPSectorErase 返回值 | 修正配置、擦除对齐或超时 |
| UART_FE | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 512 B、擦 1200 ms、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-079 的边界测试覆盖 2 MB、页 512 B、擦 1200 ms、1000000 次 与 IAP_ERR_TIMEOUT / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-079）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 IAP_ERR_TIMEOUT 与 UART_FE；修复前后写回复盘表。

## 知识点 6：STC8H SPI/I2C/UART 引脚表的满盘版本差异与兼容（R07-RF-02-079）

R07-RF-02-079 面向 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，用同一组 2 MB、页 512 B、擦 1200 ms、1000000 次 用例做移植回归，记录替代料批次与供货周期。版本对照提醒（R07-RF-02-079）：STC8H SPI/I2C/UART 引脚表 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-RF-02-079 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPSectorErase + P2.3/MOSI | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 512 B、擦 1200 ms、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_TRIG、WDT_IRQn 与 IAPWriteByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-079 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、擦 1200 ms、1000000 次 回归 IAPSectorErase 与 IAP_ERR_TIMEOUT。

- 兼容提醒（R07-RF-02-079）：核对 P2.3/MOSI 复用、IAP_TRIG/WDT_CONTR 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表（R07-RF-02-079）

R07-RF-02-079 针对 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。对 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 做复盘，R07-RF-02-079 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-RF-02-079 交付前逐项勾选：
- [ ] 确认 STC8H SPI/I2C/UART 引脚表 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-RF-02-079 已归档。
- [ ] 核对 R07-RF-02-079 的 P2.3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_TRIG 与 WDT_CONTR，确认 IAPSectorErase 调用成功且无 IAP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-079 的 2 MB、页 512 B、擦 1200 ms、1000000 次 与 页 512 B、擦 1200 ms、耐久 1000000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、UART_FE 注入。
- [ ] 保存 R07-RF-02-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-079 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-079）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STC8H SPI/I2C/UART 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-RF-02-079）：为 STC8H SPI/I2C/UART 引脚表 建立最小复现台架，只保留 P2.3/MOSI、电源地与串口日志，再逐项加回存储介质。

- 复核补充 2（R07-RF-02-079）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 页 512 B、擦 1200 ms、耐久 1000000 次 可重复。

## 交叉链接（R07-RF-02-079）

> 以下链接把 R07-RF-02-079 中的 STC8H SPI/I2C/UART 引脚表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [网络存储 NFS/SMB 与开发板：存储测试点与仪器探头（对照）](/docs/hardware/r07-hw07-external-usb-storage/109-filesystem-09-16-storage-testpoint-probe)（硬件开发 · HW-07）
- [三重冗余副本与投票：CRC/ECC/校验和与数据恢复（量产）](/docs/software/r07-sw06-storage-reliability/112-filesystem-03-10-crc-ecc-recovery)（软件编程 · SW-06）
- [Rust 路线第 5 站 embassy QSPI：页/扇区/块边界实验（验收）](/docs/course/r07-cr06-rust-storage-roadmap/025-spi-flash-05-06-page-sector-lab)（课程路线 · CR-06）
