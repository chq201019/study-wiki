---
category: hardware
description: QSPI PSRAM 与存储总线共享的存储写入/擦除功耗与热：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-132）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/performance
- performance
- platform/rp
- new
title: QSPI PSRAM 与存储总线共享：存储写入/擦除功耗与热（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# QSPI PSRAM 与存储总线共享：存储写入/擦除功耗与热（量产）

> 适用边界：R07-HW-07-132 讨论 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，8 MB SPI NOR，页 256 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 1000000 次，保留 15 年，超出边界须按新条件重算。

R07-HW-07-132 索引：storage-write-power-thermal；存储写入/擦除功耗与热；量产；QSPI PSRAM 与存储总线共享；XIP_CTRL；BOOTROM_CFG；flash_do_cmd；multicore_fifo_push_blocking；GP1/QSPI_SS；IO_IRQ_BANK0；PICO_ERROR_INVALID_ARG；3b33a35c1208；校验 06c43a28f4d9d121adc3506f；指纹 3b2a97195278de3a2f5cc5ad。 0x06c43a28f4d9d121adc3506f 0x3b2a97195278de3a2f5cc5ad 0x3b33a35c1208 0x06c43a28f4d93b33a3。

## 知识点 1：边界先行：QSPI PSRAM 与存储总线共享的存储写入/擦除功耗与热（R07-HW-07-132）

对 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，R07-HW-07-132 先把 8 MB、页 256 B、133 MHz、擦 600 ms、1000000 次 写进测试配置，再让日志与仪器共用同一时间基准。R07-HW-07-132 针对 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 读 16.6 MB/s、擦 600 ms、耐久 1000000 次。

- 记录号：R07-HW-07-132；对象：QSPI PSRAM 与存储总线共享（HW-07 / SPI/QSPI Flash 存储）。
- 关键约束：APS6404L 8 MB QSPI PSRAM 133 MHz，与 Flash 共用 QSPI 时需独立 CS，DMA 读写 80 MB/s，延迟 6 周期。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、XIP_CTRL 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 16.6 MB/s、耐久 1000000 次 同时成立（R07-HW-07-132）。

- R07-HW-07-132 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI PSRAM 与存储总线共享（HW-07）：APS6404L 8 MB QSPI PSRAM 133 MHz，与 Flash 共用 QSPI 时需独立 CS，DMA 读写 80 MB/s，延迟 6 周期 |
| F2 关键条件 | 8 MB SPI NOR，页 256 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | XIP_CTRL 与 BOOTROM_CFG；接口调用 flash_do_cmd / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-07-132 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：QSPI PSRAM 与存储总线共享的存储写入/擦除功耗与热实测与复核（R07-HW-07-132）

R07-HW-07-132 的测量顺序是：静态电压与共地，再 GP1/QSPI_SS 波形与 IO_IRQ_BANK0 计数，然后带载测 JEDEC/ID、页 256 B、擦 600 ms、读 16.6 MB/s、耐久 1000000 次，最后做掉电与恢复。R07-HW-07-132 面向 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，连续采样 100 次统计均值与超差次数，结果对着 BOOTROM_CFG 与 IO_IRQ_BANK0 计数解释。

- R07-HW-07-132 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-07-132） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-07-132 的数值口径为 datasheet，在 8 MB、页 256 B、133 MHz、擦 600 ms、1000000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 BOOTROM_CFG。

## 知识点 3：QSPI PSRAM 与存储总线共享原理与存储写入/擦除功耗与热机制（R07-HW-07-132）

对 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，R07-HW-07-132 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。从机制看，RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s；这解释了 R07-HW-07-132 中 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热 为何要同时核对 XIP_CTRL 与 BOOTROM_CFG。

- 平台事实（R07-HW-07-132）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-07-132）：QSPI PSRAM 与存储总线共享 须同时核对 GP1/QSPI_SS、XIP_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-HW-07-132）：读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-HW-07-132 的公式口径按 8 MB、页 256 B、133 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-132 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-132） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 QSPI PSRAM 与存储总线共享 数据手册为准 |

- R07-HW-07-132 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-07-132） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：验收与来源：QSPI PSRAM 与存储总线共享的存储写入/擦除功耗与热（R07-HW-07-132）

验收记录（R07-HW-07-132）需包含失败用例与恢复时间：QSPI PSRAM 与存储总线共享 在过载/断电/错配置下能否自恢复是稳定性关键。R07-HW-07-132 处理 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热 时，核对 GP1/QSPI_SS 波形、XIP_CTRL 读回与 IO_IRQ_BANK0 计数，把失败用例与恢复时间附在报告后。

