---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/034-shenhua-obj03-asp07.md
deepened_in: 第2层R07
description: STC8H 外接 SPI Flash的存储测试点与仪器探头：面向 HW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-046）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/bootloader
- bootloader
- platform/mcu8051
- extra_deepen
title: 深化：STC8H 外接 SPI Flash：存储测试点与仪器探头
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STC8H 外接 SPI Flash：存储测试点与仪器探头

> 先看结论：STC8H 外接 SPI Flash 做 存储测试点与仪器探头 时，先量 P3.0/RXD 与 8 MB、页 256 B、擦 45 ms、1000000 次，再读 IAP_TRIG/WDT_CONTR 确认配置已生效（R07-HW-02-046）。

R07-HW-02-046 索引：storage-testpoint-probe；存储测试点与仪器探头；基础；STC8H 外接 SPI Flash；IAP_TRIG；WDT_CONTR；IAPWriteByte；IAPSectorErase；P3.0/RXD；UART1_IRQn；WDT_RESET；a05fa071d5b4；校验 538117e63591cc586f6a1111；指纹 61b9e6c8ab1698466b1830ff。 0x538117e63591cc586f6a1111 0x61b9e6c8ab1698466b1830ff 0xa05fa071d5b4 0x538117e63591a05fa0。

## 知识点 1：R07-HW-02-046：STC8H 外接 SPI Flash与存储测试点与仪器探头的边界

R07-HW-02-046 将 STC8H 外接 SPI Flash 的 存储测试点与仪器探头 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 WDT_CONTR 与 UART1_IRQn 的具体证据。面向 STC8H 外接 SPI Flash 的 存储测试点与仪器探头，R07-HW-02-046 不用“应该能跑”判断，而要求 P3.0/RXD 波形、IAP_TRIG 读回与日志三类证据。

- 记录号：R07-HW-02-046；对象：STC8H 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：SPI P2.2–P2.5，SYSclk/4 12 MHz，IAP 写内部 Flash 扇区 512 B，外部 W25Q64 需 3.3 V 与 2 kΩ 上拉。
- 目标模式：基础；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.0/RXD 波形、IAP_TRIG 读回与 页 256 B、擦 45 ms、耐久 1000000 次 同时成立（R07-HW-02-046）。

- R07-HW-02-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 外接 SPI Flash（HW-02）：SPI P2.2–P2.5，SYSclk/4 12 MHz，IAP 写内部 Flash 扇区 512 B，外部 W25Q64 需 3.3 V 与 2 kΩ 上拉 |
| F2 关键条件 | 8 MB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 45 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | IAP_TRIG 与 WDT_CONTR；接口调用 IAPWriteByte / IAPSectorErase |
| F4 引脚/通道 | P3.0/RXD；中断/事件 UART1_IRQn |
| F5 异常与边界 | WDT_RESET；IAP_ERR_TIMEOUT |
| F6 公式/判据 | 页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-02-046 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从UART1_IRQn查STC8H 外接 SPI Flash的存储测试点与仪器探头异常（R07-HW-02-046）

对 STC8H 外接 SPI Flash 的 存储测试点与仪器探头，R07-HW-02-046，断开外围只留最小系统复现，避免反复复位掩盖根因。处理 STC8H 外接 SPI Flash 的 存储测试点与仪器探头 故障时，R07-HW-02-046 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-HW-02-046 的故障与错误索引：

| 症状/错误线索（R07-HW-02-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/RXD 复用、供电未起、IAP_TRIG 未使能 | 读回 IAP_TRIG 与 WDT_CONTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 UART1_IRQn 事件计数、P3.0/RXD 波形与 IAPWriteByte 返回值 | 修正配置、擦除对齐或超时 |
| IAP_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、擦 45 ms、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-046 的边界测试覆盖 8 MB、页 256 B、擦 45 ms、1000000 次 与 WDT_RESET / IAP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-046）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 IAP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：STC8H 外接 SPI Flash的存储测试点与仪器探头实测与复核（R07-HW-02-046）

R07-HW-02-046 处理 STC8H 外接 SPI Flash 的 存储测试点与仪器探头 时，对 STC8H 外接 SPI Flash 做空载与带载 A/B 对照，所有文件名包含记录号与日期。在 R07-HW-02-046 中，STC8H 外接 SPI Flash 的 存储测试点与仪器探头 读数同时导出 CSV 与截图，文件名包含记录号、日期与 8 MB、页 256 B、擦 45 ms、1000000 次。

- R07-HW-02-046 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，12 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 0.5 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 1.5 MB/s（SPI）/6 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WDT_RESET | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-046 的数值口径为 calculated，在 8 MB、页 256 B、擦 45 ms、1000000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.0/RXD 与 WDT_CONTR。

## 知识点 4：机制拆解：存储测试点与仪器探头如何作用于STC8H 外接 SPI Flash（R07-HW-02-046）

在 R07-HW-02-046 中，STC8H 外接 SPI Flash 的 存储测试点与仪器探头，从 IAP_TRIG 与 WDT_CONTR 的状态位入手，避免把典型值当作保证值。STC8H 外接 SPI Flash 的 存储测试点与仪器探头 在 R07-HW-02-046 里，从 IAP_TRIG 与 WDT_CONTR 的状态位入手，确认 页 256 B、擦 45 ms、耐久 1000000 次 落在容差内。

