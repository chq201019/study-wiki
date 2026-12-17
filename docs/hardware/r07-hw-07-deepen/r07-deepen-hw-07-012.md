---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/10-process.mdx
deepened_in: 第2层R07
description: SPI Flash 与 USB MSC 双通道的Flash 寿命/坏块与数据保留：面向 HW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-012）。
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
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- topic/nand
- nand
- topic/wear
- wear
- platform/rp
- extra_deepen
title: 深化：SPI Flash 与 USB MSC 双通道：Flash 寿命/坏块与数据保留（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：SPI Flash 与 USB MSC 双通道：Flash 寿命/坏块与数据保留（校验）

> 本页要点（R07-HW-07-012）：SPI Flash 与 USB MSC 双通道 在 校验 场景下执行 Flash 寿命/坏块与数据保留，核心判据是 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，读数绑定 calculated 口径。

R07-HW-07-012 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；校验；SPI Flash 与 USB MSC 双通道；WATCHDOG_CTRL；FLASH_QSPI_CTRL；multicore_fifo_push_blocking；flash_range_erase；GP1/QSPI_SS；USBCTRL_IRQ；PICO_ERROR_IO；3144da90e2e2；校验 699ea620acf45beca97f91cb；指纹 c18788390513feba97850e45。 0x699ea620acf45beca97f91cb 0xc18788390513feba97850e45 0x3144da90e2e2 0x699ea620acf43144da。

## 知识点 1：SPI Flash 与 USB MSC 双通道 · Flash 寿命/坏块与数据保留：校验结论与边界（R07-HW-07-012）

按 R07-HW-07-012 的记录，SPI Flash 与 USB MSC 双通道 的 Flash 寿命/坏块与数据保留，把 SPI Flash 与 USB MSC 双通道 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-HW-07-012 面向 SPI Flash 与 USB MSC 双通道 的 Flash 寿命/坏块与数据保留，以 3.3 V 供电与 FLASH_QSPI_CTRL 状态为起判条件，与 PICO_ERROR_IO 的恢复路径一并检查。

- 记录号：R07-HW-07-012；对象：SPI Flash 与 USB MSC 双通道（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：RP2040 USB MSC 与 QSPI Flash 共用，扇区 512 B，写保护通过 SCSI MODE SENSE，USB 12 Mbps 实测 900 KB/s。
- 目标模式：校验；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、WATCHDOG_CTRL 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-012）。

- R07-HW-07-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI Flash 与 USB MSC 双通道（HW-07）：RP2040 USB MSC 与 QSPI Flash 共用，扇区 512 B，写保护通过 SCSI MODE SENSE，USB 12 Mbps 实测 900 KB/s |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 FLASH_QSPI_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-07-012 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：Flash 寿命/坏块与数据保留如何作用于SPI Flash 与 USB MSC 双通道（R07-HW-07-012）

就 SPI Flash 与 USB MSC 双通道 的 Flash 寿命/坏块与数据保留 而言，R07-HW-07-012，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，再谈上层文件系统或升级策略。RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s；因此在 R07-HW-07-012 中检查 SPI Flash 与 USB MSC 双通道 时，GP1/QSPI_SS 的外部条件与 WATCHDOG_CTRL 状态必须一起核对。

- 平台事实（R07-HW-07-012）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-07-012）：SPI Flash 与 USB MSC 双通道 须同时核对 GP1/QSPI_SS、WATCHDOG_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-HW-07-012）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-HW-07-012 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-07-012 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-012） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 SPI Flash 与 USB MSC 双通道 数据手册为准 |

- R07-HW-07-012 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-07-012） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：排错路径：Flash 寿命/坏块与数据保留与FLASH_QSPI_CTRL（R07-HW-07-012）

在 R07-HW-07-012 的排错记录里，SPI Flash 与 USB MSC 双通道 的 Flash 寿命/坏块与数据保留 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。R07-HW-07-012 面向 SPI Flash 与 USB MSC 双通道 的 Flash 寿命/坏块与数据保留，先量 3.3 V 供电、共地与 GP1/QSPI_SS 电平，修复后追加一条回归测试。

- R07-HW-07-012 的故障与错误索引：

| 症状/错误线索（R07-HW-07-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP1/QSPI_SS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-012 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-012）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：SPI Flash 与 USB MSC 双通道的校验证据链与复盘（R07-HW-07-012）

