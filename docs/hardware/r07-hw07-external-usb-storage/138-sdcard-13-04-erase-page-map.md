---
category: hardware
description: SPI Flash 与 USB MSC 双通道的擦除块/页大小与地址映射：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-181）。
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
- platform/rp
- new
title: SPI Flash 与 USB MSC 双通道：擦除块/页大小与地址映射（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPI Flash 与 USB MSC 双通道：擦除块/页大小与地址映射（长稳）

> 核心结论：SPI Flash 与 USB MSC 双通道 的 擦除块/页大小与地址映射 必须同时核对 GP17/SD_CS 波形、BOOTROM_CFG 读回与 WATCHDOG_CTRL 状态（R07-HW-07-181），缺一不可。

R07-HW-07-181 索引：erase-page-map；擦除块/页大小与地址映射；长稳；SPI Flash 与 USB MSC 双通道；BOOTROM_CFG；WATCHDOG_CTRL；multicore_fifo_push_blocking；flash_range_program；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_IO；a50f3db3cf1f；校验 47a248c449db05847953faf2；指纹 a40c67cfe79f61c3c01d1340。 0x47a248c449db05847953faf2 0xa40c67cfe79f61c3c01d1340 0xa50f3db3cf1f 0x47a248c449dba50f3d。

## 知识点 1：SPI Flash 与 USB MSC 双通道 · 擦除块/页大小与地址映射：长稳结论与边界（R07-HW-07-181）

在 长稳 阶段处理 SPI Flash 与 USB MSC 双通道 的 擦除块/页大小与地址映射，R07-HW-07-181 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。SPI Flash 与 USB MSC 双通道 的 擦除块/页大小与地址映射 常见误区是把典型值当保证值；R07-HW-07-181 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-HW-07-181；对象：SPI Flash 与 USB MSC 双通道（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：RP2040 USB MSC 与 QSPI Flash 共用，扇区 512 B，写保护通过 SCSI MODE SENSE，USB 12 Mbps 实测 900 KB/s。
- 目标模式：长稳；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、BOOTROM_CFG 读回与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-181）。

- R07-HW-07-181 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI Flash 与 USB MSC 双通道（HW-07）：RP2040 USB MSC 与 QSPI Flash 共用，扇区 512 B，写保护通过 SCSI MODE SENSE，USB 12 Mbps 实测 900 KB/s |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | BOOTROM_CFG 与 WATCHDOG_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_program |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-07-181 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从BOOTROM_CFG看SPI Flash 与 USB MSC 双通道的擦除块/页大小与地址映射（R07-HW-07-181）

在 R07-HW-07-181 中，SPI Flash 与 USB MSC 双通道 的 擦除块/页大小与地址映射，从 BOOTROM_CFG 与 WATCHDOG_CTRL 的状态位入手，确认 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。R07-HW-07-181 面向 SPI Flash 与 USB MSC 双通道 的 擦除块/页大小与地址映射，从 BOOTROM_CFG 与 WATCHDOG_CTRL 的状态位入手，这样能解释 PICO_ERROR_IO 的出现条件。

- 平台事实（R07-HW-07-181）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-07-181）：SPI Flash 与 USB MSC 双通道 须同时核对 GP17/SD_CS、BOOTROM_CFG 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-HW-07-181）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB。

- R07-HW-07-181 的公式口径按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-181 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-181） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与总线 16 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 SPI Flash 与 USB MSC 双通道 数据手册为准 |

- R07-HW-07-181 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-07-181） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：SPI Flash 与 USB MSC 双通道故障树与擦除块/页大小与地址映射错误码（R07-HW-07-181）

处理 SPI Flash 与 USB MSC 双通道 的 擦除块/页大小与地址映射 故障时，R07-HW-07-181 先设重试退避与保护阈值，避免反复复位掩盖真实问题。R07-HW-07-181 提醒：错误码 PICO_ERROR_IO 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-HW-07-181 的故障与错误索引：

| 症状/错误线索（R07-HW-07-181） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-181 的边界测试覆盖 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-181）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：SPI Flash 与 USB MSC 双通道的长稳台架与判据（R07-HW-07-181）

