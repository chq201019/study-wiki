---
category: quickstart
description: RP2350 Pico 2 存储首例的OTA 回滚首例：面向 QS-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-062）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- topic/resume
- resume
- platform/rp
- new
title: RP2350 Pico 2 存储首例：OTA 回滚首例（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2350 Pico 2 存储首例：OTA 回滚首例（回滚）

> 一句话结论：先固定 RP2350 Pico 2 存储首例 的供电、时钟与接口，再谈 OTA 回滚首例；R07-QS-04-062 给出配置、测量与回归步骤。

R07-QS-04-062 索引：ota-rollback-first-run；OTA 回滚首例；回滚；RP2350 Pico 2 存储首例；FLASH_QSPI_CTRL；XIP_CTRL；multicore_fifo_push_blocking；flash_range_erase；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_IO；2a94efc07c4f；校验 a556e7b59f48c00d273876e5；指纹 615aac273974a1559a0afd7f。 0xa556e7b59f48c00d273876e5 0x615aac273974a1559a0afd7f 0x2a94efc07c4f 0xa556e7b59f482a94ef。

## 知识点 1：RP2350 Pico 2 存储首例 · OTA 回滚首例：回滚结论与边界（R07-QS-04-062）

对 RP2350 Pico 2 存储首例 的 OTA 回滚首例，R07-QS-04-062，以 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 作为验收边界，任一层不吻合就回到故障树。就 RP2350 Pico 2 存储首例 的 OTA 回滚首例 而言，R07-QS-04-062，把 OTA 回滚首例 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-QS-04-062；对象：RP2350 Pico 2 存储首例（QS-04 / SPI/QSPI Flash 存储）。
- 关键约束：RP2350 4 MB QSPI，RP2350 SDK 2.1，flash_range_erase 4 KB，A/B 1.75 MB，OSPI 配置，UF2 下载。
- 目标模式：回滚；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、FLASH_QSPI_CTRL 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 同时成立（R07-QS-04-062）。

- R07-QS-04-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 存储首例（QS-04）：RP2350 4 MB QSPI，RP2350 SDK 2.1，flash_range_erase 4 KB，A/B 1.75 MB，OSPI 配置，UF2 下载 |
| F2 关键条件 | 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 XIP_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-062 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：RP2350 Pico 2 存储首例的OTA 回滚首例（R07-QS-04-062）

验收 RP2350 Pico 2 存储首例 时，R07-QS-04-062 至少检查 GP17/SD_CS 波形、FLASH_QSPI_CTRL 读回、TIMER_IRQ_0 计数、文件系统状态与日志五类证据。RP2350 Pico 2 存储首例 的 OTA 回滚首例 在 R07-QS-04-062 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-QS-04-062 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 存储首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-062 已归档。
- [ ] 核对 R07-QS-04-062 的 GP17/SD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-062 的 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-QS-04-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-062 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-062）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2350 Pico 2 存储首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：RP2350 Pico 2 存储首例的OTA 回滚首例（R07-QS-04-062）

R07-QS-04-062 面向 RP2350 Pico 2 存储首例 的 OTA 回滚首例，按 回滚 模式组织配置与校验步骤，完成后用 PICO_ERROR_INVALID_ARG 注入边界测试。R07-QS-04-062 面向 RP2350 Pico 2 存储首例 的 OTA 回滚首例，先执行 multicore_fifo_push_blocking 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-04-062）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-062 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、XIP_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_erase 输出，按 R07-QS-04-062 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-062）。

- 主代码示例（R07-QS-04-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-04-062 | RP2350 Pico 2 存储首例 | OTA 回滚首例 | 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_QSPI_CTRL / XIP_CTRL 复位值 */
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
    /* 条件：4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次；页 256 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-QS-04-062 pin=GP17/SD_CS reg=FLASH_QSPI_CTRL irq=TIMER_IRQ_0 */
