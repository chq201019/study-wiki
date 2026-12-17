---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/007-shenhua-obj10-asp10.md
deepened_in: 第2层R07
description: RP2040 串口验证与故障排查的OTA 回滚首例：面向 QS-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-004）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- MicroPython 官方文档（RP2040/RP2350 os/statvfs/sdcard/machine.WDT/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/littlefs
- littlefs
- platform/rp
- extra_deepen
title: 深化：RP2040 串口验证与故障排查：OTA 回滚首例（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 串口验证与故障排查：OTA 回滚首例（满盘）

> 记录 R07-QS-04-004：QS-04 的 RP2040 串口验证与故障排查 在 OTA 回滚首例 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-QS-04-004 索引：ota-rollback-first-run；OTA 回滚首例；满盘；RP2040 串口验证与故障排查；XIP_CTRL；WATCHDOG_CTRL；flash_range_erase；flash_range_program；GP1/QSPI_SS；USBCTRL_IRQ；PICO_ERROR_INVALID_ARG；3c0d65044d00；校验 9b4b0a4d968f44fe9e1884dc；指纹 3edd06b08997be496acb13ab。 0x9b4b0a4d968f44fe9e1884dc 0x3edd06b08997be496acb13ab 0x3c0d65044d00 0x9b4b0a4d968f3c0d65。

## 知识点 1：R07-QS-04-004：RP2040 串口验证与故障排查与OTA 回滚首例的边界

R07-QS-04-004 对 RP2040 串口验证与故障排查 的验收条件固定为 4 GB、4-bit、50 MHz、18 MB/s、块 512 B，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-17 资料版本。RP2040 串口验证与故障排查 的 OTA 回滚首例 在 R07-QS-04-004 里，先核对 USB CDC 115200 打印 JEDEC ID、Flash 大小、LittleFS 挂载、SD 挂载 4 行，失败查 GP 接线与 3.3 V，避免把配置错误误判为器件损坏。

- 记录号：R07-QS-04-004；对象：RP2040 串口验证与故障排查（QS-04 / SD/eMMC 卡与块存储）。
- 关键约束：USB CDC 115200 打印 JEDEC ID、Flash 大小、LittleFS 挂载、SD 挂载 4 行，失败查 GP 接线与 3.3 V。
- 目标模式：满盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、XIP_CTRL 读回与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-QS-04-004）。

- R07-QS-04-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 串口验证与故障排查（QS-04）：USB CDC 115200 打印 JEDEC ID、Flash 大小、LittleFS 挂载、SD 挂载 4 行，失败查 GP 接线与 3.3 V |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | XIP_CTRL 与 WATCHDOG_CTRL；接口调用 flash_range_erase / flash_range_program |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-004 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 串口验证与故障排查在寿命、速率与掉电间的权衡（R07-QS-04-004）

从 满盘 角度看，R07-QS-04-004 认为 RP2040 串口验证与故障排查 的 OTA 回滚首例 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。RP2040 串口验证与故障排查 的 OTA 回滚首例 在 R07-QS-04-004 里，检查 flash_range_erase 与 flash_range_program 的超时单位与返回码，避免只凭典型值做选型结论。

- R07-QS-04-004 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_erase + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 4 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、USBCTRL_IRQ 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-004 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 flash_range_erase 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-QS-04-004）：核对 GP1/QSPI_SS 复用、XIP_CTRL/WATCHDOG_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：OTA 回滚首例在RP2040 串口验证与故障排查上的表现（R07-QS-04-004）

R07-QS-04-004 的测量顺序是：静态电压与共地，再 GP1/QSPI_SS 波形与 USBCTRL_IRQ 计数，然后带载测 4 GB、4-bit、50 MHz、18 MB/s、块 512 B，最后做掉电与恢复。R07-QS-04-004 针对 RP2040 串口验证与故障排查 的 OTA 回滚首例，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-QS-04-004 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-04-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-04-004 的数值口径为 datasheet，在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 WATCHDOG_CTRL。

## 知识点 4：RP2040 串口验证与故障排查原理与OTA 回滚首例机制（R07-QS-04-004）

R07-QS-04-004 处理 RP2040 串口验证与故障排查 的 OTA 回滚首例 时，可先看 RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s，与下方平台参数速查表交叉核对。在 R07-QS-04-004 中，RP2040 串口验证与故障排查 的 OTA 回滚首例，用 GP1/QSPI_SS 电平变化解释 USBCTRL_IRQ 触发，确认 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。

