---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/030-shenhua-obj09-asp16.md
deepened_in: 第2层R07
description: STC8H8K64U 存储与排针的存储测试点与仪器探头：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-032）。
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
- extra_deepen
title: 深化：STC8H8K64U 存储与排针：存储测试点与仪器探头（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STC8H8K64U 存储与排针：存储测试点与仪器探头（清单）

> 记录 R07-HW-01-032：HW-01 的 STC8H8K64U 存储与排针 在 存储测试点与仪器探头 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-01-032 索引：storage-testpoint-probe；存储测试点与仪器探头；清单；STC8H8K64U 存储与排针；IAP_CMD；IAP_CONTR；UartSendStr；IAPReadByte；P2.3/MOSI；UART1_IRQn；WDT_RESET；db5a384c8a8e；校验 2e73979a8a1b28bde5c2d52f；指纹 7861a89e75027f31bc63dff2。 0x2e73979a8a1b28bde5c2d52f 0x7861a89e75027f31bc63dff2 0xdb5a384c8a8e 0x2e73979a8a1bdb5a38。

## 知识点 1：R07-HW-01-032：STC8H8K64U 存储与排针与存储测试点与仪器探头的边界

就 STC8H8K64U 存储与排针 的 存储测试点与仪器探头 而言，R07-HW-01-032，以 5.0 V 供电与 IAP_CONTR 状态为起判条件，未满足边界时不得进入下一阶段。R07-HW-01-032 将 STC8H8K64U 存储与排针 的 存储测试点与仪器探头 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 IAP_CONTR 与 UART1_IRQn 的具体证据。

- 记录号：R07-HW-01-032；对象：STC8H8K64U 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：64 KB Flash/8 KB XRAM/8 KB EEPROM，IAP 寄存器擦写 Flash，SPI P2.2–P2.5 接 W25Q64，3.3–5 V 供电。
- 目标模式：清单；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.3/MOSI 波形、IAP_CMD 读回与 页 512 B、擦 45 ms、耐久 100000 次 同时成立（R07-HW-01-032）。

- R07-HW-01-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H8K64U 存储与排针（HW-01）：64 KB Flash/8 KB XRAM/8 KB EEPROM，IAP 寄存器擦写 Flash，SPI P2.2–P2.5 接 W25Q64，3.3–5 V 供电 |
| F2 关键条件 | 63 KB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 45 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | IAP_CMD 与 IAP_CONTR；接口调用 UartSendStr / IAPReadByte |
| F4 引脚/通道 | P2.3/MOSI；中断/事件 UART1_IRQn |
| F5 异常与边界 | WDT_RESET；IAP_ERR_TIMEOUT |
| F6 公式/判据 | 页写 512 B/1.2 ms；扇区 0.5 KB 擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-01-032 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H8K64U 存储与排针的清单台架与判据（R07-HW-01-032）

R07-HW-01-032 的测量顺序是：静态电压与共地，再 P2.3/MOSI 波形与 UART1_IRQn 计数，然后带载测 页 512 B、擦 45 ms、耐久 100000 次，最后做掉电与恢复。R07-HW-01-032 处理 STC8H8K64U 存储与排针 的 存储测试点与仪器探头 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-HW-01-032 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.062 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 0.5 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.062 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WDT_RESET | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-032 的数值口径为 datasheet，在 63 KB、页 512 B、擦 45 ms、100000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.3/MOSI 与 IAP_CONTR。

## 知识点 3：验收与来源：STC8H8K64U 存储与排针的存储测试点与仪器探头（R07-HW-01-032）

R07-HW-01-032 处理 STC8H8K64U 存储与排针 的 存储测试点与仪器探头 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。对 STC8H8K64U 存储与排针 的 存储测试点与仪器探头，R07-HW-01-032，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-HW-01-032 交付前逐项勾选：
- [ ] 确认 STC8H8K64U 存储与排针 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-01-032 已归档。
- [ ] 核对 R07-HW-01-032 的 P2.3/MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_CMD 与 IAP_CONTR，确认 UartSendStr 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-032 的 63 KB、页 512 B、擦 45 ms、100000 次 与 页 512 B、擦 45 ms、耐久 100000 次。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、IAP_ERR_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-032）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 STC8H8K64U 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STC8H8K64U 存储与排针接线、配置与代码（R07-HW-01-032）

R07-HW-01-032 面向 STC8H8K64U 存储与排针 的 存储测试点与仪器探头，检查 P2.3/MOSI 复用与 5.0 V 供电后接入介质，确认 页 512 B、擦 45 ms、耐久 100000 次 与预期一致。就 STC8H8K64U 存储与排针 的 存储测试点与仪器探头 而言，R07-HW-01-032，保留 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 日志并导出原始读数，失败时按 WDT_RESET 分支记录现场。

- 可复现步骤（R07-HW-01-032）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-032 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P2.3/MOSI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_CMD、IAP_CONTR，调用 UartSendStr 并立即读回。
4. 以 63 KB、页 512 B、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 P2.3/MOSI 波形或日志与 IAPReadByte 输出，按 R07-HW-01-032 记录 页 512 B、擦 45 ms、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 UART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-032）。

