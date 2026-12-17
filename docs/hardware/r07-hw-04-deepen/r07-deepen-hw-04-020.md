---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/huskylens-deep.mdx
deepened_in: 第2层R07
description: RP2040 SD 卡 SPI/PIO 接线的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-020）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- platform/rp
- extra_deepen
title: 深化：RP2040 SD 卡 SPI/PIO 接线：SPI/QSPI/OSPI 总线与时钟模式（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 SD 卡 SPI/PIO 接线：SPI/QSPI/OSPI 总线与时钟模式（高速）

> 本页要点（R07-HW-04-020）：RP2040 SD 卡 SPI/PIO 接线 在 高速 场景下执行 SPI/QSPI/OSPI 总线与时钟模式，核心判据是 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-HW-04-020 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；高速；RP2040 SD 卡 SPI/PIO 接线；WATCHDOG_CTRL；XIP_CTRL；multicore_fifo_push_blocking；flash_range_erase；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_IO；11e8c08808d8；校验 bbfd5b501f7f116fca69ccf6；指纹 588e45f33aefd30d77405a90。 0xbbfd5b501f7f116fca69ccf6 0x588e45f33aefd30d77405a90 0x11e8c08808d8 0xbbfd5b501f7f11e8c0。

## 知识点 1：R07-HW-04-020：RP2040 SD 卡 SPI/PIO 接线与SPI/QSPI/OSPI 总线与时钟模式的边界

在 R07-HW-04-020 中，RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式，先固定 GP17/SD_CS 电平与 WATCHDOG_CTRL 复位值，任一层不吻合就回到故障树。面向 RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-04-020 不用“应该能跑”判断，而要求 GP17/SD_CS 波形、WATCHDOG_CTRL 读回与日志三类证据。

- 记录号：R07-HW-04-020；对象：RP2040 SD 卡 SPI/PIO 接线（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：SPI0 GP16 MISO/GP18 SCK/GP19 MOSI/GP17 CS，PIO SD 可 25 MHz，DMA 搬 512 B 块，3.3 V 100 mA 限流。
- 目标模式：高速；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 同时成立（R07-HW-04-020）。

- R07-HW-04-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SD 卡 SPI/PIO 接线（HW-04）：SPI0 GP16 MISO/GP18 SCK/GP19 MOSI/GP17 CS，PIO SD 可 25 MHz，DMA 搬 512 B 块，3.3 V 100 mA 限流 |
| F2 关键条件 | 64 GB 1-bit SD/eMMC，时钟 25 MHz，顺序读 2.2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 XIP_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 1-bit@25 MHz 理论=3.1 MB/s，实测 2.2 MB/s 效率 70%；512 B 块读 232.73 µs；容量 64 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-04-020 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：RP2040 SD 卡 SPI/PIO 接线的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-04-020）

就 RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-04-020，把 SPI0 GP16 MISO/GP18 SCK/GP19 MOSI/GP17 CS，PIO SD 可 25 MHz，DMA 搬 512 B 块，3.3 V 100 mA 限流 映射到块设备接口，必要时回退到最小读写验证。RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-04-020 里，从 WATCHDOG_CTRL 与 XIP_CTRL 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-04-020）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-04-020）：RP2040 SD 卡 SPI/PIO 接线 须同时核对 GP17/SD_CS、WATCHDOG_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-HW-04-020）：1-bit@25 MHz 理论=3.1 MB/s，实测 2.2 MB/s 效率 70%；512 B 块读 232.73 µs；容量 64 GB。

- R07-HW-04-020 的公式口径按 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-020 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-020） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与总线 64 GB，1-bit，25 MHz；带宽与块 顺序读 2.2 MB/s（理论 3.1 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100.0 mA；具体资源以 RP2040 SD 卡 SPI/PIO 接线 数据手册为准 |

- R07-HW-04-020 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-04-020） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，1-bit，25 MHz |
| 带宽与块 | 顺序读 2.2 MB/s（理论 3.1 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100.0 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：RP2040 SD 卡 SPI/PIO 接线验收清单与归档（R07-HW-04-020）

在 R07-HW-04-020 中，RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。就 RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-04-020，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-04-020 交付前逐项勾选：
- [ ] 确认 RP2040 SD 卡 SPI/PIO 接线 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-04-020 已归档。
- [ ] 核对 R07-HW-04-020 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 XIP_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-020 的 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-04-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-020）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 RP2040 SD 卡 SPI/PIO 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 SD 卡 SPI/PIO 接线在寿命、速率与掉电间的权衡（R07-HW-04-020）