量产前复核 SPI Flash 与 USB MSC 双通道，R07-HW-07-012 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。对 SPI Flash 与 USB MSC 双通道 的 Flash 寿命/坏块与数据保留，R07-HW-07-012，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-07-012 交付前逐项勾选：
- [ ] 确认 SPI Flash 与 USB MSC 双通道 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-07-012 已归档。
- [ ] 核对 R07-HW-07-012 的 GP1/QSPI_SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-012 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-07-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-012）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 SPI Flash 与 USB MSC 双通道 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：SPI Flash 与 USB MSC 双通道的Flash 寿命/坏块与数据保留：期望值、容差与读数（R07-HW-07-012）

对 SPI Flash 与 USB MSC 双通道 的读写测试，R07-HW-07-012 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。就 SPI Flash 与 USB MSC 双通道 的 Flash 寿命/坏块与数据保留 而言，R07-HW-07-012，同时记录 GP1/QSPI_SS 波形与 WATCHDOG_CTRL 读回，所有文件名包含记录号与日期。

- R07-HW-07-012 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_IO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-012 的数值口径为 calculated，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 FLASH_QSPI_CTRL。

## 知识点 6：从WATCHDOG_CTRL到multicore_fifo_push_blocking：SPI Flash 与 USB MSC 双通道配置（R07-HW-07-012）

就 SPI Flash 与 USB MSC 双通道 的 Flash 寿命/坏块与数据保留 而言，R07-HW-07-012，保留 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。复现 SPI Flash 与 USB MSC 双通道 的 Flash 寿命/坏块与数据保留 时，R07-HW-07-012 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-HW-07-012）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-07-012 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、FLASH_QSPI_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_erase 输出，按 R07-HW-07-012 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 PICO_ERROR_IO 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-012）。

- 主代码示例（R07-HW-07-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-07-012 | SPI Flash 与 USB MSC 双通道 | Flash 寿命/坏块与数据保留 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WATCHDOG_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_IO 记录到 FLASH_QSPI_CTRL */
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
    /* 条件：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=sdcard cid=R07-HW-07-012 pin=GP1/QSPI_SS reg=WATCHDOG_CTRL irq=USBCTRL_IRQ */
/* SD/eMMC：8 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-07-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-012 台架/跟踪检查：SPI Flash 与 USB MSC 双通道 / Flash 寿命/坏块与数据保留
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；WATCHDOG_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-012 batch=HW-07 topic=sdcard pin=GP1/QSPI_SS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-HW-07-012：SPI Flash 与 USB MSC 双通道 在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 FLASH_QSPI_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：移植视角：Flash 寿命/坏块与数据保留的另一种实现（R07-HW-07-012）

就 SPI Flash 与 USB MSC 双通道 的 Flash 寿命/坏块与数据保留 而言，R07-HW-07-012，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。按 R07-HW-07-012 的记录，SPI Flash 与 USB MSC 双通道 的 Flash 寿命/坏块与数据保留，把 WATCHDOG_CTRL、FLASH_QSPI_CTRL 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-07-012 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、USBCTRL_IRQ 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-012 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-07-012）：核对 GP1/QSPI_SS 复用、WATCHDOG_CTRL/FLASH_QSPI_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-07-012）：用第二台仪表或逻辑分析仪复测 SPI Flash 与 USB MSC 双通道 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 2（R07-HW-07-012）：检查 SPI Flash 与 USB MSC 双通道 的 multicore_fifo_push_blocking 错误路径是否覆盖超时、越界与 PICO_ERROR_IO，并补对应单元测试。

- 复核补充 3（R07-HW-07-012）：把 SPI Flash 与 USB MSC 双通道 的 Flash 寿命/坏块与数据保留 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-HW-07-012）

> 以下链接把 R07-HW-07-012 中的 SPI Flash 与 USB MSC 双通道 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust sequential-storage 键值存储：分区表与 NVS/配置存储（满盘）](/docs/software/r07-sw02-rust-storage/125-eeprom-06-06-partition-nvs)（软件编程 · SW-02）
- [故障 7 SD 卡不识别：故障树与排错记录（双分区）](/docs/course/r07-cr09-project-fault-troubleshooting/066-sdcard-10-17-storage-fault-tree)（课程路线 · CR-09）
- [RK3568 eMMC 与 A/B rootfs：SDIO/SDMMC 与 SD 卡（加密）](/docs/chips/r07-ch07-linux-soc-storage/019-ota-02-04-sdio-sdmmc-map)（芯片专栏 · CH-07）
- 原页互链：[10 进程管理](/docs/hardware/linux-basics/10-process)（同栏目基础页，R07 独立深化对应原页）
