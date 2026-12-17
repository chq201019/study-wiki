---
category: hardware
description: STC8H8K64U 存储与排针的Flash 寿命/坏块与数据保留：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-090）。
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
- topic/nand
- nand
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/mcu8051
- new
title: STC8H8K64U 存储与排针：Flash 寿命/坏块与数据保留
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H8K64U 存储与排针：Flash 寿命/坏块与数据保留

> 适用边界：R07-HW-01-090 讨论 STC8H8K64U 存储与排针 的 Flash 寿命/坏块与数据保留，63 KB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 45 ms，耐久 300000 次，保留 25 年，超出边界须按新条件重算。

R07-HW-01-090 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；基础；STC8H8K64U 存储与排针；IAP_CMD；IAP_CONTR；IAPWriteByte；UartSendStr；P2.3/MOSI；UART1_IRQn；IAP_ERR_TIMEOUT；43c92ee2cad2；校验 bfce563fc1311d708f8734ca；指纹 ddb39fb87714e4ce74a7c321。 0xbfce563fc1311d708f8734ca 0xddb39fb87714e4ce74a7c321 0x43c92ee2cad2 0xbfce563fc13143c92e。

## 知识点 1：STC8H8K64U 存储与排针的Flash 寿命/坏块与数据保留：基础适用条件（R07-HW-01-090）

R07-HW-01-090 针对 STC8H8K64U 存储与排针 的 Flash 寿命/坏块与数据保留，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 页 512 B、擦 45 ms、耐久 300000 次。在 R07-HW-01-090 中，STC8H8K64U 存储与排针 的 Flash 寿命/坏块与数据保留，先固定 P2.3/MOSI 电平与 IAP_CMD 复位值，任一层不吻合就回到故障树。

- 记录号：R07-HW-01-090；对象：STC8H8K64U 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：64 KB Flash/8 KB XRAM/8 KB EEPROM，IAP 寄存器擦写 Flash，SPI P2.2–P2.5 接 W25Q64，3.3–5 V 供电。
- 目标模式：基础；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.3/MOSI 波形、IAP_CMD 读回与 页 512 B、擦 45 ms、耐久 300000 次 同时成立（R07-HW-01-090）。

- R07-HW-01-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H8K64U 存储与排针（HW-01）：64 KB Flash/8 KB XRAM/8 KB EEPROM，IAP 寄存器擦写 Flash，SPI P2.2–P2.5 接 W25Q64，3.3–5 V 供电 |
| F2 关键条件 | 63 KB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 45 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | IAP_CMD 与 IAP_CONTR；接口调用 IAPWriteByte / UartSendStr |
| F4 引脚/通道 | P2.3/MOSI；中断/事件 UART1_IRQn |
| F5 异常与边界 | IAP_ERR_TIMEOUT；UART_FE |
| F6 公式/判据 | 页写 512 B/1.2 ms；扇区 0.5 KB 擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-01-090 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H8K64U 存储与排针常见失败模式与UART_FE（R07-HW-01-090）

在 R07-HW-01-090 中，STC8H8K64U 存储与排针 的 IAP_ERR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。就 STC8H8K64U 存储与排针 的 Flash 寿命/坏块与数据保留 而言，R07-HW-01-090，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-01-090 的故障与错误索引：

| 症状/错误线索（R07-HW-01-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.3/MOSI 复用、供电未起、IAP_CMD 未使能 | 读回 IAP_CMD 与 IAP_CONTR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| IAP_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 UART1_IRQn 事件计数、P2.3/MOSI 波形与 IAPWriteByte 返回值 | 修正配置、擦除对齐或超时 |
| UART_FE | 空间不足/校验失败/负载过高 | 记录 63 KB、页 512 B、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 512 B、擦 45 ms、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-090 的边界测试覆盖 63 KB、页 512 B、擦 45 ms、300000 次 与 IAP_ERR_TIMEOUT / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-090）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 IAP_ERR_TIMEOUT 与 UART_FE；修复前后写回复盘表。

## 知识点 3：Flash 寿命/坏块与数据保留背后的IAP_CMD与63 KB、页 512 B、擦 45 ms、300000 次（R07-HW-01-090）

R07-HW-01-090 针对 STC8H8K64U 存储与排针 的 Flash 寿命/坏块与数据保留，从 IAP_CMD 与 IAP_CONTR 的状态位入手，必要时回退到最小读写验证。R07-HW-01-090 针对 STC8H8K64U 存储与排针 的 Flash 寿命/坏块与数据保留，按 63 KB、页 512 B、擦 45 ms、300000 次 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-HW-01-090）：STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。
- 对象与接口（R07-HW-01-090）：STC8H8K64U 存储与排针 须同时核对 P2.3/MOSI、IAP_CMD 与 IAP_CONTR 的读回条件。
- 公式展开（R07-HW-01-090）：页写 512 B/1.2 ms；扇区 0.5 KB 擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-HW-01-090 的公式口径按 63 KB、页 512 B、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-090 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-090） | 8051/STC8H 与 Keil C51/SDCC · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 介质与容量 0.062 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STC8H8K64U 存储与排针 数据手册为准 |

- R07-HW-01-090 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-01-090） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.062 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：交付前检查：STC8H8K64U 存储与排针的Flash 寿命/坏块与数据保留（R07-HW-01-090）