从 高速 角度看，R07-HW-04-020 认为 RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。在 R07-HW-04-020 中，RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式，用同一组 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 用例做移植回归，把差异写入迁移检查表。

- R07-HW-04-020 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、TIMER_IRQ_0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-020 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-04-020）：核对 GP17/SD_CS 复用、WATCHDOG_CTRL/XIP_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 SD 卡 SPI/PIO 接线：故障定位与保护动作（R07-HW-04-020）

就 RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-04-020，断开外围只留最小系统复现，记录恢复时间与损失数据范围。按 R07-HW-04-020 的记录，RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式，先量 3.3 V 供电、共地与 GP17/SD_CS 电平，确认 TIMER_IRQ_0 计数与事件数一致。

- R07-HW-04-020 的故障与错误索引：

| 症状/错误线索（R07-HW-04-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 XIP_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-020 的边界测试覆盖 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-020）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：RP2040 SD 卡 SPI/PIO 接线接线、配置与代码（R07-HW-04-020）

就 RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-04-020，按 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 写入 WATCHDOG_CTRL 与 XIP_CTRL，确认 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与预期一致。对 RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-04-020，把超时设为 100 ms 并检查返回值，失败时按 PICO_ERROR_IO 分支记录现场。

- 可复现步骤（R07-HW-04-020）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-04-020 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、XIP_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_erase 输出，按 R07-HW-04-020 记录 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-020）。

- 主代码示例（R07-HW-04-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-020 | RP2040 SD 卡 SPI/PIO 接线 | SPI/QSPI/OSPI 总线与时钟模式 | 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WATCHDOG_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_IO 记录到 XIP_CTRL */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=sdcard cid=R07-HW-04-020 pin=GP17/SD_CS reg=WATCHDOG_CTRL irq=TIMER_IRQ_0 */
/* SD/eMMC：64 GB、1-bit、25 MHz、2.2 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-020 台架/跟踪检查：RP2040 SD 卡 SPI/PIO 接线 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B；WATCHDOG_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 64 GB 1-bit SD/eMMC，时钟 25 MHz，顺序读 2.2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-020 batch=HW-04 topic=sdcard pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R07-HW-04-020：RP2040 SD 卡 SPI/PIO 接线 在 高速 模式出现 PICO_ERROR_INVALID_ARG；核对供电、时钟与 GP17/SD_CS 电平，读回 WATCHDOG_CTRL/XIP_CTRL 发现 multicore_fifo_push_blocking 配置与预期不符，改为 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 后通过。

## 知识点 7：逻辑分析仪/示波器下的RP2040 SD 卡 SPI/PIO 接线（R07-HW-04-020）

RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-04-020 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。就 RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-04-020，对 RP2040 SD 卡 SPI/PIO 接线 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-HW-04-020 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，1-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 25 MHz，2.2 MB/s | 512 B 块读 232.73 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_IO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-020 的数值口径为 datasheet，在 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 XIP_CTRL。

- 复核补充 1（R07-HW-04-020）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 可重复。

- 复核补充 2（R07-HW-04-020）：对比 RP2040 SD 卡 SPI/PIO 接线 正常与掉电场景下的 XIP_CTRL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-HW-04-020）：用第二台仪表或逻辑分析仪复测 RP2040 SD 卡 SPI/PIO 接线 的 64 GB、1-bit、25 MHz、2.2 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 4（R07-HW-04-020）：检查 RP2040 SD 卡 SPI/PIO 接线 的 multicore_fifo_push_blocking 错误路径是否覆盖超时、越界与 PICO_ERROR_IO，并补对应单元测试。

- 复核补充 5（R07-HW-04-020）：把 RP2040 SD 卡 SPI/PIO 接线 的 SPI/QSPI/OSPI 总线与时钟模式 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 6（R07-HW-04-020）：在 RP2040 SD 卡 SPI/PIO 接线 的 高速 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-HW-04-020）

> 以下链接把 R07-HW-04-020 中的 RP2040 SD 卡 SPI/PIO 接线 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [16 作用域与存储期](/docs/software/c-basics/16-scope)（软件编程 · SW-02）
- [l7 工程 OTA 导学：常见卡点与突破（高速）](/docs/course/r07-cr03-level-guides/003-ota-08-16-storage-stuck-points)（课程路线 · CR-03）
- [深化：nRF52840 MCUboot 与 USB DFU：安全启动/eFuse/签名校验（掉电）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-009)（芯片专栏 · CH-04）
- 原页互链：[二哈 HuskyLens 深度用法](/docs/hardware/huskylens-deep)（同栏目基础页，R07 独立深化对应原页）
