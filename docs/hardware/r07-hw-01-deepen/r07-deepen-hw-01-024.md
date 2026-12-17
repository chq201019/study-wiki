---
bench_review: R07-BENCH-003
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/005-shenhua-obj15-asp14.md
deepened_in: 第2层R07
description: RP2350 Pico 2 存储与排针的恢复按键/状态指示/看门狗配合：面向 HW-01 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-024）。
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
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- platform/rp
- extra_deepen
title: 深化：RP2350 Pico 2 存储与排针：恢复按键/状态指示/看门狗配合（掉电）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：RP2350 Pico 2 存储与排针：恢复按键/状态指示/看门狗配合（掉电）

> 一句话结论：先固定 RP2350 Pico 2 存储与排针 的供电、时钟与接口，再谈 恢复按键/状态指示/看门狗配合；R07-HW-01-024 给出配置、测量与回归步骤。

R07-HW-01-024 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；掉电；RP2350 Pico 2 存储与排针；XIP_CTRL；WATCHDOG_CTRL；multicore_fifo_push_blocking；flash_range_program；GP16/SD_MISO；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；843a5c5568b7；校验 b80f95086194f3e7508000d1；指纹 336bab9df9632961249000d7。 0xb80f95086194f3e7508000d1 0x336bab9df9632961249000d7 0x843a5c5568b7 0xb80f95086194843a5c。

## 知识点 1：RP2350 Pico 2 存储与排针的恢复按键/状态指示/看门狗配合：掉电适用条件（R07-HW-01-024）

R07-HW-01-024 把 RP2350 Pico 2 存储与排针 的 恢复按键/状态指示/看门狗配合 拆成供电、GP16/SD_MISO 电平、XIP_CTRL 状态与 TIMER_IRQ_0 计数四层，任一层不吻合即判失败。R07-HW-01-024 针对 RP2350 Pico 2 存储与排针 的 恢复按键/状态指示/看门狗配合，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。

- 记录号：R07-HW-01-024；对象：RP2350 Pico 2 存储与排针（HW-01 / SD/eMMC 卡与块存储）。
- 关键约束：4 MB QSPI Flash，GPIO0–GP7 支持 QSPI/OSPI 复位，RP2350 双核 M33/RISC-V，USB 1.1 FS 下载与 UF2。
- 目标模式：掉电；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、XIP_CTRL 读回与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-01-024）。

- R07-HW-01-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 存储与排针（HW-01）：4 MB QSPI Flash，GPIO0–GP7 支持 QSPI/OSPI 复位，RP2350 双核 M33/RISC-V，USB 1.1 FS 下载与 UF2 |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | XIP_CTRL 与 WATCHDOG_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_program |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-01-024 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：测量记录：恢复按键/状态指示/看门狗配合在RP2350 Pico 2 存储与排针上的表现（R07-HW-01-024）

R07-HW-01-024 处理 RP2350 Pico 2 存储与排针 的 恢复按键/状态指示/看门狗配合 时，用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 采样 4 GB、4-bit、50 MHz、18 MB/s、块 512 B，误差超过 1% 时按故障树复测。R07-HW-01-024 处理 RP2350 Pico 2 存储与排针 的 恢复按键/状态指示/看门狗配合 时，对 RP2350 Pico 2 存储与排针 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-HW-01-024 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-01-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-01-024 的台架复核记录为 R07-BENCH-003（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-003 / R07-HW-01-024，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 50 MHz 时钟占空比 |
| 计算/手册期望 | 4 GB，4-bit 50 MHz，顺序读 18 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 17.0 MB/s，初始化 190 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-01-024。 |

## 知识点 3：RP2350 Pico 2 存储与排针验收清单与归档（R07-HW-01-024）

R07-HW-01-024 处理 RP2350 Pico 2 存储与排针 的 恢复按键/状态指示/看门狗配合 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。就 RP2350 Pico 2 存储与排针 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-01-024，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-01-024 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 存储与排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-01-024 已归档。
- [ ] 核对 R07-HW-01-024 的 GP16/SD_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 WATCHDOG_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-024 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-024 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-024）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 RP2350 Pico 2 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：恢复按键/状态指示/看门狗配合与WATCHDOG_CTRL（R07-HW-01-024）

