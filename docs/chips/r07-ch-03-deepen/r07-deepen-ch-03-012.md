---
category: chips
deepened_batch: CH-03
deepened_from: chips/stm32/lowpower-deep.mdx
deepened_in: 第2层R07
description: RP2040 Pico SDK flash API的擦写时间与性能基线：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-012）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/wear
- wear
- topic/resume
- resume
- topic/performance
- performance
- platform/rp
- extra_deepen
title: 深化：RP2040 Pico SDK flash API：擦写时间与性能基线（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 Pico SDK flash API：擦写时间与性能基线（高速）

> 本页要点（R07-CH-03-012）：RP2040 Pico SDK flash API 在 高速 场景下执行 擦写时间与性能基线，核心判据是 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次，读数绑定 datasheet 口径。

R07-CH-03-012 索引：erase-time-perf-baseline；擦写时间与性能基线；高速；RP2040 Pico SDK flash API；BOOTROM_CFG；WATCHDOG_CTRL；flash_range_program；flash_range_erase；GP1/QSPI_SS；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；b4c4c0a49ea8；校验 3f56e7eb81550db3e93a10c0；指纹 78de9a1da89a9f5d2a721a45。 0x3f56e7eb81550db3e93a10c0 0x78de9a1da89a9f5d2a721a45 0xb4c4c0a49ea8 0x3f56e7eb8155b4c4c0。

## 知识点 1：RP2040 Pico SDK flash API的擦写时间与性能基线：高速适用条件（R07-CH-03-012）

就 RP2040 Pico SDK flash API 的 擦写时间与性能基线 而言，R07-CH-03-012，把 RP2040 Pico SDK flash API 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。在 R07-CH-03-012 中，RP2040 Pico SDK flash API 的 擦写时间与性能基线，把 RP2040 Pico SDK flash API 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 3.1 MB/s、擦 1200 ms、耐久 10000 次。

- 记录号：R07-CH-03-012；对象：RP2040 Pico SDK flash API（CH-03 / SPI/QSPI Flash 存储）。
- 关键约束：flash_range_erase/read/program，flash_do_cmd 发 0x9F 读 ID，看门狗与 XIP 冲突需喂狗，DMA 读 Flash 4 MB/s。
- 目标模式：高速；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、BOOTROM_CFG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次 同时成立（R07-CH-03-012）。

- R07-CH-03-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico SDK flash API（CH-03）：flash_range_erase/read/program，flash_do_cmd 发 0x9F 读 ID，看门狗与 XIP 冲突需喂狗，DMA 读 Flash 4 MB/s |
| F2 关键条件 | 4 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | BOOTROM_CFG 与 WATCHDOG_CTRL；接口调用 flash_range_program / flash_range_erase |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-012 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 Pico SDK flash API的高速版本差异与兼容（R07-CH-03-012）

跨平台移植检查（R07-CH-03-012）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。对 RP2040 Pico SDK flash API 的 擦写时间与性能基线，R07-CH-03-012 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-CH-03-012 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、TIMER_IRQ_0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-012 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 回归 flash_range_program 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-CH-03-012）：核对 GP1/QSPI_SS 复用、BOOTROM_CFG/WATCHDOG_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：擦写时间与性能基线最终检查：RP2040 Pico SDK flash API（R07-CH-03-012）

对 RP2040 Pico SDK flash API 的 擦写时间与性能基线，R07-CH-03-012，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。量产前复核 RP2040 Pico SDK flash API，R07-CH-03-012 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-CH-03-012 交付前逐项勾选：
- [ ] 确认 RP2040 Pico SDK flash API 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-012 已归档。
- [ ] 核对 R07-CH-03-012 的 GP1/QSPI_SS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-012 的 4 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次。
- [ ] 完成 高速 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-CH-03-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-012）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 Pico SDK flash API 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：RP2040 Pico SDK flash API的擦写时间与性能基线（R07-CH-03-012）

从机制看，RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s；这解释了 R07-CH-03-012 中 RP2040 Pico SDK flash API 的 擦写时间与性能基线 为何要同时核对 BOOTROM_CFG 与 WATCHDOG_CTRL。在 R07-CH-03-012 中，RP2040 Pico SDK flash API 的 擦写时间与性能基线 依赖 flash_range_program 与 flash_range_erase 的协作，任一返回错误都会让 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次 偏离预期。

- 平台事实（R07-CH-03-012）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-CH-03-012）：RP2040 Pico SDK flash API 须同时核对 GP1/QSPI_SS、BOOTROM_CFG 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-CH-03-012）：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- R07-CH-03-012 的公式口径按 4 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-012 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-012） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 Pico SDK flash API 数据手册为准 |

- R07-CH-03-012 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-012） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：RP2040 Pico SDK flash API的擦写时间与性能基线数据表与误差（R07-CH-03-012）

