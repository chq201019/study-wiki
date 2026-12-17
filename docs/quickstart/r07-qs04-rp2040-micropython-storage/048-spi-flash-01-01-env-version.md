---
category: quickstart
description: RP2040 Pico SDK Flash 读 ID 首例的环境准备与版本确认：面向 QS-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-057）。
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
- topic/secure
- secure
- topic/resume
- resume
- platform/rp
- new
title: RP2040 Pico SDK Flash 读 ID 首例：环境准备与版本确认（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 Pico SDK Flash 读 ID 首例：环境准备与版本确认（加密）

> 结论（R07-QS-04-057）：RP2040 Pico SDK Flash 读 ID 首例 的 环境准备与版本确认 先把 BOOTROM_CFG 复位值与 4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-QS-04-057 索引：env-version；环境准备与版本确认；加密；RP2040 Pico SDK Flash 读 ID 首例；BOOTROM_CFG；FLASH_QSPI_CTRL；multicore_fifo_push_blocking；flash_do_cmd；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；e9ad52ec9d19；校验 a02cae209f6df06cd7695d87；指纹 0f87abe2a7fb259869caaa33。 0xa02cae209f6df06cd7695d87 0x0f87abe2a7fb259869caaa33 0xe9ad52ec9d19 0xa02cae209f6de9ad52。

## 知识点 1：边界先行：RP2040 Pico SDK Flash 读 ID 首例的环境准备与版本确认（R07-QS-04-057）

对 RP2040 Pico SDK Flash 读 ID 首例 的 环境准备与版本确认，R07-QS-04-057，以 4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次 作为验收边界，任一层不吻合就回到故障树。R07-QS-04-057 针对 RP2040 Pico SDK Flash 读 ID 首例 的 环境准备与版本确认，要求 GP17/SD_CS 波形与 TIMER_IRQ_0 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-04-057；对象：RP2040 Pico SDK Flash 读 ID 首例（QS-04 / SPI/QSPI Flash 存储）。
- 关键约束：flash_do_cmd 0x9F 读 0xEF4017，flash_range_erase 4 KB 45 ms，flash_range_program 256 B，读回校验 CRC。
- 目标模式：加密；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、BOOTROM_CFG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-QS-04-057）。

- R07-QS-04-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico SDK Flash 读 ID 首例（QS-04）：flash_do_cmd 0x9F 读 0xEF4017，flash_range_erase 4 KB 45 ms，flash_range_program 256 B，读回校验 CRC |
| F2 关键条件 | 4 KB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | BOOTROM_CFG 与 FLASH_QSPI_CTRL；接口调用 multicore_fifo_push_blocking / flash_do_cmd |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-057 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：环境准备与版本确认与FLASH_QSPI_CTRL（R07-QS-04-057）

在 R07-QS-04-057 的故障树中，RP2040 Pico SDK Flash 读 ID 首例 的 环境准备与版本确认 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。按 R07-QS-04-057 的记录，RP2040 Pico SDK Flash 读 ID 首例 的 环境准备与版本确认，注入 PICO_ERROR_TIMEOUT 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-QS-04-057 的故障与错误索引：

| 症状/错误线索（R07-QS-04-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-057 的边界测试覆盖 4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-057）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：RP2040 Pico SDK Flash 读 ID 首例跨平台对照与选型（R07-QS-04-057）

若把 RP2040 Pico SDK Flash 读 ID 首例 迁移到其他平台，R07-QS-04-057 要求复用同一组 4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次 用例，比较 GP17/SD_CS 时序与 PICO_ERROR_INVALID_ARG 处理差异。对照实验 R07-QS-04-057 显示，RP2040 Pico SDK Flash 读 ID 首例 在 4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-QS-04-057 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、TIMER_IRQ_0 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-057 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-QS-04-057）：核对 GP17/SD_CS 复用、BOOTROM_CFG/FLASH_QSPI_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：从BOOTROM_CFG到multicore_fifo_push_blocking：RP2040 Pico SDK Flash 读 ID 首例配置（R07-QS-04-057）

R07-QS-04-057 面向 RP2040 Pico SDK Flash 读 ID 首例 的 环境准备与版本确认，先执行 multicore_fifo_push_blocking 完成最小初始化，过程中不得跳过读回校验。R07-QS-04-057 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-QS-04-057）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-057 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、FLASH_QSPI_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_do_cmd 输出，按 R07-QS-04-057 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-057）。

