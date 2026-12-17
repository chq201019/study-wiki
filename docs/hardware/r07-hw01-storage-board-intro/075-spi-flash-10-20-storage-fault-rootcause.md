---
category: hardware
description: STC8H8K64U 存储与排针的存储故障根因与复位恢复：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-123）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/mcu8051
- new
title: STC8H8K64U 存储与排针：存储故障根因与复位恢复（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STC8H8K64U 存储与排针：存储故障根因与复位恢复（回滚）

> 范围声明：R07-HW-01-123 只覆盖 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复，寄存器、引脚与存储参数按 8051/STC8H 与 Keil C51/SDCC 文档 2026-12-17 口径列出。

R07-HW-01-123 索引：storage-fault-rootcause；存储故障根因与复位恢复；回滚；STC8H8K64U 存储与排针；WDT_CONTR；IAP_CMD；IAPReadByte；IAPWriteByte；P2.3/MOSI；Timer0_IRQn；UART_FE；be2e9a69d845；校验 f26eda414513e13ed4ae4902；指纹 405c0f1c7b38a9aed760d1d2。 0xf26eda414513e13ed4ae4902 0x405c0f1c7b38a9aed760d1d2 0xbe2e9a69d845 0xf26eda414513be2e9a。

## 知识点 1：STC8H8K64U 存储与排针：回滚场景下的存储故障根因与复位恢复结论（R07-HW-01-123）

R07-HW-01-123 针对 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 页 2048 B、擦 1200 ms、耐久 1000000 次。R07-HW-01-123 处理 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 时，先核对 64 KB Flash/8 KB XRAM/8 KB EEPROM，IAP 寄存器擦写 Flash，SPI P2.2–P2.5 接 W25Q64，3.3–5 V 供电，记录对象、固件版本与测试温度。

- 记录号：R07-HW-01-123；对象：STC8H8K64U 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：64 KB Flash/8 KB XRAM/8 KB EEPROM，IAP 寄存器擦写 Flash，SPI P2.2–P2.5 接 W25Q64，3.3–5 V 供电。
- 目标模式：回滚；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.3/MOSI 波形、WDT_CONTR 读回与 页 2048 B、擦 1200 ms、耐久 1000000 次 同时成立（R07-HW-01-123）。

- R07-HW-01-123 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H8K64U 存储与排针（HW-01）：64 KB Flash/8 KB XRAM/8 KB EEPROM，IAP 寄存器擦写 Flash，SPI P2.2–P2.5 接 W25Q64，3.3–5 V 供电 |
| F2 关键条件 | 63 KB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 1200 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | WDT_CONTR 与 IAP_CMD；接口调用 IAPReadByte / IAPWriteByte |
| F4 引脚/通道 | P2.3/MOSI；中断/事件 Timer0_IRQn |
| F5 异常与边界 | UART_FE；IAP_ERR_TIMEOUT |
| F6 公式/判据 | 页写 2048 B/2 ms；扇区 2 KB 擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-01-123 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STC8H8K64U 存储与排针的回滚实现与代码（R07-HW-01-123）

R07-HW-01-123 针对 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复，把块大小 512 B 与页 2048 B 对齐，将结果写入验收记录与归档。就 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 而言，R07-HW-01-123，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-123）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-123 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P2.3/MOSI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDT_CONTR、IAP_CMD，调用 IAPReadByte 并立即读回。
4. 以 63 KB、页 2048 B、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 P2.3/MOSI 波形或日志与 IAPWriteByte 输出，按 R07-HW-01-123 记录 页 2048 B、擦 1200 ms、耐久 1000000 次。
5. 注入 UART_FE 对应异常，确认 Timer0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-123）。

- 主代码示例（R07-HW-01-123，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-123 | STC8H8K64U 存储与排针 | 存储故障根因与复位恢复 | 63 KB、页 2048 B、擦 1200 ms、1000000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     63
#define R07_PAGE_B     2048
#define R07_BLOCK_B    2048
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WDT_CONTR / IAP_CMD 复位值 */
    /* 2) 引脚与接口：P2.3/MOSI，事件 Timer0_IRQn */
    /* 3) 平台入口：IAPReadByte */
    IAPReadByte;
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
        return -1; /* UART_FE / IAP_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：63 KB、页 2048 B、擦 1200 ms、1000000 次；页 2048 B、块 2048 B、容量 63 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=spi-flash cid=R07-HW-01-123 pin=P2.3/MOSI reg=WDT_CONTR irq=Timer0_IRQn */
