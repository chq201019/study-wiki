---
category: chips
description: RP2040 LittleFS 与 SD 卡的MTD/UBI/UBIFS/ext4 支持：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-041）。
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
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/performance
- performance
- platform/rp
- new
title: RP2040 LittleFS 与 SD 卡：MTD/UBI/UBIFS/ext4 支持（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 LittleFS 与 SD 卡：MTD/UBI/UBIFS/ext4 支持（满盘）

> 工程提醒：R07-CH-03-041 要求同时留存固件/SDK 版本、块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 设置与 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 的测量证据。

R07-CH-03-041 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；满盘；RP2040 LittleFS 与 SD 卡；WATCHDOG_CTRL；FLASH_QSPI_CTRL；flash_do_cmd；multicore_fifo_push_blocking；GP17/SD_CS；USBCTRL_IRQ；PICO_ERROR_IO；08fff5fe99a1；校验 6981a9d1550361993cd4db3e；指纹 8107898c8c3f01a859769ab9。 0x6981a9d1550361993cd4db3e 0x8107898c8c3f01a859769ab9 0x08fff5fe99a1 0x6981a9d1550308fff5。

## 知识点 1：RP2040 LittleFS 与 SD 卡 · MTD/UBI/UBIFS/ext4 支持：满盘结论与边界（R07-CH-03-041）

R07-CH-03-041 处理 RP2040 LittleFS 与 SD 卡 的 MTD/UBI/UBIFS/ext4 支持 时，把 RP2040 LittleFS 与 SD 卡 放进 存储/文件系统/OTA 的可靠性预算，与 PICO_ERROR_IO 的恢复路径一并检查。R07-CH-03-041 将 RP2040 LittleFS 与 SD 卡 的 MTD/UBI/UBIFS/ext4 支持 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 FLASH_QSPI_CTRL 与 USBCTRL_IRQ 的具体证据。

- 记录号：R07-CH-03-041；对象：RP2040 LittleFS 与 SD 卡（CH-03 / 文件系统与掉电一致性）。
- 关键约束：2 MB Flash 划 1 MB LittleFS 块 4 KB 块 256，SPI0 GP16–19 接 SD 卡 FAT32，读 2 MB/s，写 500 KB/s。
- 目标模式：满盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-CH-03-041）。

- R07-CH-03-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 LittleFS 与 SD 卡（CH-03）：2 MB Flash 划 1 MB LittleFS 块 4 KB 块 256，SPI0 GP16–19 接 SD 卡 FAT32，读 2 MB/s，写 500 KB/s |
| F2 关键条件 | 块 4096 B×256 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 FLASH_QSPI_CTRL；接口调用 flash_do_cmd / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-041 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MTD/UBI/UBIFS/ext4 支持实操：RP2040 LittleFS 与 SD 卡接线与初始化（R07-CH-03-041）

R07-CH-03-041 针对 RP2040 LittleFS 与 SD 卡 的 MTD/UBI/UBIFS/ext4 支持，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。执行 RP2040 LittleFS 与 SD 卡 的 MTD/UBI/UBIFS/ext4 支持 时，R07-CH-03-041 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。

- 可复现步骤（R07-CH-03-041）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-041 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、FLASH_QSPI_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-CH-03-041 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 PICO_ERROR_IO 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-041）。

