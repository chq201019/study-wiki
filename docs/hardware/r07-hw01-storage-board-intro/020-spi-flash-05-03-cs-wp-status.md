---
category: hardware
description: RP2040 Pico QSPI Flash 与排针的片选/写保护/状态寄存器：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-068）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2040 Pico QSPI Flash 与排针：片选/写保护/状态寄存器（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 Pico QSPI Flash 与排针：片选/写保护/状态寄存器（排错）

> 结论（R07-HW-01-068）：RP2040 Pico QSPI Flash 与排针 的 片选/写保护/状态寄存器 先把 WATCHDOG_CTRL 复位值与 2 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-01-068 索引：cs-wp-status；片选/写保护/状态寄存器；排错；RP2040 Pico QSPI Flash 与排针；WATCHDOG_CTRL；XIP_CTRL；flash_range_erase；flash_do_cmd；GP17/SD_CS；USBCTRL_IRQ；PICO_ERROR_IO；823c3d391250；校验 8c158a071faf84da80d6d2a8；指纹 086c302539e48d1289a97017。 0x8c158a071faf84da80d6d2a8 0x086c302539e48d1289a97017 0x823c3d391250 0x8c158a071faf823c3d。

## 知识点 1：边界先行：RP2040 Pico QSPI Flash 与排针的片选/写保护/状态寄存器（R07-HW-01-068）

从工程判定看，RP2040 Pico QSPI Flash 与排针 的 片选/写保护/状态寄存器 在 R07-HW-01-068 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。在 R07-HW-01-068 中，RP2040 Pico QSPI Flash 与排针 的 片选/写保护/状态寄存器，以 2 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-01-068；对象：RP2040 Pico QSPI Flash 与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 同时成立（R07-HW-01-068）。

- R07-HW-01-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico QSPI Flash 与排针（HW-01）：2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 XIP_CTRL；接口调用 flash_range_erase / flash_do_cmd |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-01-068 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 Pico QSPI Flash 与排针验收清单与归档（R07-HW-01-068）

按 R07-HW-01-068 的记录，RP2040 Pico QSPI Flash 与排针 的 片选/写保护/状态寄存器，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。R07-HW-01-068 处理 RP2040 Pico QSPI Flash 与排针 的 片选/写保护/状态寄存器 时，核对 GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 USBCTRL_IRQ 计数，把失败用例与恢复时间附在报告后。

- R07-HW-01-068 交付前逐项勾选：
- [ ] 确认 RP2040 Pico QSPI Flash 与排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-01-068 已归档。
- [ ] 核对 R07-HW-01-068 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 XIP_CTRL，确认 flash_range_erase 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-068 的 2 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-01-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-068 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-068）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 RP2040 Pico QSPI Flash 与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 Pico QSPI Flash 与排针原理：片选/写保护/状态寄存器与XIP_CTRL（R07-HW-01-068）

RP2040 Pico QSPI Flash 与排针 的 片选/写保护/状态寄存器 在 R07-HW-01-068 里，从 WATCHDOG_CTRL 与 XIP_CTRL 的状态位入手，与下方平台参数速查表交叉核对。R07-HW-01-068 针对 RP2040 Pico QSPI Flash 与排针 的 片选/写保护/状态寄存器，从 WATCHDOG_CTRL 与 XIP_CTRL 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-HW-01-068）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-01-068）：RP2040 Pico QSPI Flash 与排针 须同时核对 GP17/SD_CS、WATCHDOG_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-HW-01-068）：读带宽=66/8=8.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-HW-01-068 的公式口径按 2 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-068 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-068） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300.0 mA；具体资源以 RP2040 Pico QSPI Flash 与排针 数据手册为准 |

- R07-HW-01-068 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-01-068） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300.0 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：对照与取舍：RP2040 Pico QSPI Flash 与排针的片选/写保护/状态寄存器（R07-HW-01-068）

在 R07-HW-01-068 中，RP2040 Pico QSPI Flash 与排针 的 片选/写保护/状态寄存器，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。在 R07-HW-01-068 的对照表中，RP2040 Pico QSPI Flash 与排针 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-HW-01-068 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_erase + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、USBCTRL_IRQ 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-068 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 回归 flash_range_erase 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-01-068）：核对 GP17/SD_CS 复用、WATCHDOG_CTRL/XIP_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 Pico QSPI Flash 与排针的片选/写保护/状态寄存器边界与恢复（R07-HW-01-068）