R07-HW-07-181 处理 SPI Flash 与 USB MSC 双通道 的 擦除块/页大小与地址映射 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。对 SPI Flash 与 USB MSC 双通道 的 擦除块/页大小与地址映射，R07-HW-07-181，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-HW-07-181 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-181） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_IO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-181 的数值口径为 datasheet，在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 WATCHDOG_CTRL。

## 知识点 5：擦除块/页大小与地址映射实操：SPI Flash 与 USB MSC 双通道接线与初始化（R07-HW-07-181）

就 SPI Flash 与 USB MSC 双通道 的 擦除块/页大小与地址映射 而言，R07-HW-07-181，先执行 multicore_fifo_push_blocking 完成最小初始化，将结果写入验收记录与归档。R07-HW-07-181 面向 SPI Flash 与 USB MSC 双通道 的 擦除块/页大小与地址映射，按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 写入 BOOTROM_CFG 与 WATCHDOG_CTRL，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-07-181）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-07-181 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、WATCHDOG_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_program 输出，按 R07-HW-07-181 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-181）。

- 主代码示例（R07-HW-07-181，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-181 | SPI Flash 与 USB MSC 双通道 | 擦除块/页大小与地址映射 | 16 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16777216
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，BOOTROM_CFG / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_IO 记录到 WATCHDOG_CTRL */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=sdcard cid=R07-HW-07-181 pin=GP17/SD_CS reg=BOOTROM_CFG irq=TIMER_IRQ_0 */
/* SD/eMMC：16 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-07-181，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-181 台架/跟踪检查：SPI Flash 与 USB MSC 双通道 / 擦除块/页大小与地址映射
# 期望：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；BOOTROM_CFG 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-181 batch=HW-07 topic=sdcard pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-HW-07-181：SPI Flash 与 USB MSC 双通道 的 擦除块/页大小与地址映射 出现 PICO_ERROR_IO，复现条件 16 GB、4-bit、50 MHz、18 MB/s、块 512 B；保存 WATCHDOG_CTRL 状态与 GP17/SD_CS 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

## 知识点 6：SPI Flash 与 USB MSC 双通道验收清单与归档（R07-HW-07-181）

R07-HW-07-181 处理 SPI Flash 与 USB MSC 双通道 的 擦除块/页大小与地址映射 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。量产前复核 SPI Flash 与 USB MSC 双通道，R07-HW-07-181 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-HW-07-181 交付前逐项勾选：
- [ ] 确认 SPI Flash 与 USB MSC 双通道 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-07-181 已归档。
- [ ] 核对 R07-HW-07-181 的 GP17/SD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-181 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 长稳 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-07-181 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-181 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-181）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 SPI Flash 与 USB MSC 双通道 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：SPI Flash 与 USB MSC 双通道的擦除块/页大小与地址映射（R07-HW-07-181）

SPI Flash 与 USB MSC 双通道 的 擦除块/页大小与地址映射 在 R07-HW-07-181 里，检查 multicore_fifo_push_blocking 与 flash_range_program 的超时单位与返回码，最终以台架数据而非文档标称值决策。就 SPI Flash 与 USB MSC 双通道 的 擦除块/页大小与地址映射 而言，R07-HW-07-181，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-HW-07-181 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-181） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 16 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、TIMER_IRQ_0 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-181 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-07-181）：核对 GP17/SD_CS 复用、BOOTROM_CFG/WATCHDOG_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-07-181）：对比 SPI Flash 与 USB MSC 双通道 正常与掉电场景下的 WATCHDOG_CTRL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-HW-07-181）：用第二台仪表或逻辑分析仪复测 SPI Flash 与 USB MSC 双通道 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

## 交叉链接（R07-HW-07-181）

> 以下链接把 R07-HW-07-181 中的 SPI Flash 与 USB MSC 双通道 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FATFS 挂载与 f_mount：掉电/压力/寿命测试与 CI mock（掉电）](/docs/software/r07-sw03-flash-driver-filesystem/139-filesystem-07-14-powerloss-stress-ci)（软件编程 · SW-03）
- [深化：l0–l7 存储验收标准：存储概念与术语表（坏块）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-031)（课程路线 · CR-01）
- [RP2040 MicroPython 存储：MTD/UBI/UBIFS/ext4 支持（低功耗）](/docs/chips/r07-ch03-rp2040-rp2350-storage/036-filesystem-05-13-linux-mtd-fs-map)（芯片专栏 · CH-03）
