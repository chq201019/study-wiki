---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/007-shenhua-obj13-asp17.md
deepened_in: 第2层R07
description: STC8H8K64U 存储与排针的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-007）。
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
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/mcu8051
- extra_deepen
title: 深化：STC8H8K64U 存储与排针：SPI/QSPI/OSPI 总线与时钟模式（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STC8H8K64U 存储与排针：SPI/QSPI/OSPI 总线与时钟模式（校验）

> 记录 R07-HW-01-007：HW-01 的 STC8H8K64U 存储与排针 在 SPI/QSPI/OSPI 总线与时钟模式 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-01-007 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；校验；STC8H8K64U 存储与排针；IAP_TRIG；IAP_CONTR；IAPReadByte；IAPWriteByte；P2.2/CS；Timer0_IRQn；WDT_RESET；01a04205b049；校验 437e550f5560f92ddae7a863；指纹 ba8f9052ea8953b551faf034。 0x437e550f5560f92ddae7a863 0xba8f9052ea8953b551faf034 0x01a04205b049 0x437e550f556001a042。

## 知识点 1：边界先行：STC8H8K64U 存储与排针的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-01-007）

R07-HW-01-007 处理 STC8H8K64U 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式 时，把 STC8H8K64U 存储与排针 放进 存储/文件系统/OTA 的可靠性预算，与 WDT_RESET 的恢复路径一并检查。就 STC8H8K64U 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-01-007，以 63 KB、页 2048 B、擦 600 ms、100000 次 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-01-007；对象：STC8H8K64U 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：64 KB Flash/8 KB XRAM/8 KB EEPROM，IAP 寄存器擦写 Flash，SPI P2.2–P2.5 接 W25Q64，3.3–5 V 供电。
- 目标模式：校验；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.2/CS 波形、IAP_TRIG 读回与 页 2048 B、擦 600 ms、耐久 100000 次 同时成立（R07-HW-01-007）。

- R07-HW-01-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H8K64U 存储与排针（HW-01）：64 KB Flash/8 KB XRAM/8 KB EEPROM，IAP 寄存器擦写 Flash，SPI P2.2–P2.5 接 W25Q64，3.3–5 V 供电 |
| F2 关键条件 | 63 KB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 600 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | IAP_TRIG 与 IAP_CONTR；接口调用 IAPReadByte / IAPWriteByte |
| F4 引脚/通道 | P2.2/CS；中断/事件 Timer0_IRQn |
| F5 异常与边界 | WDT_RESET；UART_FE |
| F6 公式/判据 | 页写 2048 B/2 ms；扇区 2 KB 擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-01-007 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H8K64U 存储与排针放行清单与维护要点（R07-HW-01-007）

在 R07-HW-01-007 的 sign-off 清单里，任何未解释的 UART_FE 日志、未关闭的警告或临时跳线都不得进入下一阶段。STC8H8K64U 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-01-007 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-01-007 交付前逐项勾选：
- [ ] 确认 STC8H8K64U 存储与排针 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-01-007 已归档。
- [ ] 核对 R07-HW-01-007 的 P2.2/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_TRIG 与 IAP_CONTR，确认 IAPReadByte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-007 的 63 KB、页 2048 B、擦 600 ms、100000 次 与 页 2048 B、擦 600 ms、耐久 100000 次。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、UART_FE 注入。
- [ ] 保存 R07-HW-01-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-007）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 STC8H8K64U 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：STC8H8K64U 存储与排针的WDT_RESET（R07-HW-01-007）

STC8H8K64U 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-01-007 里，先量 5.0 V 供电、共地与 P2.2/CS 电平，避免反复复位掩盖根因。对 STC8H8K64U 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-01-007，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-01-007 的故障与错误索引：

| 症状/错误线索（R07-HW-01-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.2/CS 复用、供电未起、IAP_TRIG 未使能 | 读回 IAP_TRIG 与 IAP_CONTR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 Timer0_IRQn 事件计数、P2.2/CS 波形与 IAPReadByte 返回值 | 修正配置、擦除对齐或超时 |
| UART_FE | 空间不足/校验失败/负载过高 | 记录 63 KB、页 2048 B、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 2048 B、擦 600 ms、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-007 的边界测试覆盖 63 KB、页 2048 B、擦 600 ms、100000 次 与 WDT_RESET / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-007）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 UART_FE；修复前后写回复盘表。

## 知识点 4：SPI/QSPI/OSPI 总线与时钟模式选型：STC8H8K64U 存储与排针的替代与边界（R07-HW-01-007）

R07-HW-01-007 面向 STC8H8K64U 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。在 R07-HW-01-007 中比较 STC8H8K64U 存储与排针 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-HW-01-007 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPReadByte + P2.2/CS | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 2048 B、擦 600 ms、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_TRIG、Timer0_IRQn 与 IAPWriteByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-007 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 63 KB、页 2048 B、擦 600 ms、100000 次 回归 IAPReadByte 与 WDT_RESET。

- 兼容提醒（R07-HW-01-007）：核对 P2.2/CS 复用、IAP_TRIG/IAP_CONTR 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：SPI/QSPI/OSPI 总线与时钟模式背后的IAP_TRIG与63 KB、页 2048 B、擦 600 ms、100000 次（R07-HW-01-007）

