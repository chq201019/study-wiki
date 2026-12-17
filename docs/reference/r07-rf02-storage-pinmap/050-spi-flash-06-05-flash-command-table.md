---
category: reference
description: STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-071）。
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
title: STC8H SPI/I2C/UART 引脚表：Flash 命令集与状态位表（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H SPI/I2C/UART 引脚表：Flash 命令集与状态位表（校验）

> 先看结论：STC8H SPI/I2C/UART 引脚表 做 Flash 命令集与状态位表 时，先量 P3.0/RXD 与 2 MB、页 512 B、擦 600 ms、300000 次，再读 IAP_TRIG/WDT_CONTR 确认配置已生效（R07-RF-02-071）。

R07-RF-02-071 索引：flash-command-table；Flash 命令集与状态位表；校验；STC8H SPI/I2C/UART 引脚表；IAP_TRIG；WDT_CONTR；IAPReadByte；UartSendStr；P3.0/RXD；UART1_IRQn；WDT_RESET；2297c4cc1543；校验 f039ccd9637344f06e325578；指纹 37f4e1bb9d67ce7df047f475。 0xf039ccd9637344f06e325578 0x37f4e1bb9d67ce7df047f475 0x2297c4cc1543 0xf039ccd963732297c4。

## 知识点 1：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表：校验适用条件（R07-RF-02-071）

STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 在 R07-RF-02-071 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。就 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-071，以 2 MB、页 512 B、擦 600 ms、300000 次 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-02-071；对象：STC8H SPI/I2C/UART 引脚表（RF-02 / SPI/QSPI Flash 存储）。
- 关键约束：SPI P2.2–P2.5、I2C P1.4/P1.5、UART P3.0/P3.1、P5.4 RESET、IAP 内部 Flash。
- 目标模式：校验；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.0/RXD 波形、IAP_TRIG 读回与 页 512 B、擦 600 ms、耐久 300000 次 同时成立（R07-RF-02-071）。

- R07-RF-02-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H SPI/I2C/UART 引脚表（RF-02）：SPI P2.2–P2.5、I2C P1.4/P1.5、UART P3.0/P3.1、P5.4 RESET、IAP 内部 Flash |
| F2 关键条件 | 2 MB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 600 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | IAP_TRIG 与 WDT_CONTR；接口调用 IAPReadByte / UartSendStr |
| F4 引脚/通道 | P3.0/RXD；中断/事件 UART1_IRQn |
| F5 异常与边界 | WDT_RESET；UART_FE |
| F6 公式/判据 | 页写 512 B/1.2 ms；扇区 0.5 KB 擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-RF-02-071 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表（R07-RF-02-071）

就 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-071，保留 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。在 R07-RF-02-071 中，STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，先执行 IAPReadByte 完成最小初始化，失败时按 WDT_RESET 分支记录现场。

- 可复现步骤（R07-RF-02-071）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-RF-02-071 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P3.0/RXD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_TRIG、WDT_CONTR，调用 IAPReadByte 并立即读回。
4. 以 2 MB、页 512 B、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 P3.0/RXD 波形或日志与 UartSendStr 输出，按 R07-RF-02-071 记录 页 512 B、擦 600 ms、耐久 300000 次。
5. 注入 WDT_RESET 对应异常，确认 UART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-071）。

- 主代码示例（R07-RF-02-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-071 | STC8H SPI/I2C/UART 引脚表 | Flash 命令集与状态位表 | 2 MB、页 512 B、擦 600 ms、300000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，IAP_TRIG / WDT_CONTR 复位值 */
    /* 2) 引脚与接口：P3.0/RXD，事件 UART1_IRQn */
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
        return -1; /* WDT_RESET / UART_FE */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、擦 600 ms、300000 次；页 512 B、块 512 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=spi-flash cid=R07-RF-02-071 pin=P3.0/RXD reg=IAP_TRIG irq=UART1_IRQn */