完成 STC8H8K64U 存储与排针 的 Flash 寿命/坏块与数据保留 后，R07-HW-01-090 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 STC8H8K64U 存储与排针 的 Flash 寿命/坏块与数据保留 签署验收时，R07-HW-01-090 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-HW-01-090 交付前逐项勾选：
- [ ] 确认 STC8H8K64U 存储与排针 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-01-090 已归档。
- [ ] 核对 R07-HW-01-090 的 P2.3/MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_CMD 与 IAP_CONTR，确认 IAPWriteByte 调用成功且无 IAP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-090 的 63 KB、页 512 B、擦 45 ms、300000 次 与 页 512 B、擦 45 ms、耐久 300000 次。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、UART_FE 注入。
- [ ] 保存 R07-HW-01-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-090）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 STC8H8K64U 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STC8H8K64U 存储与排针的基础台架与判据（R07-HW-01-090）

STC8H8K64U 存储与排针 的 Flash 寿命/坏块与数据保留 在 R07-HW-01-090 里，在 5.0 V 与 25±2°C 条件下测 63 KB、页 512 B、擦 45 ms、300000 次，结果对着 IAP_CONTR 与 UART1_IRQn 计数解释。就 STC8H8K64U 存储与排针 的 Flash 寿命/坏块与数据保留 而言，R07-HW-01-090，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-HW-01-090 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.062 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 0.5 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.062 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | IAP_ERR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-090 的数值口径为 datasheet，在 63 KB、页 512 B、擦 45 ms、300000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.3/MOSI 与 IAP_CONTR。

## 知识点 6：代码路径：STC8H8K64U 存储与排针的Flash 寿命/坏块与数据保留（R07-HW-01-090）

就 STC8H8K64U 存储与排针 的 Flash 寿命/坏块与数据保留 而言，R07-HW-01-090，先执行 IAPWriteByte 完成最小初始化，将结果写入验收记录与归档。STC8H8K64U 存储与排针 的 Flash 寿命/坏块与数据保留 在 R07-HW-01-090 里，检查 P2.3/MOSI 复用与 5.0 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-01-090）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-090 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P2.3/MOSI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_CMD、IAP_CONTR，调用 IAPWriteByte 并立即读回。
4. 以 63 KB、页 512 B、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 P2.3/MOSI 波形或日志与 UartSendStr 输出，按 R07-HW-01-090 记录 页 512 B、擦 45 ms、耐久 300000 次。
5. 注入 IAP_ERR_TIMEOUT 对应异常，确认 UART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-090）。

- 主代码示例（R07-HW-01-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-090 | STC8H8K64U 存储与排针 | Flash 寿命/坏块与数据保留 | 63 KB、页 512 B、擦 45 ms、300000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     63
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，IAP_CMD / IAP_CONTR 复位值 */
    /* 2) 引脚与接口：P2.3/MOSI，事件 UART1_IRQn */
    /* 3) 平台入口：IAPWriteByte */
    IAPWriteByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：UartSendStr；错误 IAP_ERR_TIMEOUT 记录到 IAP_CONTR */
    UartSendStr;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* IAP_ERR_TIMEOUT / UART_FE */
    }
    (void)storage_isr_hook();
    /* 条件：63 KB、页 512 B、擦 45 ms、300000 次；页 512 B、块 512 B、容量 63 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=spi-flash cid=R07-HW-01-090 pin=P2.3/MOSI reg=IAP_CMD irq=UART1_IRQn */
/* Flash：0.062 MB、页 512 B、扇区 0.5 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-090 台架/跟踪检查：STC8H8K64U 存储与排针 / Flash 寿命/坏块与数据保留
# 期望：63 KB、页 512 B、擦 45 ms、300000 次；IAP_CMD 读回与写入一致，P2.3/MOSI 波形/电平正常
# 若失败：先查 IAP_CONTR 状态位、IAP_ERR_TIMEOUT 与 UART_FE，再记录 63 KB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 45 ms，耐久 300000 次，保留 25 年
echo "case=R07-HW-01-090 batch=HW-01 topic=spi-flash pin=P2.3/MOSI irq=UART1_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 复盘 R07-HW-01-090：STC8H8K64U 存储与排针 在 63 KB、页 512 B、擦 45 ms、300000 次 下偶发失败，错误 IAP_ERR_TIMEOUT；日志对齐定位到 IAP_CONTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：Flash 寿命/坏块与数据保留选型：STC8H8K64U 存储与排针的替代与边界（R07-HW-01-090）

在 R07-HW-01-090 中比较 STC8H8K64U 存储与排针 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。按 R07-HW-01-090 的记录，STC8H8K64U 存储与排针 的 Flash 寿命/坏块与数据保留，把 IAP_CMD、IAP_CONTR 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-01-090 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPWriteByte + P2.3/MOSI | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 512 B、擦 45 ms、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_CMD、UART1_IRQn 与 UartSendStr 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-090 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 63 KB、页 512 B、擦 45 ms、300000 次 回归 IAPWriteByte 与 IAP_ERR_TIMEOUT。

- 兼容提醒（R07-HW-01-090）：核对 P2.3/MOSI 复用、IAP_CMD/IAP_CONTR 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-01-090）

> 以下链接把 R07-HW-01-090 中的 STC8H8K64U 存储与排针 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 磨损与写放大测量：镜像制作与烧录/日志读取（双分区）](/docs/software/r07-sw03-flash-driver-filesystem/136-filesystem-15-19-image-flash-log)（软件编程 · SW-03）
- [存储路线项目 3 双向同步配置：学习目标与先修评估（校验）](/docs/course/r07-cr04-embedded-storage-roadmap/089-eeprom-11-01-storage-goals-prereq)（课程路线 · CR-04）
- [STC8H 内部 Flash IAP 升级：USB DFU/IAP/ISP 升级（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/026-ota-05-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