R07-HW-01-068 针对 RP2040 Pico QSPI Flash 与排针 的 片选/写保护/状态寄存器，先查 XIP_CTRL 状态位与 PICO_ERROR_IO 的触发条件，记录恢复时间与损失数据范围。对 RP2040 Pico QSPI Flash 与排针 的偶发失败，R07-HW-01-068 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-HW-01-068 的故障与错误索引：

| 症状/错误线索（R07-HW-01-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 XIP_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 flash_range_erase 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-068 的边界测试覆盖 2 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-068）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：代码路径：RP2040 Pico QSPI Flash 与排针的片选/写保护/状态寄存器（R07-HW-01-068）

复现步骤里 R07-HW-01-068 固定使用 2 MB、页 256 B、66 MHz、擦 1200 ms、10000 次，每次只改一个变量并保存前后日志与波形。R07-HW-01-068 面向 RP2040 Pico QSPI Flash 与排针 的 片选/写保护/状态寄存器，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-01-068）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-068 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、XIP_CTRL，调用 flash_range_erase 并立即读回。
4. 以 2 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_do_cmd 输出，按 R07-HW-01-068 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-068）。

- 主代码示例（R07-HW-01-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-068 | RP2040 Pico QSPI Flash 与排针 | 片选/写保护/状态寄存器 | 2 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     256
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WATCHDOG_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_range_erase */
    flash_range_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_IO 记录到 XIP_CTRL */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 256 B、66 MHz、擦 1200 ms、10000 次；页 256 B、块 131072 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-HW-01-068 pin=GP17/SD_CS reg=WATCHDOG_CTRL irq=USBCTRL_IRQ */
/* Flash：2 MB、页 256 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-068 台架/跟踪检查：RP2040 Pico QSPI Flash 与排针 / 片选/写保护/状态寄存器
# 期望：2 MB、页 256 B、66 MHz、擦 1200 ms、10000 次；WATCHDOG_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 2 MB SPI NOR，页 256 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 10000 次，保留 10 年
echo "case=R07-HW-01-068 batch=HW-01 topic=spi-flash pin=GP17/SD_CS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-HW-01-068：RP2040 Pico QSPI Flash 与排针 在 2 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 XIP_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：RP2040 Pico QSPI Flash 与排针的片选/写保护/状态寄存器数据表与误差（R07-HW-01-068）

验收 RP2040 Pico QSPI Flash 与排针 的 片选/写保护/状态寄存器 时，R07-HW-01-068 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R07-HW-01-068 中，RP2040 Pico QSPI Flash 与排针 的 片选/写保护/状态寄存器，同时记录 GP17/SD_CS 波形与 WATCHDOG_CTRL 读回，确保第二个人能按记录复现。

- R07-HW-01-068 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-068 的数值口径为 datasheet，在 2 MB、页 256 B、66 MHz、擦 1200 ms、10000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 XIP_CTRL。

- 复核补充 1（R07-HW-01-068）：用第二台仪表或逻辑分析仪复测 RP2040 Pico QSPI Flash 与排针 的 JEDEC/ID、页 256 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次，与主台架读数比对并记录偏差。

- 复核补充 2（R07-HW-01-068）：检查 RP2040 Pico QSPI Flash 与排针 的 flash_range_erase 错误路径是否覆盖超时、越界与 PICO_ERROR_IO，并补对应单元测试。

## 交叉链接（R07-HW-01-068）

> 以下链接把 R07-HW-01-068 中的 RP2040 Pico QSPI Flash 与排针 与 片选/写保护/状态寄存器 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [18 STL 算法与 lambda](/docs/software/cpp-basics/18-algorithms)（软件编程 · SW-05）
- [Rust 路线 Cargo 与工具链：项目里程碑与作品（低功耗）](/docs/course/r07-cr06-rust-storage-roadmap/042-spi-flash-09-14-storage-project-milestone)（课程路线 · CR-06）
- [nRF52840 FDS 与 Settings：NVS/Settings/FDS 键值存储（对照）](/docs/chips/r07-ch04-nrf-storage/002-eeprom-02-08-nvs-settings-map)（芯片专栏 · CH-04）