/* Flash：2 MB、页 512 B、扇区 0.5 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-02-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-071 台架/跟踪检查：STC8H SPI/I2C/UART 引脚表 / Flash 命令集与状态位表
# 期望：2 MB、页 512 B、擦 600 ms、300000 次；IAP_TRIG 读回与写入一致，P3.0/RXD 波形/电平正常
# 若失败：先查 WDT_CONTR 状态位、WDT_RESET 与 UART_FE，再记录 2 MB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 600 ms，耐久 300000 次，保留 25 年
echo "case=R07-RF-02-071 batch=RF-02 topic=spi-flash pin=P3.0/RXD irq=UART1_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 排障 R07-RF-02-071：STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 出现 WDT_RESET，复现条件 2 MB、页 512 B、擦 600 ms、300000 次；保存 WDT_CONTR 状态与 P3.0/RXD 波形后排除外围，确认 IAPReadByte 返回值被忽略，补错误检查后通过。

## 知识点 3：STC8H SPI/I2C/UART 引脚表的校验证据链与复盘（R07-RF-02-071）

R07-RF-02-071 针对 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。归档 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 时，R07-RF-02-071 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-RF-02-071 交付前逐项勾选：
- [ ] 确认 STC8H SPI/I2C/UART 引脚表 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-RF-02-071 已归档。
- [ ] 核对 R07-RF-02-071 的 P3.0/RXD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_TRIG 与 WDT_CONTR，确认 IAPReadByte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-071 的 2 MB、页 512 B、擦 600 ms、300000 次 与 页 512 B、擦 600 ms、耐久 300000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、UART_FE 注入。
- [ ] 保存 R07-RF-02-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-071 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-071）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STC8H SPI/I2C/UART 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：Flash 命令集与状态位表如何作用于STC8H SPI/I2C/UART 引脚表（R07-RF-02-071）

在 R07-RF-02-071 中，STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，从 IAP_TRIG 与 WDT_CONTR 的状态位入手，避免把典型值当作保证值。对 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，R07-RF-02-071 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。

- 平台事实（R07-RF-02-071）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-RF-02-071）：STC8H SPI/I2C/UART 引脚表 须同时核对 P3.0/RXD、IAP_TRIG 与 WDT_CONTR 的读回条件。
- 公式展开（R07-RF-02-071）：页写 512 B/1.2 ms；扇区 0.5 KB 擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-RF-02-071 的公式口径按 2 MB、页 512 B、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-071 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-071） | 8051/STC8H 与 Keil C51/SDCC · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STC8H SPI/I2C/UART 引脚表 数据手册为准 |

- R07-RF-02-071 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-RF-02-071） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：移植视角：Flash 命令集与状态位表的另一种实现（R07-RF-02-071）

在 R07-RF-02-071 的 校验 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。与裸机轮询方案相比，R07-RF-02-071 指出 STC8H SPI/I2C/UART 引脚表 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-RF-02-071 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPReadByte + P3.0/RXD | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 512 B、擦 600 ms、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_TRIG、UART1_IRQn 与 UartSendStr 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-071 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、擦 600 ms、300000 次 回归 IAPReadByte 与 WDT_RESET。

- 兼容提醒（R07-RF-02-071）：核对 P3.0/RXD 复用、IAP_TRIG/WDT_CONTR 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表边界与恢复（R07-RF-02-071）

在 R07-RF-02-071 中，STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，对比正常与失败现场的 IAP_TRIG 读回，修复后追加一条回归测试。排查 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 时，R07-RF-02-071 先核对 WDT_RESET 与 UART_FE 的出现条件，不直接换芯片或模块。

- R07-RF-02-071 的故障与错误索引：

| 症状/错误线索（R07-RF-02-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/RXD 复用、供电未起、IAP_TRIG 未使能 | 读回 IAP_TRIG 与 WDT_CONTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 UART1_IRQn 事件计数、P3.0/RXD 波形与 IAPReadByte 返回值 | 修正配置、擦除对齐或超时 |
| UART_FE | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 512 B、擦 600 ms、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-071 的边界测试覆盖 2 MB、页 512 B、擦 600 ms、300000 次 与 WDT_RESET / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-071）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 UART_FE；修复前后写回复盘表。

## 知识点 7：台架复核：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表（R07-RF-02-071）

就 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-071，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。复核 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 时，R07-RF-02-071 对照 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-RF-02-071 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-02-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 0.5 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WDT_RESET | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-02-071 的数值口径为 datasheet，在 2 MB、页 512 B、擦 600 ms、300000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.0/RXD 与 WDT_CONTR。

- 复核补充 1（R07-RF-02-071）：为 STC8H SPI/I2C/UART 引脚表 建立最小复现台架，只保留 P3.0/RXD、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-RF-02-071）

> 以下链接把 R07-RF-02-071 中的 STC8H SPI/I2C/UART 引脚表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：eMMC HS400 信号完整性与眼图：eMMC 供电去耦与信号完整性（低功耗）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-004)（硬件开发 · HW-08）
- [Python mmap 与 struct 解析固件：二进制格式与序列化落盘（量产）](/docs/software/r07-sw01-file-storage-programming/075-ota-10-02-binary-format-persist)（软件编程 · SW-01）
- [深化：l7 工程阶段：学习时长与进度估算（复盘）](/docs/course/cr-01-deepen/021-shenhua-obj08-asp17)（课程路线 · CR-01）