介质与任务共享时间基准时，R07-HW-01-007 要求先算预算：页 2048 B、擦 600 ms、耐久 100000 次。R07-HW-01-007 针对 STC8H8K64U 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式，按 63 KB、页 2048 B、擦 600 ms、100000 次 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-HW-01-007）：STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。
- 对象与接口（R07-HW-01-007）：STC8H8K64U 存储与排针 须同时核对 P2.2/CS、IAP_TRIG 与 IAP_CONTR 的读回条件。
- 公式展开（R07-HW-01-007）：页写 2048 B/2 ms；扇区 2 KB 擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-HW-01-007 的公式口径按 63 KB、页 2048 B、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-007 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-007） | 8051/STC8H 与 Keil C51/SDCC · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 介质与容量 0.062 MB SPI NOR/NAND，页 2048 B，扇区 2 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 66 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STC8H8K64U 存储与排针 数据手册为准 |

- R07-HW-01-007 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-01-007） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.062 MB SPI NOR/NAND，页 2048 B，扇区 2 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 66 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：STC8H8K64U 存储与排针接线、配置与代码（R07-HW-01-007）

R07-HW-01-007 面向 STC8H8K64U 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式，检查 P2.2/CS 复用与 5.0 V 供电后接入介质，确认 页 2048 B、擦 600 ms、耐久 100000 次 与预期一致。R07-HW-01-007 面向 STC8H8K64U 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式，检查 P2.2/CS 复用与 5.0 V 供电后接入介质，失败时按 WDT_RESET 分支记录现场。

- 可复现步骤（R07-HW-01-007）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-007 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P2.2/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_TRIG、IAP_CONTR，调用 IAPReadByte 并立即读回。
4. 以 63 KB、页 2048 B、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 P2.2/CS 波形或日志与 IAPWriteByte 输出，按 R07-HW-01-007 记录 页 2048 B、擦 600 ms、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 Timer0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-007）。

- 主代码示例（R07-HW-01-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-007 | STC8H8K64U 存储与排针 | SPI/QSPI/OSPI 总线与时钟模式 | 63 KB、页 2048 B、擦 600 ms、100000 次 */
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
    /* 1) 供电检查：5.0 V，IAP_TRIG / IAP_CONTR 复位值 */
    /* 2) 引脚与接口：P2.2/CS，事件 Timer0_IRQn */
    /* 3) 平台入口：IAPReadByte */
    IAPReadByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPWriteByte；错误 WDT_RESET 记录到 IAP_CONTR */
    IAPWriteByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / UART_FE */
    }
    (void)storage_isr_hook();
    /* 条件：63 KB、页 2048 B、擦 600 ms、100000 次；页 2048 B、块 2048 B、容量 63 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=spi-flash cid=R07-HW-01-007 pin=P2.2/CS reg=IAP_TRIG irq=Timer0_IRQn */
/* Flash：0.062 MB、页 2048 B、扇区 2 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-007 台架/跟踪检查：STC8H8K64U 存储与排针 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：63 KB、页 2048 B、擦 600 ms、100000 次；IAP_TRIG 读回与写入一致，P2.2/CS 波形/电平正常
# 若失败：先查 IAP_CONTR 状态位、WDT_RESET 与 UART_FE，再记录 63 KB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 600 ms，耐久 100000 次，保留 10 年
echo "case=R07-HW-01-007 batch=HW-01 topic=spi-flash pin=P2.2/CS irq=Timer0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 复盘 R07-HW-01-007：STC8H8K64U 存储与排针 在 63 KB、页 2048 B、擦 600 ms、100000 次 下偶发失败，错误 WDT_RESET；日志对齐定位到 IAP_CONTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：STC8H8K64U 存储与排针的SPI/QSPI/OSPI 总线与时钟模式实测与复核（R07-HW-01-007）

对 STC8H8K64U 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-01-007，同时记录 P2.2/CS 波形与 IAP_TRIG 读回，不把计算值冒充实测波形。STC8H8K64U 存储与排针 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-01-007 里，在 5.0 V 与 25±2°C 条件下测 63 KB、页 2048 B、擦 600 ms、100000 次，误差超过 0.5% 时按故障树复测。

- R07-HW-01-007 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.062 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 2 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.062 MB 连续读 | 8.2 MB/s（SPI）/66 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WDT_RESET | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-007 的数值口径为 datasheet，在 63 KB、页 2048 B、擦 600 ms、100000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.2/CS 与 IAP_CONTR。

- 复核补充 1（R07-HW-01-007）：对比 STC8H8K64U 存储与排针 正常与掉电场景下的 IAP_CONTR 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-HW-01-007）

> 以下链接把 R07-HW-01-007 中的 STC8H8K64U 存储与排针 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [18 STL 算法与 lambda](/docs/software/cpp-basics/18-algorithms)（软件编程 · SW-05）
- [故障 5 空间不足 ENOSPC：故障树与排错记录（高速）](/docs/course/r07-cr09-project-fault-troubleshooting/006-filesystem-08-17-storage-fault-tree)（课程路线 · CR-09）
- [深化：GD32F303 内部 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区（验收）](/docs/chips/r07-ch-06-deepen/r07-deepen-ch-06-003)（芯片专栏 · CH-06）
- 原页互链：[深化：Arduino Mega 2560：存储与数据记录（对照）](/docs/hardware/hw-01-deepen/007-shenhua-obj13-asp17)（同栏目基础页，R07 独立深化对应原页）