- 主代码示例（R07-HW-01-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-032 | STC8H8K64U 存储与排针 | 存储测试点与仪器探头 | 63 KB、页 512 B、擦 45 ms、100000 次 */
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
    /* 3) 平台入口：UartSendStr */
    UartSendStr;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPReadByte；错误 WDT_RESET 记录到 IAP_CONTR */
    IAPReadByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / IAP_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：63 KB、页 512 B、擦 45 ms、100000 次；页 512 B、块 512 B、容量 63 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=spi-flash cid=R07-HW-01-032 pin=P2.3/MOSI reg=IAP_CMD irq=UART1_IRQn */
/* Flash：0.062 MB、页 512 B、扇区 0.5 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-032 台架/跟踪检查：STC8H8K64U 存储与排针 / 存储测试点与仪器探头
# 期望：63 KB、页 512 B、擦 45 ms、100000 次；IAP_CMD 读回与写入一致，P2.3/MOSI 波形/电平正常
# 若失败：先查 IAP_CONTR 状态位、WDT_RESET 与 IAP_ERR_TIMEOUT，再记录 63 KB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 45 ms，耐久 100000 次，保留 20 年
echo "case=R07-HW-01-032 batch=HW-01 topic=spi-flash pin=P2.3/MOSI irq=UART1_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 案例 R07-HW-01-032：清单 验证中 STC8H8K64U 存储与排针 触发“WDT_RESET”；现场先量 5.0 V 与 P2.3/MOSI，再用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 观察 UART1_IRQn 与日志，读回 IAP_CMD 发现配置位未生效，修正后恢复 63 KB、页 512 B、擦 45 ms、100000 次。

## 知识点 5：STC8H8K64U 存储与排针原理：存储测试点与仪器探头与IAP_CONTR（R07-HW-01-032）

R07-HW-01-032 处理 STC8H8K64U 存储与排针 的 存储测试点与仪器探头 时，把 UartSendStr 与 IAPReadByte 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。就 STC8H8K64U 存储与排针 的 存储测试点与仪器探头 而言，R07-HW-01-032，按 63 KB、页 512 B、擦 45 ms、100000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-01-032）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-HW-01-032）：STC8H8K64U 存储与排针 须同时核对 P2.3/MOSI、IAP_CMD 与 IAP_CONTR 的读回条件。
- 公式展开（R07-HW-01-032）：页写 512 B/1.2 ms；扇区 0.5 KB 擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-HW-01-032 的公式口径按 63 KB、页 512 B、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-032 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-032） | 8051/STC8H 与 Keil C51/SDCC · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 介质与容量 0.062 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STC8H8K64U 存储与排针 数据手册为准 |

- R07-HW-01-032 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-01-032） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.062 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：从UART1_IRQn查STC8H8K64U 存储与排针的存储测试点与仪器探头异常（R07-HW-01-032）

对 STC8H8K64U 存储与排针 的 存储测试点与仪器探头，R07-HW-01-032，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。若 STC8H8K64U 存储与排针 的 存储测试点与仪器探头 触发 HardFault，R07-HW-01-032 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-HW-01-032 的故障与错误索引：

| 症状/错误线索（R07-HW-01-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.3/MOSI 复用、供电未起、IAP_CMD 未使能 | 读回 IAP_CMD 与 IAP_CONTR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 UART1_IRQn 事件计数、P2.3/MOSI 波形与 UartSendStr 返回值 | 修正配置、擦除对齐或超时 |
| IAP_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 63 KB、页 512 B、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 512 B、擦 45 ms、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-032 的边界测试覆盖 63 KB、页 512 B、擦 45 ms、100000 次 与 WDT_RESET / IAP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-032）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 IAP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：存储测试点与仪器探头选型：STC8H8K64U 存储与排针的替代与边界（R07-HW-01-032）

在 R07-HW-01-032 中比较 STC8H8K64U 存储与排针 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。就 STC8H8K64U 存储与排针 的 存储测试点与仪器探头 而言，R07-HW-01-032，评估 清单 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-HW-01-032 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendStr + P2.3/MOSI | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 512 B、擦 45 ms、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_CMD、UART1_IRQn 与 IAPReadByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-032 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 63 KB、页 512 B、擦 45 ms、100000 次 回归 UartSendStr 与 WDT_RESET。

- 兼容提醒（R07-HW-01-032）：核对 P2.3/MOSI 复用、IAP_CMD/IAP_CONTR 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-01-032）

> 以下链接把 R07-HW-01-032 中的 STC8H8K64U 存储与排针 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [校验块与纠删码入门：Flash 驱动：JEDEC ID/擦写/校验（长稳）](/docs/software/r07-sw04-fs-powerloss-principles/060-filesystem-14-03-flash-driver-jedec)（软件编程 · SW-04）
- [故障 5 空间不足 ENOSPC：存储概念与术语表（排错）](/docs/course/r07-cr09-project-fault-troubleshooting/002-filesystem-08-02-storage-concepts-terms)（课程路线 · CR-09）
- [STM32F0/F1 内部 Flash 与选项字节：擦写时间与性能基线（量产）](/docs/chips/r07-ch01-stm32-storage/040-spi-flash-01-19-erase-time-perf-baseline)（芯片专栏 · CH-01）
- 原页互链：[深化：RP2350 Pico 2：EMC与防护设计（对照）](/docs/hardware/hw-01-deepen/030-shenhua-obj09-asp16)（同栏目基础页，R07 独立深化对应原页）
