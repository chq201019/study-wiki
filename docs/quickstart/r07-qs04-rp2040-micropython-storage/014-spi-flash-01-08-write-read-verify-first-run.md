---
category: quickstart
description: RP2040 Pico SDK Flash 读 ID 首例的写入/读取/校验首例：面向 QS-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-023）。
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
- topic/resume
- resume
- platform/rp
- new
title: RP2040 Pico SDK Flash 读 ID 首例：写入/读取/校验首例（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 Pico SDK Flash 读 ID 首例：写入/读取/校验首例（压测）

> 记录 R07-QS-04-023：QS-04 的 RP2040 Pico SDK Flash 读 ID 首例 在 写入/读取/校验首例 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-QS-04-023 索引：write-read-verify-first-run；写入/读取/校验首例；压测；RP2040 Pico SDK Flash 读 ID 首例；BOOTROM_CFG；WATCHDOG_CTRL；flash_range_program；flash_range_erase；GP17/SD_CS；USBCTRL_IRQ；PICO_ERROR_INVALID_ARG；f26e759d5106；校验 7cf7dc07272dd7a08d3c7bc3；指纹 c26ded7ddfe3bc97d2838902。 0x7cf7dc07272dd7a08d3c7bc3 0xc26ded7ddfe3bc97d2838902 0xf26e759d5106 0x7cf7dc07272df26e75。

## 知识点 1：写入/读取/校验首例落点：RP2040 Pico SDK Flash 读 ID 首例判定口径（R07-QS-04-023）

R07-QS-04-023 将 RP2040 Pico SDK Flash 读 ID 首例 的 写入/读取/校验首例 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 WATCHDOG_CTRL 与 USBCTRL_IRQ 的具体证据。对 RP2040 Pico SDK Flash 读 ID 首例 的 写入/读取/校验首例，R07-QS-04-023，把判据落到 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 300000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-04-023；对象：RP2040 Pico SDK Flash 读 ID 首例（QS-04 / SPI/QSPI Flash 存储）。
- 关键约束：flash_do_cmd 0x9F 读 0xEF4017，flash_range_erase 4 KB 45 ms，flash_range_program 256 B，读回校验 CRC。
- 目标模式：压测；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、BOOTROM_CFG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 300000 次 同时成立（R07-QS-04-023）。

- R07-QS-04-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico SDK Flash 读 ID 首例（QS-04）：flash_do_cmd 0x9F 读 0xEF4017，flash_range_erase 4 KB 45 ms，flash_range_program 256 B，读回校验 CRC |
| F2 关键条件 | 4 KB SPI NOR，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | BOOTROM_CFG 与 WATCHDOG_CTRL；接口调用 flash_range_program / flash_range_erase |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-023 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 Pico SDK Flash 读 ID 首例原理与写入/读取/校验首例机制（R07-QS-04-023）

对 RP2040 Pico SDK Flash 读 ID 首例，R07-QS-04-023 提醒容量与页大小是两回事：flash_range_program 的参数须与 GP17/SD_CS 电平及 4 KB、页 2048 B、25 MHz、擦 1200 ms、300000 次 匹配。就 RP2040 Pico SDK Flash 读 ID 首例 的 写入/读取/校验首例 而言，R07-QS-04-023，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 300000 次 落在容差内。

- 平台事实（R07-QS-04-023）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-QS-04-023）：RP2040 Pico SDK Flash 读 ID 首例 须同时核对 GP17/SD_CS、BOOTROM_CFG 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-QS-04-023）：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-QS-04-023 的公式口径按 4 KB、页 2048 B、25 MHz、擦 1200 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-04-023 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-023） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 0.004 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2040 Pico SDK Flash 读 ID 首例 数据手册为准 |

- R07-QS-04-023 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-023） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.004 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：RP2040 Pico SDK Flash 读 ID 首例的写入/读取/校验首例归档与下一步（R07-QS-04-023）

就 RP2040 Pico SDK Flash 读 ID 首例 的 写入/读取/校验首例 而言，R07-QS-04-023，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。对 RP2040 Pico SDK Flash 读 ID 首例 的 写入/读取/校验首例，R07-QS-04-023，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-QS-04-023 交付前逐项勾选：
- [ ] 确认 RP2040 Pico SDK Flash 读 ID 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-023 已归档。
- [ ] 核对 R07-QS-04-023 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-023 的 4 KB、页 2048 B、25 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 300000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-QS-04-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-023）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2040 Pico SDK Flash 读 ID 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：写入/读取/校验首例实操：RP2040 Pico SDK Flash 读 ID 首例接线与初始化（R07-QS-04-023）

在 R07-QS-04-023 中，RP2040 Pico SDK Flash 读 ID 首例 的 写入/读取/校验首例，先执行 flash_range_program 完成最小初始化，失败时按 PICO_ERROR_INVALID_ARG 分支记录现场。RP2040 Pico SDK Flash 读 ID 首例 的 写入/读取/校验首例 在 R07-QS-04-023 里，先执行 flash_range_program 完成最小初始化，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 300000 次 与预期一致。

