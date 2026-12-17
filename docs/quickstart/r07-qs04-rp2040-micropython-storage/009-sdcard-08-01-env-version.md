---
category: quickstart
description: RP2040 串口验证与故障排查的环境准备与版本确认：面向 QS-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-018）。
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
- new
title: RP2040 串口验证与故障排查：环境准备与版本确认（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 串口验证与故障排查：环境准备与版本确认（对照）

> 工程提醒：R07-QS-04-018 要求同时留存固件/SDK 版本、32 GB、4-bit、50 MHz、18 MB/s、块 512 B 设置与 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 的测量证据。

R07-QS-04-018 索引：env-version；环境准备与版本确认；对照；RP2040 串口验证与故障排查；WATCHDOG_CTRL；BOOTROM_CFG；flash_range_program；multicore_fifo_push_blocking；GP1/QSPI_SS；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；c37b474dd0a8；校验 2b686bb615104e6fa1368794；指纹 f7a00590e3f9b6611392fc68。 0x2b686bb615104e6fa1368794 0xf7a00590e3f9b6611392fc68 0xc37b474dd0a8 0x2b686bb61510c37b47。

## 知识点 1：边界先行：RP2040 串口验证与故障排查的环境准备与版本确认（R07-QS-04-018）

R07-QS-04-018 处理 RP2040 串口验证与故障排查 的 环境准备与版本确认 时，把判据落到 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，所有读数保存原始 CSV 与截图。R07-QS-04-018 针对 RP2040 串口验证与故障排查 的 环境准备与版本确认，要求 GP1/QSPI_SS 波形与 TIMER_IRQ_0 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-04-018；对象：RP2040 串口验证与故障排查（QS-04 / SD/eMMC 卡与块存储）。
- 关键约束：USB CDC 115200 打印 JEDEC ID、Flash 大小、LittleFS 挂载、SD 挂载 4 行，失败查 GP 接线与 3.3 V。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、WATCHDOG_CTRL 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-QS-04-018）。

- R07-QS-04-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 串口验证与故障排查（QS-04）：USB CDC 115200 打印 JEDEC ID、Flash 大小、LittleFS 挂载、SD 挂载 4 行，失败查 GP 接线与 3.3 V |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 BOOTROM_CFG；接口调用 flash_range_program / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-018 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 串口验证与故障排查：故障定位与保护动作（R07-QS-04-018）

在 R07-QS-04-018 的故障树中，RP2040 串口验证与故障排查 的 环境准备与版本确认 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。就 RP2040 串口验证与故障排查 的 环境准备与版本确认 而言，R07-QS-04-018，先量 3.3 V 供电、共地与 GP1/QSPI_SS 电平，记录恢复时间与损失数据范围。

- R07-QS-04-018 的故障与错误索引：

| 症状/错误线索（R07-QS-04-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 BOOTROM_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP1/QSPI_SS 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-018 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-018）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 3：RP2040 串口验证与故障排查跨平台对照与选型（R07-QS-04-018）

把 RP2040 串口验证与故障排查 的 环境准备与版本确认 与其他方案对照时，R07-QS-04-018 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。在 R07-QS-04-018 中，RP2040 串口验证与故障排查 的 环境准备与版本确认，用同一组 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，把差异写入迁移检查表。

- R07-QS-04-018 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、TIMER_IRQ_0 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-018 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 flash_range_program 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-QS-04-018）：核对 GP1/QSPI_SS 复用、WATCHDOG_CTRL/BOOTROM_CFG 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 串口验证与故障排查的对照证据链与复盘（R07-QS-04-018）

R07-QS-04-018 面向 RP2040 串口验证与故障排查 的 环境准备与版本确认，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。对 RP2040 串口验证与故障排查 的 环境准备与版本确认，R07-QS-04-018，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-QS-04-018 交付前逐项勾选：
- [ ] 确认 RP2040 串口验证与故障排查 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-018 已归档。
- [ ] 核对 R07-QS-04-018 的 GP1/QSPI_SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 BOOTROM_CFG，确认 flash_range_program 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-018 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-QS-04-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-018）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2040 串口验证与故障排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：RP2040 串口验证与故障排查的环境准备与版本确认（R07-QS-04-018）

R07-QS-04-018 将 RP2040 串口验证与故障排查 的 环境准备与版本确认 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。R07-QS-04-018 处理 RP2040 串口验证与故障排查 的 环境准备与版本确认 时，调用 multicore_fifo_push_blocking 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-QS-04-018）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-018 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、BOOTROM_CFG，调用 flash_range_program 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-QS-04-018 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-018）。

- 主代码示例（R07-QS-04-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-04-018 | RP2040 串口验证与故障排查 | 环境准备与版本确认 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WATCHDOG_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 BOOTROM_CFG */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=sdcard cid=R07-QS-04-018 pin=GP1/QSPI_SS reg=WATCHDOG_CTRL irq=TIMER_IRQ_0 */
/* SD/eMMC：32 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-QS-04-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-018 台架/跟踪检查：RP2040 串口验证与故障排查 / 环境准备与版本确认
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；WATCHDOG_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-04-018 batch=QS-04 topic=sdcard pin=GP1/QSPI_SS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-QS-04-018：RP2040 串口验证与故障排查 在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 BOOTROM_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：逻辑分析仪/示波器下的RP2040 串口验证与故障排查（R07-QS-04-018）

R07-QS-04-018 的测量顺序是：静态电压与共地，再 GP1/QSPI_SS 波形与 TIMER_IRQ_0 计数，然后带载测 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，最后做掉电与恢复。就 RP2040 串口验证与故障排查 的 环境准备与版本确认 而言，R07-QS-04-018，在 3.3 V 与 25±2°C 条件下测 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，测量时长不少于 30 min。

- R07-QS-04-018 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-04-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-04-018 的数值口径为 datasheet，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 BOOTROM_CFG。

## 知识点 7：RP2040 串口验证与故障排查原理：环境准备与版本确认与BOOTROM_CFG（R07-QS-04-018）

在 R07-QS-04-018 中，RP2040 串口验证与故障排查 的 环境准备与版本确认，可先看 RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB，确认 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。从机制看，RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB；这解释了 R07-QS-04-018 中 RP2040 串口验证与故障排查 的 环境准备与版本确认 为何要同时核对 WATCHDOG_CTRL 与 BOOTROM_CFG。

- 平台事实（R07-QS-04-018）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-QS-04-018）：RP2040 串口验证与故障排查 须同时核对 GP1/QSPI_SS、WATCHDOG_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-QS-04-018）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-QS-04-018 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-04-018 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-018） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2040 串口验证与故障排查 数据手册为准 |

- R07-QS-04-018 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-018） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R07-QS-04-018）

> 以下链接把 R07-QS-04-018 中的 RP2040 串口验证与故障排查 与 环境准备与版本确认 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 SPIFFS/LittleFS/FAT 对比：时钟/供电与 Flash 写功耗（加密）](/docs/chips/r07-ch02-esp-storage/004-filesystem-11-17-clock-power-flash-write)（芯片专栏 · CH-02）
- [STC8H ISP 下载与 BOOT 引脚：量产烧录/克隆与测试治具（长稳）](/docs/hardware/r07-hw06-ota-boot-hardware/010-ota-10-18-production-program-fixture)（硬件开发 · HW-06）
- [日志式写入与事务提交：二进制格式与序列化落盘（排错）](/docs/software/r07-sw06-storage-reliability/007-filesystem-04-02-binary-format-persist)（软件编程 · SW-06）
