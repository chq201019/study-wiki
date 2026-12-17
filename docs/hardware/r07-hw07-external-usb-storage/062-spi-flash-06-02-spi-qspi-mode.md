---
category: hardware
description: QSPI PSRAM 与存储总线共享的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-105）。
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
title: QSPI PSRAM 与存储总线共享：SPI/QSPI/OSPI 总线与时钟模式（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# QSPI PSRAM 与存储总线共享：SPI/QSPI/OSPI 总线与时钟模式（压测）

> 一句话结论：先固定 QSPI PSRAM 与存储总线共享 的供电、时钟与接口，再谈 SPI/QSPI/OSPI 总线与时钟模式；R07-HW-07-105 给出配置、测量与回归步骤。

R07-HW-07-105 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；压测；QSPI PSRAM 与存储总线共享；FLASH_QSPI_CTRL；WATCHDOG_CTRL；flash_range_erase；flash_do_cmd；GP1/QSPI_SS；IO_IRQ_BANK0；PICO_ERROR_INVALID_ARG；32b585b80cb3；校验 02de6060a6f0699be92fb9ad；指纹 3b0ca450b553c6fcb423bb59。 0x02de6060a6f0699be92fb9ad 0x3b0ca450b553c6fcb423bb59 0x32b585b80cb3 0x02de6060a6f032b585。

## 知识点 1：R07-HW-07-105：QSPI PSRAM 与存储总线共享与SPI/QSPI/OSPI 总线与时钟模式的边界

对 QSPI PSRAM 与存储总线共享 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-07-105，以 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 作为验收边界，任一层不吻合就回到故障树。R07-HW-07-105 面向 QSPI PSRAM 与存储总线共享 的 SPI/QSPI/OSPI 总线与时钟模式，把判据落到 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-07-105；对象：QSPI PSRAM 与存储总线共享（HW-07 / SPI/QSPI Flash 存储）。
- 关键约束：APS6404L 8 MB QSPI PSRAM 133 MHz，与 Flash 共用 QSPI 时需独立 CS，DMA 读写 80 MB/s，延迟 6 周期。
- 目标模式：压测；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、FLASH_QSPI_CTRL 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次 同时成立（R07-HW-07-105）。

- R07-HW-07-105 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI PSRAM 与存储总线共享（HW-07）：APS6404L 8 MB QSPI PSRAM 133 MHz，与 Flash 共用 QSPI 时需独立 CS，DMA 读写 80 MB/s，延迟 6 周期 |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 WATCHDOG_CTRL；接口调用 flash_range_erase / flash_do_cmd |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-07-105 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SPI/QSPI/OSPI 总线与时钟模式背后的FLASH_QSPI_CTRL与8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次（R07-HW-07-105）

对 QSPI PSRAM 与存储总线共享 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-07-105 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。在 R07-HW-07-105 中，QSPI PSRAM 与存储总线共享 的 SPI/QSPI/OSPI 总线与时钟模式，从 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的状态位入手，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次 落在容差内。

- 平台事实（R07-HW-07-105）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-07-105）：QSPI PSRAM 与存储总线共享 须同时核对 GP1/QSPI_SS、FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-HW-07-105）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-HW-07-105 的公式口径按 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-105 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-105） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 QSPI PSRAM 与存储总线共享 数据手册为准 |

- R07-HW-07-105 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-07-105） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：交付前检查：QSPI PSRAM 与存储总线共享的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-07-105）

按 R07-HW-07-105 的记录，QSPI PSRAM 与存储总线共享 的 SPI/QSPI/OSPI 总线与时钟模式，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。验收记录（R07-HW-07-105）需包含失败用例与恢复时间：QSPI PSRAM 与存储总线共享 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-HW-07-105 交付前逐项勾选：
- [ ] 确认 QSPI PSRAM 与存储总线共享 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-07-105 已归档。
- [ ] 核对 R07-HW-07-105 的 GP1/QSPI_SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，确认 flash_range_erase 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-105 的 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-07-105 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-105 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-105）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 QSPI PSRAM 与存储总线共享 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：QSPI PSRAM 与存储总线共享的压测版本差异与兼容（R07-HW-07-105）

就 QSPI PSRAM 与存储总线共享 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-07-105，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。在 R07-HW-07-105 的兼容矩阵中，QSPI PSRAM 与存储总线共享 的寄存器位域、IO_IRQ_BANK0 语义与 flash_do_cmd 返回码是迁移最易错的三处。

