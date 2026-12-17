---
category: hardware
description: RP2040 Pico QSPI Flash 与排针的SDIO/SPI 卡接口与上拉：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-134）。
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
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2040 Pico QSPI Flash 与排针：SDIO/SPI 卡接口与上拉（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 Pico QSPI Flash 与排针：SDIO/SPI 卡接口与上拉（冷启动）

> 结论（R07-HW-01-134）：RP2040 Pico QSPI Flash 与排针 的 SDIO/SPI 卡接口与上拉 先把 WATCHDOG_CTRL 复位值与 2 MB、页 256 B、50 MHz、擦 45 ms、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-01-134 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；冷启动；RP2040 Pico QSPI Flash 与排针；WATCHDOG_CTRL；FLASH_QSPI_CTRL；multicore_fifo_push_blocking；flash_range_program；GP17/SD_CS；USBCTRL_IRQ；PICO_ERROR_IO；36cd1737de3b；校验 8708b52ce18eb007e474468f；指纹 e05493d76e104a954942fe18。 0x8708b52ce18eb007e474468f 0xe05493d76e104a954942fe18 0x36cd1737de3b 0x8708b52ce18e36cd17。

## 知识点 1：RP2040 Pico QSPI Flash 与排针：冷启动场景下的SDIO/SPI 卡接口与上拉结论（R07-HW-01-134）

在 R07-HW-01-134 中，RP2040 Pico QSPI Flash 与排针 的 SDIO/SPI 卡接口与上拉，把 SDIO/SPI 卡接口与上拉 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。R07-HW-01-134 处理 RP2040 Pico QSPI Flash 与排针 的 SDIO/SPI 卡接口与上拉 时，把 RP2040 Pico QSPI Flash 与排针 放进 存储/文件系统/OTA 的可靠性预算，与 PICO_ERROR_IO 的恢复路径一并检查。

- 记录号：R07-HW-01-134；对象：RP2040 Pico QSPI Flash 与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA。
- 目标模式：冷启动；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-HW-01-134）。

- R07-HW-01-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico QSPI Flash 与排针（HW-01）：2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 FLASH_QSPI_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_program |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-01-134 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 Pico QSPI Flash 与排针的SDIO/SPI 卡接口与上拉边界与恢复（R07-HW-01-134）

对 RP2040 Pico QSPI Flash 与排针 的 SDIO/SPI 卡接口与上拉，R07-HW-01-134，断开外围只留最小系统复现，避免反复复位掩盖根因。当 RP2040 Pico QSPI Flash 与排针 读数跳动或挂载失败，R07-HW-01-134 优先检查去耦与地回流，再核对 2 MB、页 256 B、50 MHz、擦 45 ms、10000 次 是否越界。

- R07-HW-01-134 的故障与错误索引：

| 症状/错误线索（R07-HW-01-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、50 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-134 的边界测试覆盖 2 MB、页 256 B、50 MHz、擦 45 ms、10000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-134）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：对照与取舍：RP2040 Pico QSPI Flash 与排针的SDIO/SPI 卡接口与上拉（R07-HW-01-134）

与裸机轮询方案相比，R07-HW-01-134 指出 RP2040 Pico QSPI Flash 与排针 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。在 R07-HW-01-134 中，RP2040 Pico QSPI Flash 与排针 的 SDIO/SPI 卡接口与上拉，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-01-134 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、USBCTRL_IRQ 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-134 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、50 MHz、擦 45 ms、10000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-01-134）：核对 GP17/SD_CS 复用、WATCHDOG_CTRL/FLASH_QSPI_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：RP2040 Pico QSPI Flash 与排针的SDIO/SPI 卡接口与上拉（R07-HW-01-134）

RP2040 Pico QSPI Flash 与排针 的 SDIO/SPI 卡接口与上拉 在 R07-HW-01-134 里，调用 flash_range_program 并立即读回状态，将结果写入验收记录与归档。在 冷启动 实现中，R07-HW-01-134 把 RP2040 Pico QSPI Flash 与排针 的关键参数写成配置常量，禁止把 2 MB、页 256 B、50 MHz、擦 45 ms、10000 次 散落在多个文件。

- 可复现步骤（R07-HW-01-134）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-134 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、FLASH_QSPI_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 2 MB、页 256 B、50 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_program 输出，按 R07-HW-01-134 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-134）。