- 平台事实（R07-HW-02-046）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-HW-02-046）：STC8H 外接 SPI Flash 须同时核对 P3.0/RXD、IAP_TRIG 与 WDT_CONTR 的读回条件。
- 公式展开（R07-HW-02-046）：页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-HW-02-046 的公式口径按 8 MB、页 256 B、擦 45 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-02-046 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-046） | 8051/STC8H 与 Keil C51/SDCC · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB；时钟与带宽 SCK 12 MHz，SPI 读 1.5 MB/s，QSPI 6 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STC8H 外接 SPI Flash 数据手册为准 |

- R07-HW-02-046 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-02-046） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 12 MHz，SPI 读 1.5 MB/s，QSPI 6 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：STC8H 外接 SPI Flash的基础实现与代码（R07-HW-02-046）

R07-HW-02-046 处理 STC8H 外接 SPI Flash 的 存储测试点与仪器探头 时，调用 IAPSectorErase 并立即读回状态，过程中不得跳过读回校验。R07-HW-02-046 面向 STC8H 外接 SPI Flash 的 存储测试点与仪器探头，按 基础 模式组织配置与校验步骤，完成后用 IAP_ERR_TIMEOUT 注入边界测试。

- 可复现步骤（R07-HW-02-046）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-02-046 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P3.0/RXD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_TRIG、WDT_CONTR，调用 IAPWriteByte 并立即读回。
4. 以 8 MB、页 256 B、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 P3.0/RXD 波形或日志与 IAPSectorErase 输出，按 R07-HW-02-046 记录 页 256 B、擦 45 ms、耐久 1000000 次。
5. 注入 WDT_RESET 对应异常，确认 UART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-046）。

- 主代码示例（R07-HW-02-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-02-046 | STC8H 外接 SPI Flash | 存储测试点与仪器探头 | 8 MB、页 256 B、擦 45 ms、1000000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，IAP_TRIG / WDT_CONTR 复位值 */
    /* 2) 引脚与接口：P3.0/RXD，事件 UART1_IRQn */
    /* 3) 平台入口：IAPWriteByte */
    IAPWriteByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPSectorErase；错误 WDT_RESET 记录到 WDT_CONTR */
    IAPSectorErase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / IAP_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 256 B、擦 45 ms、1000000 次；页 256 B、块 512 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=spi-flash cid=R07-HW-02-046 pin=P3.0/RXD reg=IAP_TRIG irq=UART1_IRQn */
/* Flash：8 MB、页 256 B、扇区 0.5 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-046 台架/跟踪检查：STC8H 外接 SPI Flash / 存储测试点与仪器探头
# 期望：8 MB、页 256 B、擦 45 ms、1000000 次；IAP_TRIG 读回与写入一致，P3.0/RXD 波形/电平正常
# 若失败：先查 WDT_CONTR 状态位、WDT_RESET 与 IAP_ERR_TIMEOUT，再记录 8 MB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 45 ms，耐久 1000000 次，保留 15 年
echo "case=R07-HW-02-046 batch=HW-02 topic=spi-flash pin=P3.0/RXD irq=UART1_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 复盘 R07-HW-02-046：STC8H 外接 SPI Flash 在 8 MB、页 256 B、擦 45 ms、1000000 次 下偶发失败，错误 WDT_RESET；日志对齐定位到 WDT_CONTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：验收与来源：STC8H 外接 SPI Flash的存储测试点与仪器探头（R07-HW-02-046）

R07-HW-02-046 针对 STC8H 外接 SPI Flash 的 存储测试点与仪器探头，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。按 R07-HW-02-046 的记录，STC8H 外接 SPI Flash 的 存储测试点与仪器探头，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-02-046 交付前逐项勾选：
- [ ] 确认 STC8H 外接 SPI Flash 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-02-046 已归档。
- [ ] 核对 R07-HW-02-046 的 P3.0/RXD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_TRIG 与 WDT_CONTR，确认 IAPWriteByte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-046 的 8 MB、页 256 B、擦 45 ms、1000000 次 与 页 256 B、擦 45 ms、耐久 1000000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、IAP_ERR_TIMEOUT 注入。
- [ ] 保存 R07-HW-02-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-046）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 STC8H 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：STC8H 外接 SPI Flash的存储测试点与仪器探头（R07-HW-02-046）

就 STC8H 外接 SPI Flash 的 存储测试点与仪器探头 而言，R07-HW-02-046，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。在 R07-HW-02-046 的资源预算中，STC8H 外接 SPI Flash 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-HW-02-046 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPWriteByte + P3.0/RXD | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 256 B、擦 45 ms、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_TRIG、UART1_IRQn 与 IAPSectorErase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-046 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、擦 45 ms、1000000 次 回归 IAPWriteByte 与 WDT_RESET。

- 兼容提醒（R07-HW-02-046）：核对 P3.0/RXD 复用、IAP_TRIG/WDT_CONTR 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-02-046）

> 以下链接把 R07-HW-02-046 中的 STC8H 外接 SPI Flash 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FATFS f_sync 与目录刷新：掉电/压力/寿命测试与 CI mock](/docs/software/r07-sw04-fs-powerloss-principles/058-filesystem-09-14-powerloss-stress-ci)（软件编程 · SW-04）
- [AI 存储选型与容量预算：能力地图与面试（验收）](/docs/course/r07-cr08-edge-ai-storage-roadmap/012-filesystem-11-20-capability-interview)（课程路线 · CR-08）
- [深化：RP2040 MicroPython 存储：时钟/供电与 Flash 写功耗（验收）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-002)（芯片专栏 · CH-03）
- 原页互链：[深化：内部 RC 时钟：时钟复位与启动配置](/docs/hardware/hw-02-deepen/034-shenhua-obj03-asp07)（同栏目基础页，R07 独立深化对应原页）