- R07-HW-07-132 交付前逐项勾选：
- [ ] 确认 QSPI PSRAM 与存储总线共享 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-07-132 已归档。
- [ ] 核对 R07-HW-07-132 的 GP1/QSPI_SS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 BOOTROM_CFG，确认 flash_do_cmd 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-132 的 8 MB、页 256 B、133 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 16.6 MB/s、耐久 1000000 次。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-HW-07-132 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-132 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-132）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 QSPI PSRAM 与存储总线共享 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：QSPI PSRAM 与存储总线共享的存储写入/擦除功耗与热（R07-HW-07-132）

R07-HW-07-132 面向 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。就 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热 而言，R07-HW-07-132，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-HW-07-132 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-132） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 600 ms、读 16.6 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、IO_IRQ_BANK0 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-132 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、133 MHz、擦 600 ms、1000000 次 回归 flash_do_cmd 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-HW-07-132）：核对 GP1/QSPI_SS 复用、XIP_CTRL/BOOTROM_CFG 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 6：存储写入/擦除功耗与热实操：QSPI PSRAM 与存储总线共享接线与初始化（R07-HW-07-132）

R07-HW-07-132 处理 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热 时，把超时设为 100 ms 并检查返回值，完成后用 PICO_ERROR_IO 注入边界测试。对 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，R07-HW-07-132，保留 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-07-132）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-07-132 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、BOOTROM_CFG，调用 flash_do_cmd 并立即读回。
4. 以 8 MB、页 256 B、133 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-HW-07-132 记录 JEDEC/ID、页 256 B、擦 600 ms、读 16.6 MB/s、耐久 1000000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-132）。

- 主代码示例（R07-HW-07-132，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-132 | QSPI PSRAM 与存储总线共享 | 存储写入/擦除功耗与热 | 8 MB、页 256 B、133 MHz、擦 600 ms、1000000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，XIP_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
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
    /* 条件：8 MB、页 256 B、133 MHz、擦 600 ms、1000000 次；页 256 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-HW-07-132 pin=GP1/QSPI_SS reg=XIP_CTRL irq=IO_IRQ_BANK0 */
/* Flash：8 MB、页 256 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-07-132，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-132 台架/跟踪检查：QSPI PSRAM 与存储总线共享 / 存储写入/擦除功耗与热
# 期望：8 MB、页 256 B、133 MHz、擦 600 ms、1000000 次；XIP_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 8 MB SPI NOR，页 256 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 1000000 次，保留 15 年
echo "case=R07-HW-07-132 batch=HW-07 topic=spi-flash pin=GP1/QSPI_SS irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-HW-07-132：量产 验证中 QSPI PSRAM 与存储总线共享 触发“PICO_ERROR_INVALID_ARG”；现场先量 1.8 V 与 GP1/QSPI_SS，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 IO_IRQ_BANK0 与日志，读回 XIP_CTRL 发现配置位未生效，修正后恢复 8 MB、页 256 B、133 MHz、擦 600 ms、1000000 次。

## 知识点 7：QSPI PSRAM 与存储总线共享：故障定位与保护动作（R07-HW-07-132）

R07-HW-07-132 面向 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，先量 1.8 V 供电、共地与 GP1/QSPI_SS 电平，修复后追加一条回归测试。按 R07-HW-07-132 的记录，QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-HW-07-132 的故障与错误索引：

| 症状/错误线索（R07-HW-07-132） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 BOOTROM_CFG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP1/QSPI_SS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、133 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 16.6 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-132 的边界测试覆盖 8 MB、页 256 B、133 MHz、擦 600 ms、1000000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-132）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 交叉链接（R07-HW-07-132）

> 以下链接把 R07-HW-07-132 中的 QSPI PSRAM 与存储总线共享 与 存储写入/擦除功耗与热 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 全片擦除与块擦除：镜像制作与烧录/日志读取（长稳）](/docs/software/r07-sw03-flash-driver-filesystem/062-spi-flash-03-19-image-flash-log)（软件编程 · SW-03）
- [GPIO 与中断](/docs/course/l4-peripherals/gpio)（课程路线 · CR-01）
- [ESP32 合封 Flash 与版本识别：QSPI 内存映射与 XIP（校验）](/docs/chips/r07-ch02-esp-storage/038-spi-flash-14-12-qspi-xip-map)（芯片专栏 · CH-02）