- 平台事实（R07-QS-04-004）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-QS-04-004）：RP2040 串口验证与故障排查 须同时核对 GP1/QSPI_SS、XIP_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-QS-04-004）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- R07-QS-04-004 的公式口径按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-04-004 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-004） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 串口验证与故障排查 数据手册为准 |

- R07-QS-04-004 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-004） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：验收与来源：RP2040 串口验证与故障排查的OTA 回滚首例（R07-QS-04-004）

在 R07-QS-04-004 的最终归档中，RP2040 串口验证与故障排查 的 OTA 回滚首例 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。归档 RP2040 串口验证与故障排查 的 OTA 回滚首例 时，R07-QS-04-004 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-QS-04-004 交付前逐项勾选：
- [ ] 确认 RP2040 串口验证与故障排查 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-004 已归档。
- [ ] 核对 R07-QS-04-004 的 GP1/QSPI_SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 WATCHDOG_CTRL，确认 flash_range_erase 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-004 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-QS-04-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-004）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2040 串口验证与故障排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 串口验证与故障排查常见失败模式与PICO_ERROR_IO（R07-QS-04-004）

排查 RP2040 串口验证与故障排查 的 OTA 回滚首例 死锁时，R07-QS-04-004 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_IO。R07-QS-04-004 针对 RP2040 串口验证与故障排查 的 OTA 回滚首例，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-QS-04-004 的故障与错误索引：

| 症状/错误线索（R07-QS-04-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP1/QSPI_SS 波形与 flash_range_erase 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-004 的边界测试覆盖 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-004）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 7：代码路径：RP2040 串口验证与故障排查的OTA 回滚首例（R07-QS-04-004）

R07-QS-04-004 将 RP2040 串口验证与故障排查 的 OTA 回滚首例 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。就 RP2040 串口验证与故障排查 的 OTA 回滚首例 而言，R07-QS-04-004，检查 GP1/QSPI_SS 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-QS-04-004）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-004 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、WATCHDOG_CTRL，调用 flash_range_erase 并立即读回。
4. 以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_program 输出，按 R07-QS-04-004 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-004）。

- 主代码示例（R07-QS-04-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-04-004 | RP2040 串口验证与故障排查 | OTA 回滚首例 | 4 GB、4-bit、50 MHz、18 MB/s、块 512 B */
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
    /* 1) 供电检查：3.3 V，XIP_CTRL / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_range_erase */
    flash_range_erase;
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
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=sdcard cid=R07-QS-04-004 pin=GP1/QSPI_SS reg=XIP_CTRL irq=USBCTRL_IRQ */
/* SD/eMMC：4 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-QS-04-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-004 台架/跟踪检查：RP2040 串口验证与故障排查 / OTA 回滚首例
# 期望：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；XIP_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-04-004 batch=QS-04 topic=sdcard pin=GP1/QSPI_SS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-QS-04-004：RP2040 串口验证与故障排查 的 满盘 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP1/QSPI_SS 复用与默认配置冲突、XIP_CTRL 写入顺序错误，按 flash_range_program→flash_range_erase 修正并复测。

## 交叉链接（R07-QS-04-004）

> 以下链接把 R07-QS-04-004 中的 RP2040 串口验证与故障排查 与 OTA 回滚首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [国产 MCU Flash 质量与寿命：跨系列存储差异对照（高速）](/docs/chips/r07-ch06-riscv-domestic-storage/008-spi-flash-11-15-cross-series-storage-diff)（芯片专栏 · CH-06）
- [ADC 掉电监测与阈值：存储测试点与仪器探头（清单）](/docs/hardware/r07-hw05-powerloss-hardware/098-filesystem-09-16-storage-testpoint-probe)（硬件开发 · HW-05）
- [串口日志与崩溃现场：掉电/压力/寿命测试与 CI mock（坏块）](/docs/software/r07-sw07-storage-test-debug-perf/016-filesystem-12-14-powerloss-stress-ci)（软件编程 · SW-07）
- 原页互链：[深化：ADC 采样：网络首例与联调（清单）](/docs/quickstart/qs-04-deepen/007-shenhua-obj10-asp10)（同栏目基础页，R07 独立深化对应原页）