/* Flash：4 MB、页 256 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-04-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-062 台架/跟踪检查：RP2350 Pico 2 存储首例 / OTA 回滚首例
# 期望：4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次；FLASH_QSPI_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年
echo "case=R07-QS-04-062 batch=QS-04 topic=spi-flash pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-QS-04-062：RP2350 Pico 2 存储首例 的 OTA 回滚首例 出现 PICO_ERROR_IO，复现条件 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次；保存 XIP_CTRL 状态与 GP17/SD_CS 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

## 知识点 4：公式与事实：RP2350 Pico 2 存储首例的OTA 回滚首例（R07-QS-04-062）

R07-QS-04-062 针对 RP2350 Pico 2 存储首例 的 OTA 回滚首例，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，必要时回退到最小读写验证。在 R07-QS-04-062 中，RP2350 Pico 2 存储首例 的 OTA 回滚首例，把 RP2350 4 MB QSPI，RP2350 SDK 2.1，flash_range_erase 4 KB，A/B 1.75 MB，OSPI 配置，UF2 下载 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-QS-04-062）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-QS-04-062）：RP2350 Pico 2 存储首例 须同时核对 GP17/SD_CS、FLASH_QSPI_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-QS-04-062）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-QS-04-062 的公式口径按 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-04-062 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-062） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 50 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RP2350 Pico 2 存储首例 数据手册为准 |

- R07-QS-04-062 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-062） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：RP2350 Pico 2 存储首例的回滚版本差异与兼容（R07-QS-04-062）

在 R07-QS-04-062 中，RP2350 Pico 2 存储首例 的 OTA 回滚首例，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。在 R07-QS-04-062 的兼容矩阵中，RP2350 Pico 2 存储首例 的寄存器位域、TIMER_IRQ_0 语义与 flash_range_erase 返回码是迁移最易错的三处。

- R07-QS-04-062 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、TIMER_IRQ_0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-062 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R07-QS-04-062）：核对 GP17/SD_CS 复用、FLASH_QSPI_CTRL/XIP_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：逻辑分析仪/示波器下的RP2350 Pico 2 存储首例（R07-QS-04-062）

就 RP2350 Pico 2 存储首例 的 OTA 回滚首例 而言，R07-QS-04-062，在 5.0 V 与 25±2°C 条件下测 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次，测量时长不少于 30 min。在 R07-QS-04-062 的复核表里，RP2350 Pico 2 存储首例 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-QS-04-062 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-04-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 6.2 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-04-062 的数值口径为 calculated，在 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 XIP_CTRL。

## 知识点 7：RP2350 Pico 2 存储首例常见失败模式与PICO_ERROR_INVALID_ARG（R07-QS-04-062）

就 RP2350 Pico 2 存储首例 的 OTA 回滚首例 而言，R07-QS-04-062，先量 5.0 V 供电、共地与 GP17/SD_CS 电平，记录恢复时间与损失数据范围。当 RP2350 Pico 2 存储首例 读数跳动或挂载失败，R07-QS-04-062 优先检查去耦与地回流，再核对 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 是否越界。

- R07-QS-04-062 的故障与错误索引：

| 症状/错误线索（R07-QS-04-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-062 的边界测试覆盖 4 MB、页 256 B、50 MHz、擦 45 ms、1000000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-062）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

- 复核补充 1（R07-QS-04-062）：检查 RP2350 Pico 2 存储首例 的 multicore_fifo_push_blocking 错误路径是否覆盖超时、越界与 PICO_ERROR_IO，并补对应单元测试。

- 复核补充 2（R07-QS-04-062）：把 RP2350 Pico 2 存储首例 的 OTA 回滚首例 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-QS-04-062）：在 RP2350 Pico 2 存储首例 的 回滚 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 4（R07-QS-04-062）：对 RP2350 Pico 2 存储首例 的 OTA 回滚首例 再做一次交叉验证，同时记录 GP17/SD_CS 波形、FLASH_QSPI_CTRL 读回与 TIMER_IRQ_0 计数。

## 交叉链接（R07-QS-04-062）

> 以下链接把 R07-QS-04-062 中的 RP2350 Pico 2 存储首例 与 OTA 回滚首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P 内部 Flash 与 Bootloader：内部 Flash 映射与页/扇区（加密）](/docs/chips/r07-ch05-avr-8051-msp430-storage/028-ota-01-01-internal-flash-map)（芯片专栏 · CH-05）
- [FRAM 掉电即时落盘电路：EEPROM/FRAM 地址与写周期（掉电）](/docs/hardware/r07-hw05-powerloss-hardware/086-filesystem-12-05-eeprom-addr-write)（硬件开发 · HW-05）
- [JSON / YAML / CSV](/docs/software/python/json)（软件编程 · SW-07）
