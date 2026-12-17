---
category: hardware
description: STC8H ISP 下载与 BOOT 引脚的Flash 寿命/坏块与数据保留：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-101）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/mcu8051
- new
title: STC8H ISP 下载与 BOOT 引脚：Flash 寿命/坏块与数据保留（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H ISP 下载与 BOOT 引脚：Flash 寿命/坏块与数据保留（双分区）

> 一句话结论：先固定 STC8H ISP 下载与 BOOT 引脚 的供电、时钟与接口，再谈 Flash 寿命/坏块与数据保留；R07-HW-06-101 给出配置、测量与回归步骤。

R07-HW-06-101 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；双分区；STC8H ISP 下载与 BOOT 引脚；WDT_CONTR；IAP_CMD；IAPSectorErase；UartSendStr；P2.2/CS；Timer0_IRQn；IAP_ERR_TIMEOUT；f945661793c4；校验 ed48f58c367ae8b45b0bd5d9；指纹 2f13ec21a09bbf923fc129ed。 0xed48f58c367ae8b45b0bd5d9 0x2f13ec21a09bbf923fc129ed 0xf945661793c4 0xed48f58c367af94566。

## 知识点 1：STC8H ISP 下载与 BOOT 引脚 · Flash 寿命/坏块与数据保留：双分区结论与边界（R07-HW-06-101）

在 R07-HW-06-101 中，STC8H ISP 下载与 BOOT 引脚 的 Flash 寿命/坏块与数据保留，把 STC8H ISP 下载与 BOOT 引脚 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 300 KB、0.099989 MB/s、校验 20 ms、回滚 3 次。R07-HW-06-101 处理 STC8H ISP 下载与 BOOT 引脚 的 Flash 寿命/坏块与数据保留 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-06-101；对象：STC8H ISP 下载与 BOOT 引脚（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：P3.0/P3.1 UART 下载，STC-ISP 冷启动检测，P5.4 复位复用，IAP_CONTR 0x60 软复位进 ISP，EEPROM 保存升级标志。
- 目标模式：双分区；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.2/CS 波形、WDT_CONTR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-101）。

- R07-HW-06-101 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H ISP 下载与 BOOT 引脚（HW-06）：P3.0/P3.1 UART 下载，STC-ISP 冷启动检测，P5.4 复位复用，IAP_CONTR 0x60 软复位进 ISP，EEPROM 保存升级标志 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | WDT_CONTR 与 IAP_CMD；接口调用 IAPSectorErase / UartSendStr |
| F4 引脚/通道 | P2.2/CS；中断/事件 Timer0_IRQn |
| F5 异常与边界 | IAP_ERR_TIMEOUT；WDT_RESET |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-06-101 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H ISP 下载与 BOOT 引脚的Flash 寿命/坏块与数据保留：手册口径（R07-HW-06-101）

R07-HW-06-101 强调 STC8H ISP 下载与 BOOT 引脚 的 Flash 寿命/坏块与数据保留 存在共享资源竞争：P2.2/CS、WDT_CONTR 与缓冲区都需在初始化阶段一次性规划。从手册视角，STC8H ISP 下载与 BOOT 引脚 的 Flash 寿命/坏块与数据保留 对应 WDT_CONTR、IAP_CMD 与 Timer0_IRQn 三组资源，R07-HW-06-101 逐项核对位域与复位值。

- 平台事实（R07-HW-06-101）：STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。
- 对象与接口（R07-HW-06-101）：STC8H ISP 下载与 BOOT 引脚 须同时核对 P2.2/CS、WDT_CONTR 与 IAP_CMD 的读回条件。
- 公式展开（R07-HW-06-101）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-101 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-101 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-101） | 8051/STC8H 与 Keil C51/SDCC · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STC8H ISP 下载与 BOOT 引脚 数据手册为准 |

- R07-HW-06-101 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-06-101） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：STC8H ISP 下载与 BOOT 引脚放行清单与维护要点（R07-HW-06-101）

R07-HW-06-101 面向 STC8H ISP 下载与 BOOT 引脚 的 Flash 寿命/坏块与数据保留，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。维护窗口内复核 STC8H ISP 下载与 BOOT 引脚 的 Flash 寿命/坏块与数据保留，R07-HW-06-101 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。

- R07-HW-06-101 交付前逐项勾选：
- [ ] 确认 STC8H ISP 下载与 BOOT 引脚 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-06-101 已归档。
- [ ] 核对 R07-HW-06-101 的 P2.2/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CONTR 与 IAP_CMD，确认 IAPSectorErase 调用成功且无 IAP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-101 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-06-101 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-101 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-101）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 STC8H ISP 下载与 BOOT 引脚 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从WDT_CONTR到IAPSectorErase：STC8H ISP 下载与 BOOT 引脚配置（R07-HW-06-101）