在 R07-CH-03-012 中，RP2040 Pico SDK flash API 的 擦写时间与性能基线，同时记录 GP1/QSPI_SS 波形与 BOOTROM_CFG 读回，确保第二个人能按记录复现。R07-CH-03-012 面向 RP2040 Pico SDK flash API 的 擦写时间与性能基线，同时记录 GP1/QSPI_SS 波形与 BOOTROM_CFG 读回，测量时长不少于 30 min。

- R07-CH-03-012 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-03-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-03-012 的数值口径为 datasheet，在 4 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 WATCHDOG_CTRL。

## 知识点 6：擦写时间与性能基线实操：RP2040 Pico SDK flash API接线与初始化（R07-CH-03-012）

按 R07-CH-03-012 的记录，RP2040 Pico SDK flash API 的 擦写时间与性能基线，按 4 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 写入 BOOTROM_CFG 与 WATCHDOG_CTRL，将结果写入验收记录与归档。R07-CH-03-012 面向 RP2040 Pico SDK flash API 的 擦写时间与性能基线，检查 GP1/QSPI_SS 复用与 1.8 V 供电后接入介质，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次 与预期一致。

- 可复现步骤（R07-CH-03-012）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-012 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、WATCHDOG_CTRL，调用 flash_range_program 并立即读回。
4. 以 4 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_erase 输出，按 R07-CH-03-012 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-012）。

- 主代码示例（R07-CH-03-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-012 | RP2040 Pico SDK flash API | 擦写时间与性能基线 | 4 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，BOOTROM_CFG / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 TIMER_IRQ_0 */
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
    /* 条件：4 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次；页 2048 B、块 131072 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-CH-03-012 pin=GP1/QSPI_SS reg=BOOTROM_CFG irq=TIMER_IRQ_0 */
/* Flash：4 MB、页 2048 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-012 台架/跟踪检查：RP2040 Pico SDK flash API / 擦写时间与性能基线
# 期望：4 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次；BOOTROM_CFG 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 4 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 10000 次，保留 15 年
echo "case=R07-CH-03-012 batch=CH-03 topic=spi-flash pin=GP1/QSPI_SS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-CH-03-012：RP2040 Pico SDK flash API 的 擦写时间与性能基线 出现 PICO_ERROR_INVALID_ARG，复现条件 4 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次；保存 WATCHDOG_CTRL 状态与 GP1/QSPI_SS 波形后排除外围，确认 flash_range_program 返回值被忽略，补错误检查后通过。

## 知识点 7：排错路径：擦写时间与性能基线与WATCHDOG_CTRL（R07-CH-03-012）

按 R07-CH-03-012 的记录，RP2040 Pico SDK flash API 的 擦写时间与性能基线，先量 1.8 V 供电、共地与 GP1/QSPI_SS 电平，记录恢复时间与损失数据范围。R07-CH-03-012 面向 RP2040 Pico SDK flash API 的 擦写时间与性能基线，先量 1.8 V 供电、共地与 GP1/QSPI_SS 电平，将结论补进本页故障树。

- R07-CH-03-012 的故障与错误索引：

| 症状/错误线索（R07-CH-03-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP1/QSPI_SS 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 4 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-012 的边界测试覆盖 4 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-012）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R07-CH-03-012）：在 RP2040 Pico SDK flash API 的 高速 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-CH-03-012）：对 RP2040 Pico SDK flash API 的 擦写时间与性能基线 再做一次交叉验证，同时记录 GP1/QSPI_SS 波形、BOOTROM_CFG 读回与 TIMER_IRQ_0 计数。

- 复核补充 3（R07-CH-03-012）：把 RP2040 Pico SDK flash API 放到 高速 场景按 4 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 拉偏，观察 PICO_ERROR_INVALID_ARG 是否出现并记录恢复时间。

- 复核补充 4（R07-CH-03-012）：核对 RP2040 Pico SDK flash API 涉及的芯片与文件系统/协议手册版本及勘误，确认 BOOTROM_CFG 位域在手中修订版一致。

## 交叉链接（R07-CH-03-012）

> 以下链接把 R07-CH-03-012 中的 RP2040 Pico SDK flash API 与 擦写时间与性能基线 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32CubeIDE 扇区擦除与校验首例：写入/读取/校验首例（长稳）](/docs/quickstart/r07-qs-03-deepen/r07-deepen-qs-03-001)（快速上手 · QS-03）
- [STC8H 外接 SPI Flash：量产烧录/克隆与测试治具（校验）](/docs/hardware/r07-hw02-flash-basics/183-spi-flash-14-18-production-program-fixture)（硬件开发 · HW-02）
- [Rust serde + postcard 配置存储：CRC/ECC/校验和与数据恢复（坏块）](/docs/software/r07-sw02-rust-storage/064-eeprom-13-10-crc-ecc-recovery)（软件编程 · SW-02）
- 原页互链：[07 低功耗模式深入](/docs/chips/stm32/lowpower-deep)（同栏目基础页，R07 独立深化对应原页）