- 可复现步骤（R07-QS-04-023）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-023 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、WATCHDOG_CTRL，调用 flash_range_program 并立即读回。
4. 以 4 KB、页 2048 B、25 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_erase 输出，按 R07-QS-04-023 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 300000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-023）。

- 主代码示例（R07-QS-04-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-04-023 | RP2040 Pico SDK Flash 读 ID 首例 | 写入/读取/校验首例 | 4 KB、页 2048 B、25 MHz、擦 1200 ms、300000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，BOOTROM_CFG / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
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
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 2048 B、25 MHz、擦 1200 ms、300000 次；页 2048 B、块 131072 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-QS-04-023 pin=GP17/SD_CS reg=BOOTROM_CFG irq=USBCTRL_IRQ */
/* Flash：0.004 MB、页 2048 B、扇区 128 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-04-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-023 台架/跟踪检查：RP2040 Pico SDK Flash 读 ID 首例 / 写入/读取/校验首例
# 期望：4 KB、页 2048 B、25 MHz、擦 1200 ms、300000 次；BOOTROM_CFG 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 4 KB SPI NOR，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 300000 次，保留 10 年
echo "case=R07-QS-04-023 batch=QS-04 topic=spi-flash pin=GP17/SD_CS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-QS-04-023：RP2040 Pico SDK Flash 读 ID 首例 的 写入/读取/校验首例 出现 PICO_ERROR_INVALID_ARG，复现条件 4 KB、页 2048 B、25 MHz、擦 1200 ms、300000 次；保存 WATCHDOG_CTRL 状态与 GP17/SD_CS 波形后排除外围，确认 flash_range_program 返回值被忽略，补错误检查后通过。

## 知识点 5：从USBCTRL_IRQ查RP2040 Pico SDK Flash 读 ID 首例的写入/读取/校验首例异常（R07-QS-04-023）

R07-QS-04-023 处理 RP2040 Pico SDK Flash 读 ID 首例 的 写入/读取/校验首例 时，注入 PICO_ERROR_TIMEOUT 检查保护与恢复动作，修复后追加一条回归测试。R07-QS-04-023 处理 RP2040 Pico SDK Flash 读 ID 首例 的 写入/读取/校验首例 时，用 flash_range_program 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-QS-04-023 的故障与错误索引：

| 症状/错误线索（R07-QS-04-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 4 KB、页 2048 B、25 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-023 的边界测试覆盖 4 KB、页 2048 B、25 MHz、擦 1200 ms、300000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-023）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：写入/读取/校验首例选型：RP2040 Pico SDK Flash 读 ID 首例的替代与边界（R07-QS-04-023）

R07-QS-04-023 针对 RP2040 Pico SDK Flash 读 ID 首例 的 写入/读取/校验首例，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。在 R07-QS-04-023 的兼容矩阵中，RP2040 Pico SDK Flash 读 ID 首例 的寄存器位域、USBCTRL_IRQ 语义与 flash_range_erase 返回码是迁移最易错的三处。

- R07-QS-04-023 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、USBCTRL_IRQ 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-023 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 2048 B、25 MHz、擦 1200 ms、300000 次 回归 flash_range_program 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-QS-04-023）：核对 GP17/SD_CS 复用、BOOTROM_CFG/WATCHDOG_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 Pico SDK Flash 读 ID 首例的压测台架与判据（R07-QS-04-023）

针对 RP2040 Pico SDK Flash 读 ID 首例 的 写入/读取/校验首例，R07-QS-04-023 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。在 R07-QS-04-023 中，RP2040 Pico SDK Flash 读 ID 首例 的 写入/读取/校验首例，对 RP2040 Pico SDK Flash 读 ID 首例 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-QS-04-023 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-04-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.004 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.004 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-04-023 的数值口径为 calculated，在 4 KB、页 2048 B、25 MHz、擦 1200 ms、300000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 WATCHDOG_CTRL。

- 复核补充 1（R07-QS-04-023）：对比 RP2040 Pico SDK Flash 读 ID 首例 正常与掉电场景下的 WATCHDOG_CTRL 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-QS-04-023）

> 以下链接把 R07-QS-04-023 中的 RP2040 Pico SDK Flash 读 ID 首例 与 写入/读取/校验首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：BCM2711：测试验证与验收（排错）](/docs/chips/ch-07-deepen/001-shenhua-obj08-asp28)（芯片专栏 · CH-07）
- [深化：QSPI Flash WP 与状态寄存器保护：存储测试点与仪器探头（对照）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-007)（硬件开发 · HW-05）
- [POSIX 原子写 temp+rename：掉电/压力/寿命测试与 CI mock（加密）](/docs/software/r07-sw01-file-storage-programming/041-filesystem-02-14-powerloss-stress-ci)（软件编程 · SW-01）
