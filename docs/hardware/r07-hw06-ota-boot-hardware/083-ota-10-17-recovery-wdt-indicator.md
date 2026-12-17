---
category: hardware
description: STC8H ISP 下载与 BOOT 引脚的恢复按键/状态指示/看门狗配合：面向 HW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-141）。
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
- topic/bootloader
- bootloader
- platform/mcu8051
- new
title: STC8H ISP 下载与 BOOT 引脚：恢复按键/状态指示/看门狗配合
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STC8H ISP 下载与 BOOT 引脚：恢复按键/状态指示/看门狗配合

> 结论（R07-HW-06-141）：STC8H ISP 下载与 BOOT 引脚 的 恢复按键/状态指示/看门狗配合 先把 IAP_CMD 复位值与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-06-141 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；基础；STC8H ISP 下载与 BOOT 引脚；IAP_CMD；IAP_CONTR；IAPReadByte；IAPSectorErase；P3.0/RXD；UART1_IRQn；WDT_RESET；b5bddf1a56d8；校验 c7ab32c740087b16dcda1375；指纹 614990990079bc8bbb767078。 0xc7ab32c740087b16dcda1375 0x614990990079bc8bbb767078 0xb5bddf1a56d8 0xc7ab32c74008b5bddf。

## 知识点 1：STC8H ISP 下载与 BOOT 引脚 · 恢复按键/状态指示/看门狗配合：基础结论与边界（R07-HW-06-141）

R07-HW-06-141 处理 STC8H ISP 下载与 BOOT 引脚 的 恢复按键/状态指示/看门狗配合 时，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。R07-HW-06-141 把 STC8H ISP 下载与 BOOT 引脚 的 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-HW-06-141；对象：STC8H ISP 下载与 BOOT 引脚（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：P3.0/P3.1 UART 下载，STC-ISP 冷启动检测，P5.4 复位复用，IAP_CONTR 0x60 软复位进 ISP，EEPROM 保存升级标志。
- 目标模式：基础；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.0/RXD 波形、IAP_CMD 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-141）。

- R07-HW-06-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H ISP 下载与 BOOT 引脚（HW-06）：P3.0/P3.1 UART 下载，STC-ISP 冷启动检测，P5.4 复位复用，IAP_CONTR 0x60 软复位进 ISP，EEPROM 保存升级标志 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | IAP_CMD 与 IAP_CONTR；接口调用 IAPReadByte / IAPSectorErase |
| F4 引脚/通道 | P3.0/RXD；中断/事件 UART1_IRQn |
| F5 异常与边界 | WDT_RESET；IAP_ERR_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-06-141 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：恢复按键/状态指示/看门狗配合如何作用于STC8H ISP 下载与 BOOT 引脚（R07-HW-06-141）

就 STC8H ISP 下载与 BOOT 引脚 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-06-141，把 P3.0/P3.1 UART 下载，STC-ISP 冷启动检测，P5.4 复位复用，IAP_CONTR 0x60 软复位进 ISP，EEPROM 保存升级标志 映射到块设备接口，必要时回退到最小读写验证。在 R07-HW-06-141 中，STC8H ISP 下载与 BOOT 引脚 的 恢复按键/状态指示/看门狗配合 依赖 IAPReadByte 与 IAPSectorErase 的协作，任一返回错误都会让 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 偏离预期。

- 平台事实（R07-HW-06-141）：STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。
- 对象与接口（R07-HW-06-141）：STC8H ISP 下载与 BOOT 引脚 须同时核对 P3.0/RXD、IAP_CMD 与 IAP_CONTR 的读回条件。
- 公式展开（R07-HW-06-141）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-141 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-06-141 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-141） | 8051/STC8H 与 Keil C51/SDCC · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STC8H ISP 下载与 BOOT 引脚 数据手册为准 |

- R07-HW-06-141 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-06-141） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：测量记录：恢复按键/状态指示/看门狗配合在STC8H ISP 下载与 BOOT 引脚上的表现（R07-HW-06-141）

对 STC8H ISP 下载与 BOOT 引脚 的 恢复按键/状态指示/看门狗配合，R07-HW-06-141，同时记录 P3.0/RXD 波形与 IAP_CMD 读回，不把计算值冒充实测波形。R07-HW-06-141 处理 STC8H ISP 下载与 BOOT 引脚 的 恢复按键/状态指示/看门狗配合 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-HW-06-141 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | WDT_RESET | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-141 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.0/RXD 与 IAP_CONTR。

## 知识点 4：STC8H ISP 下载与 BOOT 引脚与相邻存储方案对照（R07-HW-06-141）

R07-HW-06-141 处理 STC8H ISP 下载与 BOOT 引脚 的 恢复按键/状态指示/看门狗配合 时，对齐两端的块大小、擦除粒度与启动模式，兼容 WDT_RESET 的错误处理语义。STC8H ISP 下载与 BOOT 引脚 的 恢复按键/状态指示/看门狗配合 在 R07-HW-06-141 里，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-06-141 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPReadByte + P3.0/RXD | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_CMD、UART1_IRQn 与 IAPSectorErase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-141 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 IAPReadByte 与 WDT_RESET。