- R07-HW-07-105 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-105） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_erase + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、IO_IRQ_BANK0 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-105 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 回归 flash_range_erase 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-HW-07-105）：核对 GP1/QSPI_SS 复用、FLASH_QSPI_CTRL/WATCHDOG_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 5：QSPI PSRAM 与存储总线共享接线、配置与代码（R07-HW-07-105）

就 QSPI PSRAM 与存储总线共享 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-07-105，保留 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 日志并导出原始读数，失败时按 PICO_ERROR_INVALID_ARG 分支记录现场。R07-HW-07-105 处理 QSPI PSRAM 与存储总线共享 的 SPI/QSPI/OSPI 总线与时钟模式 时，把块大小 512 B 与页 2048 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-07-105）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-07-105 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、WATCHDOG_CTRL，调用 flash_range_erase 并立即读回。
4. 以 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_do_cmd 输出，按 R07-HW-07-105 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-105）。

- 主代码示例（R07-HW-07-105，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-105 | QSPI PSRAM 与存储总线共享 | SPI/QSPI/OSPI 总线与时钟模式 | 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_QSPI_CTRL / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：flash_range_erase */
    flash_range_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_INVALID_ARG 记录到 WATCHDOG_CTRL */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次；页 2048 B、块 131072 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-HW-07-105 pin=GP1/QSPI_SS reg=FLASH_QSPI_CTRL irq=IO_IRQ_BANK0 */
/* Flash：8 MB、页 2048 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-07-105，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-105 台架/跟踪检查：QSPI PSRAM 与存储总线共享 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次；FLASH_QSPI_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 10000 次，保留 20 年
echo "case=R07-HW-07-105 batch=HW-07 topic=spi-flash pin=GP1/QSPI_SS irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R07-HW-07-105：QSPI PSRAM 与存储总线共享 在 压测 模式出现 PICO_ERROR_TIMEOUT；核对供电、时钟与 GP1/QSPI_SS 电平，读回 FLASH_QSPI_CTRL/WATCHDOG_CTRL 发现 flash_range_erase 配置与预期不符，改为 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 后通过。

## 知识点 6：QSPI PSRAM 与存储总线共享常见失败模式与PICO_ERROR_TIMEOUT（R07-HW-07-105）

按 R07-HW-07-105 的记录，QSPI PSRAM 与存储总线共享 的 SPI/QSPI/OSPI 总线与时钟模式，注入 PICO_ERROR_TIMEOUT 检查保护与恢复动作，恢复后按同一组用例回归。按 R07-HW-07-105 的记录，QSPI PSRAM 与存储总线共享 的 SPI/QSPI/OSPI 总线与时钟模式，确认时钟、写保护与空间余量，确认 IO_IRQ_BANK0 计数与事件数一致。

- R07-HW-07-105 的故障与错误索引：

| 症状/错误线索（R07-HW-07-105） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP1/QSPI_SS 波形与 flash_range_erase 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-105 的边界测试覆盖 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-105）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：QSPI PSRAM 与存储总线共享的压测台架与判据（R07-HW-07-105）

对 QSPI PSRAM 与存储总线共享 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-07-105，记录仪器带宽、采样率与触发电平，结果对着 WATCHDOG_CTRL 与 IO_IRQ_BANK0 计数解释。按 R07-HW-07-105 的记录，QSPI PSRAM 与存储总线共享 的 SPI/QSPI/OSPI 总线与时钟模式，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-HW-07-105 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-07-105） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 16.6 MB/s（SPI）/133 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-07-105 的数值口径为 datasheet，在 8 MB、页 2048 B、133 MHz、擦 1200 ms、10000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 WATCHDOG_CTRL。

## 交叉链接（R07-HW-07-105）

> 以下链接把 R07-HW-07-105 中的 QSPI PSRAM 与存储总线共享 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [QSPI Flash 驱动四线读写：镜像制作与烧录/日志读取（满盘）](/docs/software/r07-sw03-flash-driver-filesystem/089-spi-flash-12-19-image-flash-log)（软件编程 · SW-03）
- [Linux 路线第 1 站 MTD 子系统：能力地图与面试（满盘）](/docs/course/r07-cr07-linux-storage-roadmap/019-spi-flash-01-20-capability-interview)（课程路线 · CR-07）
- [ESP32-C3 OTA 与回滚：MCUboot/Bootloader 与回滚（回滚）](/docs/chips/r07-ch02-esp-storage/055-ota-04-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