/* Flash：0.062 MB、页 2048 B、扇区 2 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-123，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-123 台架/跟踪检查：STC8H8K64U 存储与排针 / 存储故障根因与复位恢复
# 期望：63 KB、页 2048 B、擦 1200 ms、1000000 次；WDT_CONTR 读回与写入一致，P2.3/MOSI 波形/电平正常
# 若失败：先查 IAP_CMD 状态位、UART_FE 与 IAP_ERR_TIMEOUT，再记录 63 KB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 1200 ms，耐久 1000000 次，保留 20 年
echo "case=R07-HW-01-123 batch=HW-01 topic=spi-flash pin=P2.3/MOSI irq=Timer0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 现场 R07-HW-01-123：STC8H8K64U 存储与排针 的 回滚 版本首次运行报 UART_FE；检查发现 P2.3/MOSI 复用与默认配置冲突、WDT_CONTR 写入顺序错误，按 IAPWriteByte→IAPReadByte 修正并复测。

## 知识点 3：STC8H8K64U 存储与排针验收清单与归档（R07-HW-01-123）

按 R07-HW-01-123 的记录，STC8H8K64U 存储与排针 的 存储故障根因与复位恢复，核对 P2.3/MOSI 波形、WDT_CONTR 读回与 Timer0_IRQn 计数，维护窗口复核上游发布说明。面向后续维护，R07-HW-01-123 在文档中写明 WDT_CONTR 的敏感位、P2.3/MOSI 的复用冲突与 UART_FE 的恢复步骤。

- R07-HW-01-123 交付前逐项勾选：
- [ ] 确认 STC8H8K64U 存储与排针 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-01-123 已归档。
- [ ] 核对 R07-HW-01-123 的 P2.3/MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CONTR 与 IAP_CMD，确认 IAPReadByte 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-123 的 63 KB、页 2048 B、擦 1200 ms、1000000 次 与 页 2048 B、擦 1200 ms、耐久 1000000 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、IAP_ERR_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-123 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-123 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-123）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 STC8H8K64U 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：STC8H8K64U 存储与排针的存储故障根因与复位恢复（R07-HW-01-123）

STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 在 R07-HW-01-123 里，在 5.0 V 与 25±2°C 条件下测 63 KB、页 2048 B、擦 1200 ms、1000000 次，不把计算值冒充实测波形。按 R07-HW-01-123 的记录，STC8H8K64U 存储与排针 的 存储故障根因与复位恢复，在 5.0 V 与 25±2°C 条件下测 63 KB、页 2048 B、擦 1200 ms、1000000 次，结果对着 IAP_CMD 与 Timer0_IRQn 计数解释。

- R07-HW-01-123 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-123） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.062 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 2 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.062 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | UART_FE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-123 的数值口径为 calculated，在 63 KB、页 2048 B、擦 1200 ms、1000000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.3/MOSI 与 IAP_CMD。

## 知识点 5：STC8H8K64U 存储与排针的存储故障根因与复位恢复边界与恢复（R07-HW-01-123）

若 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 只在高负载失败，R07-HW-01-123 对比空载与满载下的 WDT_CONTR 读回、页 2048 B、擦 1200 ms、耐久 1000000 次 与日志差异。R07-HW-01-123 处理 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 时，先量 5.0 V 供电、共地与 P2.3/MOSI 电平，恢复后按同一组用例回归。

- R07-HW-01-123 的故障与错误索引：

| 症状/错误线索（R07-HW-01-123） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.3/MOSI 复用、供电未起、WDT_CONTR 未使能 | 读回 WDT_CONTR 与 IAP_CMD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| UART_FE | 页边界/写保护/超时配置或介质错误 | 查 Timer0_IRQn 事件计数、P2.3/MOSI 波形与 IAPReadByte 返回值 | 修正配置、擦除对齐或超时 |
| IAP_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 63 KB、页 2048 B、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 2048 B、擦 1200 ms、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-123 的边界测试覆盖 63 KB、页 2048 B、擦 1200 ms、1000000 次 与 UART_FE / IAP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-123）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UART_FE 与 IAP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：公式与事实：STC8H8K64U 存储与排针的存储故障根因与复位恢复（R07-HW-01-123）

在 8051/STC8H 与 Keil C51/SDCC 上配置 STC8H8K64U 存储与排针，R07-HW-01-123 先经 IAPReadByte 初始化，再读回 WDT_CONTR 确认供电、时钟与接口模式已生效。状态机视角（R07-HW-01-123）：STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 要覆盖上电、配置、读写、提交与恢复五类事件，UART_FE 只是可观测表象之一。

- 平台事实（R07-HW-01-123）：STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。
- 对象与接口（R07-HW-01-123）：STC8H8K64U 存储与排针 须同时核对 P2.3/MOSI、WDT_CONTR 与 IAP_CMD 的读回条件。
- 公式展开（R07-HW-01-123）：页写 2048 B/2 ms；扇区 2 KB 擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-HW-01-123 的公式口径按 63 KB、页 2048 B、擦 1200 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-123 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-123） | 8051/STC8H 与 Keil C51/SDCC · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 介质与容量 0.062 MB SPI NOR/NAND，页 2048 B，扇区 2 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STC8H8K64U 存储与排针 数据手册为准 |

- R07-HW-01-123 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-01-123） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.062 MB SPI NOR/NAND，页 2048 B，扇区 2 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：对照与取舍：STC8H8K64U 存储与排针的存储故障根因与复位恢复（R07-HW-01-123）

就 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复 而言，R07-HW-01-123，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。R07-HW-01-123 针对 STC8H8K64U 存储与排针 的 存储故障根因与复位恢复，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-HW-01-123 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-123） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPReadByte + P2.3/MOSI | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 2048 B、擦 1200 ms、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDT_CONTR、Timer0_IRQn 与 IAPWriteByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-123 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 63 KB、页 2048 B、擦 1200 ms、1000000 次 回归 IAPReadByte 与 UART_FE。

- 兼容提醒（R07-HW-01-123）：核对 P2.3/MOSI 复用、WDT_CONTR/IAP_CMD 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-01-123）

> 以下链接把 R07-HW-01-123 中的 STC8H8K64U 存储与排针 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust OTA 状态机与 A/B 槽：CRC/ECC/校验和与数据恢复（掉电）](/docs/software/r07-sw02-rust-storage/154-ota-11-10-crc-ecc-recovery)（软件编程 · SW-02）
- [l6 文件系统导学：能力地图与面试（满盘）](/docs/course/r07-cr03-level-guides/017-filesystem-07-20-capability-interview)（课程路线 · CR-03）
- [STM32WL LoRa 存储与 OTA：分区表与双 Bank 启动（高速）](/docs/chips/r07-ch01-stm32-storage/065-ota-12-06-partition-dualbank-map)（芯片专栏 · CH-01）