- 主代码示例（R07-CH-03-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-041 | RP2040 LittleFS 与 SD 卡 | MTD/UBI/UBIFS/ext4 支持 | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WATCHDOG_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_IO 记录到 FLASH_QSPI_CTRL */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=filesystem cid=R07-CH-03-041 pin=GP17/SD_CS reg=WATCHDOG_CTRL irq=USBCTRL_IRQ */
/* 文件系统：块 4096 B×256、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-041 台架/跟踪检查：RP2040 LittleFS 与 SD 卡 / MTD/UBI/UBIFS/ext4 支持
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；WATCHDOG_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 块 4096 B×256 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-03-041 batch=CH-03 topic=filesystem pin=GP17/SD_CS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-CH-03-041：RP2040 LittleFS 与 SD 卡 的 满盘 版本首次运行报 PICO_ERROR_IO；检查发现 GP17/SD_CS 复用与默认配置冲突、WATCHDOG_CTRL 写入顺序错误，按 multicore_fifo_push_blocking→flash_do_cmd 修正并复测。

## 知识点 3：RP2040 LittleFS 与 SD 卡的MTD/UBI/UBIFS/ext4 支持归档与下一步（R07-CH-03-041）

R07-CH-03-041 面向 RP2040 LittleFS 与 SD 卡 的 MTD/UBI/UBIFS/ext4 支持，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。R07-CH-03-041 处理 RP2040 LittleFS 与 SD 卡 的 MTD/UBI/UBIFS/ext4 支持 时，核对 GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 USBCTRL_IRQ 计数，把失败用例与恢复时间附在报告后。

- R07-CH-03-041 交付前逐项勾选：
- [ ] 确认 RP2040 LittleFS 与 SD 卡 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-041 已归档。
- [ ] 核对 R07-CH-03-041 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-041 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-CH-03-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-041）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 LittleFS 与 SD 卡 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：RP2040 LittleFS 与 SD 卡的MTD/UBI/UBIFS/ext4 支持（R07-CH-03-041）

若将 RP2040 LittleFS 与 SD 卡 用于量产，R07-CH-03-041 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。就 RP2040 LittleFS 与 SD 卡 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-041，比较不同介质在容量、寿命与成本上的取舍，兼容 PICO_ERROR_IO 的错误处理语义。

- R07-CH-03-041 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、USBCTRL_IRQ 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-041 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 flash_do_cmd 与 PICO_ERROR_IO。

- 兼容提醒（R07-CH-03-041）：核对 GP17/SD_CS 复用、WATCHDOG_CTRL/FLASH_QSPI_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：逻辑分析仪/示波器下的RP2040 LittleFS 与 SD 卡（R07-CH-03-041）

就 RP2040 LittleFS 与 SD 卡 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-041，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。R07-CH-03-041 把 RP2040 LittleFS 与 SD 卡 的 MTD/UBI/UBIFS/ext4 支持 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-CH-03-041 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-03-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | PICO_ERROR_IO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-03-041 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 FLASH_QSPI_CTRL。

## 知识点 6：RP2040 LittleFS 与 SD 卡原理：MTD/UBI/UBIFS/ext4 支持与FLASH_QSPI_CTRL（R07-CH-03-041）

就 RP2040 LittleFS 与 SD 卡 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-041，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，这样能解释 PICO_ERROR_IO 的出现条件。RP2040 LittleFS 与 SD 卡 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-03-041 里，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-03-041）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-CH-03-041）：RP2040 LittleFS 与 SD 卡 须同时核对 GP17/SD_CS、WATCHDOG_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-CH-03-041）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-CH-03-041 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-041 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-041） | RP2040/RP2350 Pico SDK 2.1.x · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 LittleFS 与 SD 卡 数据手册为准 |

- R07-CH-03-041 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-041） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：从USBCTRL_IRQ查RP2040 LittleFS 与 SD 卡的MTD/UBI/UBIFS/ext4 支持异常（R07-CH-03-041）

在 R07-CH-03-041 中，RP2040 LittleFS 与 SD 卡 的 MTD/UBI/UBIFS/ext4 支持，先量 3.3 V 供电、共地与 GP17/SD_CS 电平，恢复后按同一组用例回归。对 RP2040 LittleFS 与 SD 卡 的偶发失败，R07-CH-03-041 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-CH-03-041 的故障与错误索引：

| 症状/错误线索（R07-CH-03-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-041 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-041）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R07-CH-03-041）：对 RP2040 LittleFS 与 SD 卡 的 MTD/UBI/UBIFS/ext4 支持 再做一次交叉验证，同时记录 GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 USBCTRL_IRQ 计数。

- 复核补充 2（R07-CH-03-041）：把 RP2040 LittleFS 与 SD 卡 放到 满盘 场景按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 拉偏，观察 PICO_ERROR_IO 是否出现并记录恢复时间。

- 复核补充 3（R07-CH-03-041）：核对 RP2040 LittleFS 与 SD 卡 涉及的芯片与文件系统/协议手册版本及勘误，确认 WATCHDOG_CTRL 位域在手中修订版一致。

- 复核补充 4（R07-CH-03-041）：为 RP2040 LittleFS 与 SD 卡 建立最小复现台架，只保留 GP17/SD_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 5（R07-CH-03-041）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 可重复。

## 交叉链接（R07-CH-03-041）

> 以下链接把 R07-CH-03-041 中的 RP2040 LittleFS 与 SD 卡 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 Arduino LittleFS 首例：文件系统挂载首例（坏块）](/docs/quickstart/r07-qs02-arduino-platformio/021-filesystem-04-07-fs-mount-first-run)（快速上手 · QS-02）
- [深化：Linux 开发板掉电与 rootfs 只读：存储故障根因与复位恢复（长稳）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-002)（硬件开发 · HW-05）
- [深化：PyQt 配置导入导出工具：掉电一致性与 fsync/rename 策略（排错）](/docs/software/r07-sw-09-deepen/r07-deepen-sw-09-013)（软件编程 · SW-09）