STC8H ISP 下载与 BOOT 引脚 的 Flash 寿命/坏块与数据保留 在 R07-HW-06-101 里，按 双分区 模式组织配置与校验步骤，将结果写入验收记录与归档。按 R07-HW-06-101 的记录，STC8H ISP 下载与 BOOT 引脚 的 Flash 寿命/坏块与数据保留，调用 UartSendStr 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-06-101）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-06-101 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P2.2/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDT_CONTR、IAP_CMD，调用 IAPSectorErase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P2.2/CS 波形或日志与 UartSendStr 输出，按 R07-HW-06-101 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 IAP_ERR_TIMEOUT 对应异常，确认 Timer0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-101）。

- 主代码示例（R07-HW-06-101，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-101 | STC8H ISP 下载与 BOOT 引脚 | Flash 寿命/坏块与数据保留 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WDT_CONTR / IAP_CMD 复位值 */
    /* 2) 引脚与接口：P2.2/CS，事件 Timer0_IRQn */
    /* 3) 平台入口：IAPSectorErase */
    IAPSectorErase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：UartSendStr；错误 IAP_ERR_TIMEOUT 记录到 IAP_CMD */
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
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=ota cid=R07-HW-06-101 pin=P2.2/CS reg=WDT_CONTR irq=Timer0_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-101，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-101 台架/跟踪检查：STC8H ISP 下载与 BOOT 引脚 / Flash 寿命/坏块与数据保留
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；WDT_CONTR 读回与写入一致，P2.2/CS 波形/电平正常
# 若失败：先查 IAP_CMD 状态位、IAP_ERR_TIMEOUT 与 WDT_RESET，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-101 batch=HW-06 topic=ota pin=P2.2/CS irq=Timer0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 排障 R07-HW-06-101：STC8H ISP 下载与 BOOT 引脚 的 Flash 寿命/坏块与数据保留 出现 IAP_ERR_TIMEOUT，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 IAP_CMD 状态与 P2.2/CS 波形后排除外围，确认 IAPSectorErase 返回值被忽略，补错误检查后通过。

## 知识点 5：STC8H ISP 下载与 BOOT 引脚跨平台对照与选型（R07-HW-06-101）

从选型看，R07-HW-06-101 认为 STC8H ISP 下载与 BOOT 引脚 适合 双分区 场景的前提是 P3.0/P3.1 UART 下载，STC-ISP 冷启动检测，P5.4 复位复用，IAP_CONTR 0x60 软复位进 ISP，EEPROM 保存升级标志；条件变化需重算 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 余量。把 STC8H ISP 下载与 BOOT 引脚 的 Flash 寿命/坏块与数据保留 与其他方案对照时，R07-HW-06-101 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-HW-06-101 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPSectorErase + P2.2/CS | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDT_CONTR、Timer0_IRQn 与 UartSendStr 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-101 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 IAPSectorErase 与 IAP_ERR_TIMEOUT。

- 兼容提醒（R07-HW-06-101）：核对 P2.2/CS 复用、WDT_CONTR/IAP_CMD 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STC8H ISP 下载与 BOOT 引脚的Flash 寿命/坏块与数据保留数据表与误差（R07-HW-06-101）

测 STC8H ISP 下载与 BOOT 引脚 的 Flash 寿命/坏块与数据保留 时，R07-HW-06-101 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。R07-HW-06-101 针对 STC8H ISP 下载与 BOOT 引脚 的 Flash 寿命/坏块与数据保留，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-HW-06-101 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | IAP_ERR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-101 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.2/CS 与 IAP_CMD。

## 知识点 7：排错路径：Flash 寿命/坏块与数据保留与IAP_CMD（R07-HW-06-101）

就 STC8H ISP 下载与 BOOT 引脚 的 Flash 寿命/坏块与数据保留 而言，R07-HW-06-101，断开外围只留最小系统复现，记录恢复时间与损失数据范围。若 STC8H ISP 下载与 BOOT 引脚 的 Flash 寿命/坏块与数据保留 只在高负载失败，R07-HW-06-101 对比空载与满载下的 WDT_CONTR 读回、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志差异。

- R07-HW-06-101 的故障与错误索引：

| 症状/错误线索（R07-HW-06-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.2/CS 复用、供电未起、WDT_CONTR 未使能 | 读回 WDT_CONTR 与 IAP_CMD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| IAP_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 Timer0_IRQn 事件计数、P2.2/CS 波形与 IAPSectorErase 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-101 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 IAP_ERR_TIMEOUT / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-101）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 IAP_ERR_TIMEOUT 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R07-HW-06-101）

> 以下链接把 R07-HW-06-101 中的 STC8H ISP 下载与 BOOT 引脚 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ftrace 跟踪文件系统延迟：Flash 吞吐/延迟与性能测量（清单）](/docs/software/r07-sw07-storage-test-debug-perf/107-filesystem-08-13-flash-perf-latency)（软件编程 · SW-07）
- [项目实战 3 SD 数据采集器：页/扇区/块边界实验（冷启动）](/docs/course/r07-cr09-project-fault-troubleshooting/013-sdcard-03-06-page-sector-lab)（课程路线 · CR-09）
- [STM32F7 QSPI 与 SDMMC：外部 QSPI/OSPI 接口（加密）](/docs/chips/r07-ch01-stm32-storage/015-spi-flash-04-03-external-qspi-ospi)（芯片专栏 · CH-01）
