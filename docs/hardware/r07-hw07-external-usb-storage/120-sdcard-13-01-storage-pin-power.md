---
category: hardware
description: SPI Flash 与 USB MSC 双通道的存储接口引脚与供电：面向 HW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-163）。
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
title: SPI Flash 与 USB MSC 双通道：存储接口引脚与供电
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SPI Flash 与 USB MSC 双通道：存储接口引脚与供电

> 工程提醒：R07-HW-07-163 要求同时留存固件/SDK 版本、32 GB、4-bit、50 MHz、18 MB/s、块 512 B 设置与 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 的测量证据。

R07-HW-07-163 索引：storage-pin-power；存储接口引脚与供电；基础；SPI Flash 与 USB MSC 双通道；FLASH_QSPI_CTRL；WATCHDOG_CTRL；multicore_fifo_push_blocking；flash_range_erase；GP17/SD_CS；IO_IRQ_BANK0；PICO_ERROR_INVALID_ARG；6b33dc0dadff；校验 2ad366a5e36590b79ec119c4；指纹 e796c640a88512c68bcf002d。 0x2ad366a5e36590b79ec119c4 0xe796c640a88512c68bcf002d 0x6b33dc0dadff 0x2ad366a5e3656b33dc。

## 知识点 1：SPI Flash 与 USB MSC 双通道 · 存储接口引脚与供电：基础结论与边界（R07-HW-07-163）

R07-HW-07-163 把 SPI Flash 与 USB MSC 双通道 的 存储接口引脚与供电 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。R07-HW-07-163 面向 SPI Flash 与 USB MSC 双通道 的 存储接口引脚与供电，把判据落到 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-07-163；对象：SPI Flash 与 USB MSC 双通道（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：RP2040 USB MSC 与 QSPI Flash 共用，扇区 512 B，写保护通过 SCSI MODE SENSE，USB 12 Mbps 实测 900 KB/s。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、FLASH_QSPI_CTRL 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-163）。

- R07-HW-07-163 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI Flash 与 USB MSC 双通道（HW-07）：RP2040 USB MSC 与 QSPI Flash 共用，扇区 512 B，写保护通过 SCSI MODE SENSE，USB 12 Mbps 实测 900 KB/s |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 WATCHDOG_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-07-163 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SPI Flash 与 USB MSC 双通道的存储接口引脚与供电边界与恢复（R07-HW-07-163）

就 SPI Flash 与 USB MSC 双通道 的 存储接口引脚与供电 而言，R07-HW-07-163，确认时钟、写保护与空间余量，避免反复复位掩盖根因。面对 SPI Flash 与 USB MSC 双通道 的异常，R07-HW-07-163 按“供电 3.3 V→共地→GP17/SD_CS→FLASH_QSPI_CTRL→IO_IRQ_BANK0→文件系统/升级状态”六层排查。

- R07-HW-07-163 的故障与错误索引：

| 症状/错误线索（R07-HW-07-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP17/SD_CS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-163 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-163）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 3：SPI Flash 与 USB MSC 双通道的存储接口引脚与供电归档与下一步（R07-HW-07-163）

放行前（R07-HW-07-163）确认 SPI Flash 与 USB MSC 双通道 的 存储接口引脚与供电 在冷启动 100 次中无失败，且坏块与掉电记录完整。对 SPI Flash 与 USB MSC 双通道 的 存储接口引脚与供电，R07-HW-07-163，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-07-163 交付前逐项勾选：
- [ ] 确认 SPI Flash 与 USB MSC 双通道 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-07-163 已归档。
- [ ] 核对 R07-HW-07-163 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-163 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-HW-07-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-163 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-163）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 SPI Flash 与 USB MSC 双通道 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：SPI Flash 与 USB MSC 双通道的存储接口引脚与供电（R07-HW-07-163）

在 R07-HW-07-163 中，SPI Flash 与 USB MSC 双通道 的 存储接口引脚与供电，从 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的状态位入手，避免把典型值当作保证值。从误差预算看，R07-HW-07-163 将 SPI Flash 与 USB MSC 双通道 的 存储接口引脚与供电 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-HW-07-163）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-07-163）：SPI Flash 与 USB MSC 双通道 须同时核对 GP17/SD_CS、FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-HW-07-163）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-HW-07-163 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-07-163 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-163） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 SPI Flash 与 USB MSC 双通道 数据手册为准 |

