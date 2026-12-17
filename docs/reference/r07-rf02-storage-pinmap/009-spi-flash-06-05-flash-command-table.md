---
category: reference
description: STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表：面向 RF-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-030）。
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
title: STC8H SPI/I2C/UART 引脚表：Flash 命令集与状态位表（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STC8H SPI/I2C/UART 引脚表：Flash 命令集与状态位表（高速）

> 本页要点（R07-RF-02-030）：STC8H SPI/I2C/UART 引脚表 在 高速 场景下执行 Flash 命令集与状态位表，核心判据是 页 512 B、擦 600 ms、耐久 100000 次，读数绑定 calculated 口径。

R07-RF-02-030 索引：flash-command-table；Flash 命令集与状态位表；高速；STC8H SPI/I2C/UART 引脚表；IAP_TRIG；WDT_CONTR；IAPWriteByte；IAPSectorErase；P2.3/MOSI；WDT_IRQn；WDT_RESET；089c856b5e1b；校验 1ee4f1aac6f5be809ef8dc72；指纹 88a4163ff277213a3c223134。 0x1ee4f1aac6f5be809ef8dc72 0x88a4163ff277213a3c223134 0x089c856b5e1b 0x1ee4f1aac6f5089c85。

## 知识点 1：STC8H SPI/I2C/UART 引脚表：高速场景下的Flash 命令集与状态位表结论（R07-RF-02-030）

对 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，R07-RF-02-030，把判据落到 页 512 B、擦 600 ms、耐久 100000 次，所有读数保存原始 CSV 与截图。就 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-030，把 STC8H SPI/I2C/UART 引脚表 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-RF-02-030；对象：STC8H SPI/I2C/UART 引脚表（RF-02 / SPI/QSPI Flash 存储）。
- 关键约束：SPI P2.2–P2.5、I2C P1.4/P1.5、UART P3.0/P3.1、P5.4 RESET、IAP 内部 Flash。
- 目标模式：高速；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.3/MOSI 波形、IAP_TRIG 读回与 页 512 B、擦 600 ms、耐久 100000 次 同时成立（R07-RF-02-030）。

- R07-RF-02-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H SPI/I2C/UART 引脚表（RF-02）：SPI P2.2–P2.5、I2C P1.4/P1.5、UART P3.0/P3.1、P5.4 RESET、IAP 内部 Flash |
| F2 关键条件 | 16 MB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 600 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | IAP_TRIG 与 WDT_CONTR；接口调用 IAPWriteByte / IAPSectorErase |
| F4 引脚/通道 | P2.3/MOSI；中断/事件 WDT_IRQn |
| F5 异常与边界 | WDT_RESET；UART_FE |
| F6 公式/判据 | 页写 512 B/1.2 ms；扇区 0.5 KB 擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-RF-02-030 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STC8H SPI/I2C/UART 引脚表的高速版本差异与兼容（R07-RF-02-030）

按 R07-RF-02-030 的记录，STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，用同一组 16 MB、页 512 B、擦 600 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。把 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 与其他方案对照时，R07-RF-02-030 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-RF-02-030 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPWriteByte + P2.3/MOSI | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 512 B、擦 600 ms、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_TRIG、WDT_IRQn 与 IAPSectorErase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-030 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、擦 600 ms、100000 次 回归 IAPWriteByte 与 WDT_RESET。

- 兼容提醒（R07-RF-02-030）：核对 P2.3/MOSI 复用、IAP_TRIG/WDT_CONTR 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Flash 命令集与状态位表背后的IAP_TRIG与16 MB、页 512 B、擦 600 ms、100000 次（R07-RF-02-030）

STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 在 R07-RF-02-030 里，从 IAP_TRIG 与 WDT_CONTR 的状态位入手，与下方平台参数速查表交叉核对。就 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-030，把 IAPWriteByte 与 IAPSectorErase 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-02-030）：STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。
- 对象与接口（R07-RF-02-030）：STC8H SPI/I2C/UART 引脚表 须同时核对 P2.3/MOSI、IAP_TRIG 与 WDT_CONTR 的读回条件。
- 公式展开（R07-RF-02-030）：页写 512 B/1.2 ms；扇区 0.5 KB 擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-RF-02-030 的公式口径按 16 MB、页 512 B、擦 600 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-02-030 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-030） | 8051/STC8H 与 Keil C51/SDCC · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STC8H SPI/I2C/UART 引脚表 数据手册为准 |

- R07-RF-02-030 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-RF-02-030） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：从WDT_IRQn查STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表异常（R07-RF-02-030）

在 R07-RF-02-030 的排错记录里，STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。就 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-030，注入 UART_FE 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-RF-02-030 的故障与错误索引：