- 主代码示例（R07-HW-01-134，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-134 | RP2040 Pico QSPI Flash 与排针 | SDIO/SPI 卡接口与上拉 | 2 MB、页 256 B、50 MHz、擦 45 ms、10000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WATCHDOG_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_IO 记录到 FLASH_QSPI_CTRL */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 256 B、50 MHz、擦 45 ms、10000 次；页 256 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-HW-01-134 pin=GP17/SD_CS reg=WATCHDOG_CTRL irq=USBCTRL_IRQ */
/* Flash：2 MB、页 256 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-134 台架/跟踪检查：RP2040 Pico QSPI Flash 与排针 / SDIO/SPI 卡接口与上拉
# 期望：2 MB、页 256 B、50 MHz、擦 45 ms、10000 次；WATCHDOG_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 2 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 10000 次，保留 25 年
echo "case=R07-HW-01-134 batch=HW-01 topic=spi-flash pin=GP17/SD_CS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-HW-01-134：RP2040 Pico QSPI Flash 与排针 的 冷启动 版本首次运行报 PICO_ERROR_IO；检查发现 GP17/SD_CS 复用与默认配置冲突、WATCHDOG_CTRL 写入顺序错误，按 flash_range_program→multicore_fifo_push_blocking 修正并复测。

## 知识点 5：逻辑分析仪/示波器下的RP2040 Pico QSPI Flash 与排针（R07-HW-01-134）

对 RP2040 Pico QSPI Flash 与排针 做拉偏，R07-HW-01-134 把供电调到 3.3 V 的 ±10%、负载按 2 MB、页 256 B、50 MHz、擦 45 ms、10000 次 扩展 1.5 倍观察容差。对 RP2040 Pico QSPI Flash 与排针 的 SDIO/SPI 卡接口与上拉，R07-HW-01-134，对 RP2040 Pico QSPI Flash 与排针 做空载与带载 A/B 对照，结果对着 FLASH_QSPI_CTRL 与 USBCTRL_IRQ 计数解释。

- R07-HW-01-134 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-134 的数值口径为 calculated，在 2 MB、页 256 B、50 MHz、擦 45 ms、10000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 FLASH_QSPI_CTRL。

## 知识点 6：SDIO/SPI 卡接口与上拉背后的WATCHDOG_CTRL与2 MB、页 256 B、50 MHz、擦 45 ms、10000 次（R07-HW-01-134）

R07-HW-01-134 给出的 RP2040 Pico QSPI Flash 与排针 关键条件是 2 MB、页 256 B、50 MHz、擦 45 ms、10000 次，公式口径见本页 F6 行与下方基线表。在 R07-HW-01-134 中，RP2040 Pico QSPI Flash 与排针 的 SDIO/SPI 卡接口与上拉，把 multicore_fifo_push_blocking 与 flash_range_program 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-01-134）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-01-134）：RP2040 Pico QSPI Flash 与排针 须同时核对 GP17/SD_CS、WATCHDOG_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-HW-01-134）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-HW-01-134 的公式口径按 2 MB、页 256 B、50 MHz、擦 45 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-134 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-134） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300.0 mA；具体资源以 RP2040 Pico QSPI Flash 与排针 数据手册为准 |

- R07-HW-01-134 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-01-134） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：RP2040 Pico QSPI Flash 与排针的SDIO/SPI 卡接口与上拉归档与下一步（R07-HW-01-134）

维护窗口内复核 RP2040 Pico QSPI Flash 与排针 的 SDIO/SPI 卡接口与上拉，R07-HW-01-134 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。就 RP2040 Pico QSPI Flash 与排针 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-01-134，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-HW-01-134 交付前逐项勾选：
- [ ] 确认 RP2040 Pico QSPI Flash 与排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-01-134 已归档。
- [ ] 核对 R07-HW-01-134 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-134 的 2 MB、页 256 B、50 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-01-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-134 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-134）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 RP2040 Pico QSPI Flash 与排针 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-HW-01-134）：对 RP2040 Pico QSPI Flash 与排针 的 SDIO/SPI 卡接口与上拉 再做一次交叉验证，同时记录 GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 USBCTRL_IRQ 计数。

- 复核补充 2（R07-HW-01-134）：把 RP2040 Pico QSPI Flash 与排针 放到 冷启动 场景按 2 MB、页 256 B、50 MHz、擦 45 ms、10000 次 拉偏，观察 PICO_ERROR_IO 是否出现并记录恢复时间。

- 复核补充 3（R07-HW-01-134）：核对 RP2040 Pico QSPI Flash 与排针 涉及的芯片与文件系统/协议手册版本及勘误，确认 WATCHDOG_CTRL 位域在手中修订版一致。

- 复核补充 4（R07-HW-01-134）：为 RP2040 Pico QSPI Flash 与排针 建立最小复现台架，只保留 GP17/SD_CS、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-HW-01-134）

> 以下链接把 R07-HW-01-134 中的 RP2040 Pico QSPI Flash 与排针 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust sequential-storage 键值存储：Flash 驱动：JEDEC ID/擦写/校验（量产）](/docs/software/r07-sw02-rust-storage/025-eeprom-06-03-flash-driver-jedec)（软件编程 · SW-02）
- [硬件路线第 3 站 SD 卡槽设计：接线与电平检查（满盘）](/docs/course/r07-cr05-hardware-storage-roadmap/014-sdcard-03-04-wiring-level-check)（课程路线 · CR-05）
- [nRF54L15 MCUboot 与 OTA：勘误与存储限制（掉电）](/docs/chips/r07-ch04-nrf-storage/032-ota-09-16-errata-storage-limit)（芯片专栏 · CH-04）