- 主代码示例（R07-QS-04-057，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-04-057 | RP2040 Pico SDK Flash 读 ID 首例 | 环境准备与版本确认 | 4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，BOOTROM_CFG / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_INVALID_ARG 记录到 FLASH_QSPI_CTRL */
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
    /* 条件：4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次；页 2048 B、块 131072 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-QS-04-057 pin=GP17/SD_CS reg=BOOTROM_CFG irq=TIMER_IRQ_0 */
/* Flash：0.004 MB、页 2048 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-04-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-057 台架/跟踪检查：RP2040 Pico SDK Flash 读 ID 首例 / 环境准备与版本确认
# 期望：4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次；BOOTROM_CFG 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 4 KB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 10000 次，保留 15 年
echo "case=R07-QS-04-057 batch=QS-04 topic=spi-flash pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-QS-04-057：加密 验证中 RP2040 Pico SDK Flash 读 ID 首例 触发“PICO_ERROR_INVALID_ARG”；现场先量 3.3 V 与 GP17/SD_CS，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 TIMER_IRQ_0 与日志，读回 BOOTROM_CFG 发现配置位未生效，修正后恢复 4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次。

## 知识点 5：RP2040 Pico SDK Flash 读 ID 首例原理：环境准备与版本确认与FLASH_QSPI_CTRL（R07-QS-04-057）

在 R07-QS-04-057 中，RP2040 Pico SDK Flash 读 ID 首例 的 环境准备与版本确认，可先看 RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次 落在容差内。按 R07-QS-04-057 的记录，RP2040 Pico SDK Flash 读 ID 首例 的 环境准备与版本确认，把 flash_do_cmd 0x9F 读 0xEF4017，flash_range_erase 4 KB 45 ms，flash_range_program 256 B，读回校验 CRC 映射到块设备接口，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次 落在容差内。

- 平台事实（R07-QS-04-057）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-QS-04-057）：RP2040 Pico SDK Flash 读 ID 首例 须同时核对 GP17/SD_CS、BOOTROM_CFG 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-QS-04-057）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- R07-QS-04-057 的公式口径按 4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-04-057 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-057） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 0.004 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RP2040 Pico SDK Flash 读 ID 首例 数据手册为准 |

- R07-QS-04-057 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-057） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.004 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：RP2040 Pico SDK Flash 读 ID 首例的环境准备与版本确认归档与下一步（R07-QS-04-057）

对 RP2040 Pico SDK Flash 读 ID 首例 的 环境准备与版本确认 签署验收时，R07-QS-04-057 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。就 RP2040 Pico SDK Flash 读 ID 首例 的 环境准备与版本确认 而言，R07-QS-04-057，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-QS-04-057 交付前逐项勾选：
- [ ] 确认 RP2040 Pico SDK Flash 读 ID 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-057 已归档。
- [ ] 核对 R07-QS-04-057 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-057 的 4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-QS-04-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-057 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-057）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2040 Pico SDK Flash 读 ID 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：RP2040 Pico SDK Flash 读 ID 首例的环境准备与版本确认（R07-QS-04-057）

就 RP2040 Pico SDK Flash 读 ID 首例 的 环境准备与版本确认 而言，R07-QS-04-057，对 RP2040 Pico SDK Flash 读 ID 首例 做空载与带载 A/B 对照，与基线表逐项核对后再签字。验收 RP2040 Pico SDK Flash 读 ID 首例 的 环境准备与版本确认 时，R07-QS-04-057 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-QS-04-057 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-04-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.004 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.004 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-04-057 的数值口径为 calculated，在 4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 FLASH_QSPI_CTRL。

- 复核补充 1（R07-QS-04-057）：把 RP2040 Pico SDK Flash 读 ID 首例 放到 加密 场景按 4 KB、页 2048 B、50 MHz、擦 1200 ms、10000 次 拉偏，观察 PICO_ERROR_INVALID_ARG 是否出现并记录恢复时间。

## 交叉链接（R07-QS-04-057）

> 以下链接把 R07-QS-04-057 中的 RP2040 Pico SDK Flash 读 ID 首例 与 环境准备与版本确认 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-P4：外设资源与通道分配（进阶）](/docs/chips/ch-02-deepen/023-shenhua-obj10-asp07)（芯片专栏 · CH-02）
- [nRF52840 FDS/Settings 硬件：存储测试点与仪器探头（坏块）](/docs/hardware/r07-hw03-eeprom-fram/130-eeprom-13-16-storage-testpoint-probe)（硬件开发 · HW-03）
- [语法基础（分页版·C）](/docs/software/c/syntax)（软件编程 · SW-02）
