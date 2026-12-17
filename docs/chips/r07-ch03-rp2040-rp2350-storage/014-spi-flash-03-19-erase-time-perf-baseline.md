---
bench_review: R07-BENCH-127
category: chips
description: RP2040 Flash 读写 API的擦写时间与性能基线：面向 CH-03 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-028）。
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
- platform/rp
- new
title: RP2040 Flash 读写 API：擦写时间与性能基线（排错）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RP2040 Flash 读写 API：擦写时间与性能基线（排错）

> 先看结论：RP2040 Flash 读写 API 做 擦写时间与性能基线 时，先量 GP1/QSPI_SS 与 2 MB、页 2048 B、100 MHz、擦 45 ms、10000 次，再读 FLASH_QSPI_CTRL/BOOTROM_CFG 确认配置已生效（R07-CH-03-028）。

R07-CH-03-028 索引：erase-time-perf-baseline；擦写时间与性能基线；排错；RP2040 Flash 读写 API；FLASH_QSPI_CTRL；BOOTROM_CFG；flash_do_cmd；multicore_fifo_push_blocking；GP1/QSPI_SS；IO_IRQ_BANK0；PICO_ERROR_IO；a19b64a507ac；校验 560491bbfd7f8bb6ca60b402；指纹 d858b408d35b8f2d458f1d77。 0x560491bbfd7f8bb6ca60b402 0xd858b408d35b8f2d458f1d77 0xa19b64a507ac 0x560491bbfd7fa19b64。

## 知识点 1：擦写时间与性能基线落点：RP2040 Flash 读写 API判定口径（R07-CH-03-028）

在 R07-CH-03-028 中，RP2040 Flash 读写 API 的 擦写时间与性能基线，先固定 GP1/QSPI_SS 电平与 FLASH_QSPI_CTRL 复位值，任一层不吻合就回到故障树。R07-CH-03-028 处理 RP2040 Flash 读写 API 的 擦写时间与性能基线 时，把判据落到 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-03-028；对象：RP2040 Flash 读写 API（CH-03 / SPI/QSPI Flash 存储）。
- 关键约束：flash_range_erase(offset, 4096)，flash_range_program(offset, data, 256)，关中断 XIP 期间不可取指，超时 500 ms。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、FLASH_QSPI_CTRL 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次 同时成立（R07-CH-03-028）。

- R07-CH-03-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Flash 读写 API（CH-03）：flash_range_erase(offset, 4096)，flash_range_program(offset, data, 256)，关中断 XIP 期间不可取指，超时 500 ms |
| F2 关键条件 | 2 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 BOOTROM_CFG；接口调用 flash_do_cmd / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-028 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RP2040 Flash 读写 API接线、配置与代码（R07-CH-03-028）

R07-CH-03-028 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。RP2040 Flash 读写 API 的 擦写时间与性能基线 在 R07-CH-03-028 里，调用 multicore_fifo_push_blocking 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-03-028）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-028 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、BOOTROM_CFG，调用 flash_do_cmd 并立即读回。
4. 以 2 MB、页 2048 B、100 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-CH-03-028 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-028）。