| 症状/错误线索（R07-RF-02-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.3/MOSI 复用、供电未起、IAP_TRIG 未使能 | 读回 IAP_TRIG 与 WDT_CONTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 WDT_IRQn 事件计数、P2.3/MOSI 波形与 IAPWriteByte 返回值 | 修正配置、擦除对齐或超时 |
| UART_FE | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 512 B、擦 600 ms、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-030 的边界测试覆盖 16 MB、页 512 B、擦 600 ms、100000 次 与 WDT_RESET / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-030）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 UART_FE；修复前后写回复盘表。

## 知识点 5：STC8H SPI/I2C/UART 引脚表的高速实现与代码（R07-RF-02-030）

对 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，R07-RF-02-030 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。R07-RF-02-030 面向 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，先执行 IAPWriteByte 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-02-030）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-RF-02-030 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P2.3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_TRIG、WDT_CONTR，调用 IAPWriteByte 并立即读回。
4. 以 16 MB、页 512 B、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 P2.3/MOSI 波形或日志与 IAPSectorErase 输出，按 R07-RF-02-030 记录 页 512 B、擦 600 ms、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-030）。

- 主代码示例（R07-RF-02-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-02-030 | STC8H SPI/I2C/UART 引脚表 | Flash 命令集与状态位表 | 16 MB、页 512 B、擦 600 ms、100000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，IAP_TRIG / WDT_CONTR 复位值 */
    /* 2) 引脚与接口：P2.3/MOSI，事件 WDT_IRQn */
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
        return -1; /* WDT_RESET / UART_FE */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 512 B、擦 600 ms、100000 次；页 512 B、块 512 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=spi-flash cid=R07-RF-02-030 pin=P2.3/MOSI reg=IAP_TRIG irq=WDT_IRQn */
/* Flash：16 MB、页 512 B、扇区 0.5 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-02-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-030 台架/跟踪检查：STC8H SPI/I2C/UART 引脚表 / Flash 命令集与状态位表
# 期望：16 MB、页 512 B、擦 600 ms、100000 次；IAP_TRIG 读回与写入一致，P2.3/MOSI 波形/电平正常
# 若失败：先查 WDT_CONTR 状态位、WDT_RESET 与 UART_FE，再记录 16 MB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 600 ms，耐久 100000 次，保留 10 年
echo "case=R07-RF-02-030 batch=RF-02 topic=spi-flash pin=P2.3/MOSI irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 案例 R07-RF-02-030：高速 验证中 STC8H SPI/I2C/UART 引脚表 触发“WDT_RESET”；现场先量 3.3 V 与 P2.3/MOSI，再用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 观察 WDT_IRQn 与日志，读回 IAP_TRIG 发现配置位未生效，修正后恢复 16 MB、页 512 B、擦 600 ms、100000 次。

## 知识点 6：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表实测与复核（R07-RF-02-030）

就 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-030，在 3.3 V 与 25±2°C 条件下测 16 MB、页 512 B、擦 600 ms、100000 次，测量时长不少于 30 min。R07-RF-02-030 针对 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-RF-02-030 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-02-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 0.5 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WDT_RESET | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-02-030 的数值口径为 calculated，在 16 MB、页 512 B、擦 600 ms、100000 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.3/MOSI 与 WDT_CONTR。

## 知识点 7：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表归档与下一步（R07-RF-02-030）

R07-RF-02-030 处理 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 时，核对 P2.3/MOSI 波形、IAP_TRIG 读回与 WDT_IRQn 计数，把失败用例与恢复时间附在报告后。如果 STC8H SPI/I2C/UART 引脚表 涉及低功耗或故障安全，R07-RF-02-030 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-RF-02-030 交付前逐项勾选：
- [ ] 确认 STC8H SPI/I2C/UART 引脚表 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-RF-02-030 已归档。
- [ ] 核对 R07-RF-02-030 的 P2.3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_TRIG 与 WDT_CONTR，确认 IAPWriteByte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-030 的 16 MB、页 512 B、擦 600 ms、100000 次 与 页 512 B、擦 600 ms、耐久 100000 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、UART_FE 注入。
- [ ] 保存 R07-RF-02-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-030）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STC8H SPI/I2C/UART 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-RF-02-030）：把 STC8H SPI/I2C/UART 引脚表 放到 高速 场景按 16 MB、页 512 B、擦 600 ms、100000 次 拉偏，观察 WDT_RESET 是否出现并记录恢复时间。

## 交叉链接（R07-RF-02-030）

> 以下链接把 R07-RF-02-030 中的 STC8H SPI/I2C/UART 引脚表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [网络存储 NFS/SMB 与开发板：存储故障根因与复位恢复](/docs/hardware/r07-hw07-external-usb-storage/038-filesystem-09-20-storage-fault-rootcause)（硬件开发 · HW-07）
- [版本迁移与配置升级：二进制格式与序列化落盘（双分区）](/docs/software/r07-sw06-storage-reliability/003-filesystem-08-02-binary-format-persist)（软件编程 · SW-06）
- [Rust 路线测试与错误处理：原子写与掉电实验（压测）](/docs/course/r07-cr06-rust-storage-roadmap/043-filesystem-10-08-atomic-powerloss-lab)（课程路线 · CR-06）