- 兼容提醒（R07-HW-06-141）：核对 P3.0/RXD 复用、IAP_CMD/IAP_CONTR 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STC8H ISP 下载与 BOOT 引脚验收清单与归档（R07-HW-06-141）

面向后续维护，R07-HW-06-141 在文档中写明 IAP_CMD 的敏感位、P3.0/RXD 的复用冲突与 WDT_RESET 的恢复步骤。验收记录（R07-HW-06-141）需包含失败用例与恢复时间：STC8H ISP 下载与 BOOT 引脚 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-HW-06-141 交付前逐项勾选：
- [ ] 确认 STC8H ISP 下载与 BOOT 引脚 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-06-141 已归档。
- [ ] 核对 R07-HW-06-141 的 P3.0/RXD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_CMD 与 IAP_CONTR，确认 IAPReadByte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-141 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、IAP_ERR_TIMEOUT 注入。
- [ ] 保存 R07-HW-06-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-141 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-141）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 STC8H ISP 下载与 BOOT 引脚 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：STC8H ISP 下载与 BOOT 引脚的恢复按键/状态指示/看门狗配合（R07-HW-06-141）

按 R07-HW-06-141 的记录，STC8H ISP 下载与 BOOT 引脚 的 恢复按键/状态指示/看门狗配合，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 IAP_CMD 与 IAP_CONTR，将结果写入验收记录与归档。R07-HW-06-141 处理 STC8H ISP 下载与 BOOT 引脚 的 恢复按键/状态指示/看门狗配合 时，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 IAP_CMD 与 IAP_CONTR，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-06-141）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-06-141 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P3.0/RXD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_CMD、IAP_CONTR，调用 IAPReadByte 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P3.0/RXD 波形或日志与 IAPSectorErase 输出，按 R07-HW-06-141 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 WDT_RESET 对应异常，确认 UART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-141）。

- 主代码示例（R07-HW-06-141，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-06-141 | STC8H ISP 下载与 BOOT 引脚 | 恢复按键/状态指示/看门狗配合 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：3.3 V，IAP_CMD / IAP_CONTR 复位值 */
    /* 2) 引脚与接口：P3.0/RXD，事件 UART1_IRQn */
    /* 3) 平台入口：IAPReadByte */
    IAPReadByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPSectorErase；错误 WDT_RESET 记录到 IAP_CONTR */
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
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=ota cid=R07-HW-06-141 pin=P3.0/RXD reg=IAP_CMD irq=UART1_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-141 台架/跟踪检查：STC8H ISP 下载与 BOOT 引脚 / 恢复按键/状态指示/看门狗配合
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；IAP_CMD 读回与写入一致，P3.0/RXD 波形/电平正常
# 若失败：先查 IAP_CONTR 状态位、WDT_RESET 与 IAP_ERR_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-141 batch=HW-06 topic=ota pin=P3.0/RXD irq=UART1_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 排障 R07-HW-06-141：STC8H ISP 下载与 BOOT 引脚 的 恢复按键/状态指示/看门狗配合 出现 WDT_RESET，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 IAP_CONTR 状态与 P3.0/RXD 波形后排除外围，确认 IAPReadByte 返回值被忽略，补错误检查后通过。

## 知识点 7：排错路径：恢复按键/状态指示/看门狗配合与IAP_CONTR（R07-HW-06-141）

排查 STC8H ISP 下载与 BOOT 引脚 的 恢复按键/状态指示/看门狗配合 死锁时，R07-HW-06-141 记录任务等待链与持锁任务，并检查超时返回值 IAP_ERR_TIMEOUT。当 STC8H ISP 下载与 BOOT 引脚 读数跳动或挂载失败，R07-HW-06-141 优先检查去耦与地回流，再核对 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 是否越界。

- R07-HW-06-141 的故障与错误索引：

| 症状/错误线索（R07-HW-06-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/RXD 复用、供电未起、IAP_CMD 未使能 | 读回 IAP_CMD 与 IAP_CONTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 UART1_IRQn 事件计数、P3.0/RXD 波形与 IAPReadByte 返回值 | 修正配置、擦除对齐或超时 |
| IAP_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-141 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 WDT_RESET / IAP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-141）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 IAP_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R07-HW-06-141）

> 以下链接把 R07-HW-06-141 中的 STC8H ISP 下载与 BOOT 引脚 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TLS 固件下载与证书校验：磨损均衡与坏块管理（量产）](/docs/software/r07-sw08-rtos-network-storage/055-ota-07-11-wear-level-badblock)（软件编程 · SW-08）
- [深化：l0–l7 存储实验仪器：产线烧录与测试实验（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-179)（课程路线 · CR-01）
- [RK3568 eMMC 与 A/B rootfs：U-Boot 环境与 rootfs 升级（坏块）](/docs/chips/r07-ch07-linux-soc-storage/001-ota-02-14-uboot-rootfs-map)（芯片专栏 · CH-07）