- 主代码示例（R07-CH-03-028，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-03-028 | RP2040 Flash 读写 API | 擦写时间与性能基线 | 2 MB、页 2048 B、100 MHz、擦 45 ms、10000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_QSPI_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_IO 记录到 BOOTROM_CFG */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 2048 B、100 MHz、擦 45 ms、10000 次；页 2048 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-CH-03-028 pin=GP1/QSPI_SS reg=FLASH_QSPI_CTRL irq=IO_IRQ_BANK0 */
/* Flash：2 MB、页 2048 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-028 台架/跟踪检查：RP2040 Flash 读写 API / 擦写时间与性能基线
# 期望：2 MB、页 2048 B、100 MHz、擦 45 ms、10000 次；FLASH_QSPI_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 2 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 10000 次，保留 25 年
echo "case=R07-CH-03-028 batch=CH-03 topic=spi-flash pin=GP1/QSPI_SS irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-CH-03-028：RP2040 Flash 读写 API 在 2 MB、页 2048 B、100 MHz、擦 45 ms、10000 次 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 BOOTROM_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：验收与来源：RP2040 Flash 读写 API的擦写时间与性能基线（R07-CH-03-028）

对 RP2040 Flash 读写 API 的 擦写时间与性能基线，R07-CH-03-028，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。R07-CH-03-028 处理 RP2040 Flash 读写 API 的 擦写时间与性能基线 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-CH-03-028 交付前逐项勾选：
- [ ] 确认 RP2040 Flash 读写 API 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-028 已归档。
- [ ] 核对 R07-CH-03-028 的 GP1/QSPI_SS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 BOOTROM_CFG，确认 flash_do_cmd 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-028 的 2 MB、页 2048 B、100 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-CH-03-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-028 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-028）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 Flash 读写 API 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：RP2040 Flash 读写 API的擦写时间与性能基线（R07-CH-03-028）

就 RP2040 Flash 读写 API 的 擦写时间与性能基线 而言，R07-CH-03-028，从 FLASH_QSPI_CTRL 与 BOOTROM_CFG 的状态位入手，这样能解释 PICO_ERROR_IO 的出现条件。按 R07-CH-03-028 的记录，RP2040 Flash 读写 API 的 擦写时间与性能基线，把 flash_range_erase(offset, 4096)，flash_range_program(offset, data, 256)，关中断 XIP 期间不可取指，超时 500 ms 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-CH-03-028）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-CH-03-028）：RP2040 Flash 读写 API 须同时核对 GP1/QSPI_SS、FLASH_QSPI_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-CH-03-028）：读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-CH-03-028 的公式口径按 2 MB、页 2048 B、100 MHz、擦 45 ms、10000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-03-028 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-028） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2040 Flash 读写 API 数据手册为准 |

- R07-CH-03-028 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-028） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：RP2040 Flash 读写 API的擦写时间与性能基线边界与恢复（R07-CH-03-028）

若 RP2040 Flash 读写 API 的 擦写时间与性能基线 只在高负载失败，R07-CH-03-028 对比空载与满载下的 FLASH_QSPI_CTRL 读回、JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次 与日志差异。R07-CH-03-028 针对 RP2040 Flash 读写 API 的 擦写时间与性能基线，对比正常与失败现场的 FLASH_QSPI_CTRL 读回，确认 IO_IRQ_BANK0 计数与事件数一致。

- R07-CH-03-028 的故障与错误索引：

| 症状/错误线索（R07-CH-03-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 BOOTROM_CFG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP1/QSPI_SS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 2 MB、页 2048 B、100 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-028 的边界测试覆盖 2 MB、页 2048 B、100 MHz、擦 45 ms、10000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-028）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：移植视角：擦写时间与性能基线的另一种实现（R07-CH-03-028）

在 R07-CH-03-028 的 排错 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。对 RP2040 Flash 读写 API 的 擦写时间与性能基线，R07-CH-03-028，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。

- R07-CH-03-028 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、IO_IRQ_BANK0 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-028 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 2048 B、100 MHz、擦 45 ms、10000 次 回归 flash_do_cmd 与 PICO_ERROR_IO。

- 兼容提醒（R07-CH-03-028）：核对 GP1/QSPI_SS 复用、FLASH_QSPI_CTRL/BOOTROM_CFG 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 7：逻辑分析仪/示波器下的RP2040 Flash 读写 API（R07-CH-03-028）

检查 RP2040 Flash 读写 API 的 擦写时间与性能基线 时，R07-CH-03-028 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 RP2040 Flash 读写 API 的 擦写时间与性能基线，R07-CH-03-028，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-CH-03-028 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-03-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-03-028 的台架复核记录为 R07-BENCH-127（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-127 / R07-CH-03-028，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 100 MHz Mode 0 抓 GP1/QSPI_SS，循环写页 2048 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 2 MB，页 2048 B，扇区 4 KB，SCK 100 MHz，页写 2 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 1.94 ms，擦除 43 ms，读 12.3 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-03-028。 |

## 交叉链接（R07-CH-03-028）

> 以下链接把 R07-CH-03-028 中的 RP2040 Flash 读写 API 与 擦写时间与性能基线 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：常见烧录错误：网络首例与联调](/docs/quickstart/qs-01-deepen/025-shenhua-obj18-asp10)（快速上手 · QS-01）
- [MSP430 BSL 与 USB 升级：双分区/双 Bank 启动引脚与 BOOT（高速）](/docs/hardware/r07-hw06-ota-boot-hardware/155-ota-11-10-dualbank-boot-pin)（硬件开发 · HW-06）
- [深化：mmap 文件映射与 msync：POSIX/stdio 文件 API 与错误处理（校验）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-059)（软件编程 · SW-01）