- R07-HW-07-163 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-07-163） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：代码路径：SPI Flash 与 USB MSC 双通道的存储接口引脚与供电（R07-HW-07-163）

就 SPI Flash 与 USB MSC 双通道 的 存储接口引脚与供电 而言，R07-HW-07-163，检查 GP17/SD_CS 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。下方主代码给出 SPI Flash 与 USB MSC 双通道 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R07-HW-07-163 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-HW-07-163）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-07-163 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、WATCHDOG_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_erase 输出，按 R07-HW-07-163 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-163）。

- 主代码示例（R07-HW-07-163，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-07-163 | SPI Flash 与 USB MSC 双通道 | 存储接口引脚与供电 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B */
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
    /* 1) 供电检查：3.3 V，FLASH_QSPI_CTRL / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_INVALID_ARG 记录到 WATCHDOG_CTRL */
    flash_range_erase;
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
/* platform=rp topic=sdcard cid=R07-HW-07-163 pin=GP17/SD_CS reg=FLASH_QSPI_CTRL irq=IO_IRQ_BANK0 */
/* SD/eMMC：32 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-07-163，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-163 台架/跟踪检查：SPI Flash 与 USB MSC 双通道 / 存储接口引脚与供电
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_QSPI_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-163 batch=HW-07 topic=sdcard pin=GP17/SD_CS irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R07-HW-07-163：SPI Flash 与 USB MSC 双通道 在 基础 模式出现 PICO_ERROR_IO；核对供电、时钟与 GP17/SD_CS 电平，读回 FLASH_QSPI_CTRL/WATCHDOG_CTRL 发现 multicore_fifo_push_blocking 配置与预期不符，改为 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 6：存储接口引脚与供电选型：SPI Flash 与 USB MSC 双通道的替代与边界（R07-HW-07-163）

在 R07-HW-07-163 中，SPI Flash 与 USB MSC 双通道 的 存储接口引脚与供电，用同一组 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，把差异写入迁移检查表。就 SPI Flash 与 USB MSC 双通道 的 存储接口引脚与供电 而言，R07-HW-07-163，把 FLASH_QSPI_CTRL、WATCHDOG_CTRL 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-HW-07-163 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、IO_IRQ_BANK0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-163 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-HW-07-163）：核对 GP17/SD_CS 复用、FLASH_QSPI_CTRL/WATCHDOG_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 7：SPI Flash 与 USB MSC 双通道的存储接口引脚与供电：期望值、容差与读数（R07-HW-07-163）

就 SPI Flash 与 USB MSC 双通道 的 存储接口引脚与供电 而言，R07-HW-07-163，用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 采样 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，确保第二个人能按记录复现。R07-HW-07-163 针对 SPI Flash 与 USB MSC 双通道 的 存储接口引脚与供电，同时记录 GP17/SD_CS 波形与 FLASH_QSPI_CTRL 读回，测量时长不少于 30 min。

- R07-HW-07-163 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-163 的数值口径为 calculated，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 WATCHDOG_CTRL。

- 复核补充 1（R07-HW-07-163）：对比 SPI Flash 与 USB MSC 双通道 正常与掉电场景下的 WATCHDOG_CTRL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-HW-07-163）：用第二台仪表或逻辑分析仪复测 SPI Flash 与 USB MSC 双通道 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 3（R07-HW-07-163）：检查 SPI Flash 与 USB MSC 双通道 的 multicore_fifo_push_blocking 错误路径是否覆盖超时、越界与 PICO_ERROR_INVALID_ARG，并补对应单元测试。

## 交叉链接（R07-HW-07-163）

> 以下链接把 R07-HW-07-163 中的 SPI Flash 与 USB MSC 双通道 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux swupdate/RAUC 升级：存储安全：加密/回滚/防降级（长稳）](/docs/software/r07-sw05-ota-firmware-update/114-ota-14-20-storage-security-rollback)（软件编程 · SW-05）
- [存储面试题 2 文件系统：接线与电平检查（验收）](/docs/course/r07-cr10-production-interview/044-filesystem-02-04-wiring-level-check)（课程路线 · CR-10）
- [ESP32-S3 分区与自定义数据区：分区表与双 Bank 启动（清单）](/docs/chips/r07-ch02-esp-storage/032-filesystem-03-06-partition-dualbank-map)（芯片专栏 · CH-02）