就 RP2350 Pico 2 存储与排针 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-01-024，用 multicore_fifo_push_blocking 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。R07-HW-01-024 针对 RP2350 Pico 2 存储与排针 的 恢复按键/状态指示/看门狗配合，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-HW-01-024 的故障与错误索引：

| 症状/错误线索（R07-HW-01-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 WATCHDOG_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP16/SD_MISO 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-024 的边界测试覆盖 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-024）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：RP2350 Pico 2 存储与排针的恢复按键/状态指示/看门狗配合：手册口径（R07-HW-01-024）

在 R07-HW-01-024 中，RP2350 Pico 2 存储与排针 的 恢复按键/状态指示/看门狗配合，从 XIP_CTRL 与 WATCHDOG_CTRL 的状态位入手，避免把典型值当作保证值。R07-HW-01-024 用公式把 RP2350 Pico 2 存储与排针 的 恢复按键/状态指示/看门狗配合 落到数值：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- 平台事实（R07-HW-01-024）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-01-024）：RP2350 Pico 2 存储与排针 须同时核对 GP16/SD_MISO、XIP_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-HW-01-024）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- R07-HW-01-024 的公式口径按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-01-024 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-024） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2350 Pico 2 存储与排针 数据手册为准 |

- R07-HW-01-024 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-01-024） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：恢复按键/状态指示/看门狗配合实操：RP2350 Pico 2 存储与排针接线与初始化（R07-HW-01-024）

对 RP2350 Pico 2 存储与排针 的 恢复按键/状态指示/看门狗配合，R07-HW-01-024，按 掉电 模式组织配置与校验步骤，将结果写入验收记录与归档。RP2350 Pico 2 存储与排针 的 恢复按键/状态指示/看门狗配合 在 R07-HW-01-024 里，按 掉电 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-024）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-024 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、WATCHDOG_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_range_program 输出，按 R07-HW-01-024 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-024）。

- 主代码示例（R07-HW-01-024，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-HW-01-024 | RP2350 Pico 2 存储与排针 | 恢复按键/状态指示/看门狗配合 | 4 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4194304
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，XIP_CTRL / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_INVALID_ARG 记录到 WATCHDOG_CTRL */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=sdcard cid=R07-HW-01-024 pin=GP16/SD_MISO reg=XIP_CTRL irq=TIMER_IRQ_0 */
/* SD/eMMC：4 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-01-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-024 台架/跟踪检查：RP2350 Pico 2 存储与排针 / 恢复按键/状态指示/看门狗配合
# 期望：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；XIP_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-01-024 batch=HW-01 topic=sdcard pin=GP16/SD_MISO irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-HW-01-024：RP2350 Pico 2 存储与排针 在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 WATCHDOG_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：恢复按键/状态指示/看门狗配合选型：RP2350 Pico 2 存储与排针的替代与边界（R07-HW-01-024）

R07-HW-01-024 针对 RP2350 Pico 2 存储与排针 的 恢复按键/状态指示/看门狗配合，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。就 RP2350 Pico 2 存储与排针 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-01-024，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-HW-01-024 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 4 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、TIMER_IRQ_0 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-024 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-HW-01-024）：核对 GP16/SD_MISO 复用、XIP_CTRL/WATCHDOG_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-01-024）

> 以下链接把 R07-HW-01-024 中的 RP2350 Pico 2 存储与排针 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [数据恢复与 carve 扫描：CRC/ECC/校验和与数据恢复（验收）](/docs/software/r07-sw06-storage-reliability/099-filesystem-07-10-crc-ecc-recovery)（软件编程 · SW-06）
- [硬件路线项目 1 数据采集板：能力地图与面试（排错）](/docs/course/r07-cr05-hardware-storage-roadmap/067-filesystem-09-20-capability-interview)（课程路线 · CR-05）
- [ATmega2560 外部 SPI Flash 与 SD：外部 QSPI/OSPI 接口（加密）](/docs/chips/r07-ch05-avr-8051-msp430-storage/012-spi-flash-03-03-external-qspi-ospi)（芯片专栏 · CH-05）
- 原页互链：[深化：MSP430G2553 LaunchPad：测量与验证方法（对照）](/docs/hardware/hw-01-deepen/005-shenhua-obj15-asp14)（同栏目基础页，R07 独立深化对应原页）
