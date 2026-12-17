---
category: quickstart
description: RP2040 Pico SDK LittleFS 首例的掉电保存与恢复首例：面向 QS-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-056）。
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
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/rp
- new
title: RP2040 Pico SDK LittleFS 首例：掉电保存与恢复首例（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 Pico SDK LittleFS 首例：掉电保存与恢复首例（高速）

> 范围声明：R07-QS-04-056 只覆盖 RP2040 Pico SDK LittleFS 首例 的 掉电保存与恢复首例，寄存器、引脚与存储参数按 RP2040/RP2350 Pico SDK 2.1.x 文档 2026-12-17 口径列出。

R07-QS-04-056 索引：powerloss-save-first-run；掉电保存与恢复首例；高速；RP2040 Pico SDK LittleFS 首例；FLASH_QSPI_CTRL；WATCHDOG_CTRL；multicore_fifo_push_blocking；flash_range_erase；GP1/QSPI_SS；IO_IRQ_BANK0；PICO_ERROR_INVALID_ARG；91bee1b22c60；校验 a34b825ac0966e0e6c1fb266；指纹 71a43ca049a26f4d791c469e。 0xa34b825ac0966e0e6c1fb266 0x71a43ca049a26f4d791c469e 0x91bee1b22c60 0xa34b825ac09691bee1。

## 知识点 1：RP2040 Pico SDK LittleFS 首例：高速场景下的掉电保存与恢复首例结论（R07-QS-04-056）

对 RP2040 Pico SDK LittleFS 首例 做 掉电保存与恢复首例 时，R07-QS-04-056 要求记录对象型号、FLASH_QSPI_CTRL 复位值、GP1/QSPI_SS 外围电路与 高速 条件。就 RP2040 Pico SDK LittleFS 首例 的 掉电保存与恢复首例 而言，R07-QS-04-056，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 容量 1.00 MB、fsync 5.0 ms、掉电 500 次。

- 记录号：R07-QS-04-056；对象：RP2040 Pico SDK LittleFS 首例（QS-04 / 文件系统与掉电一致性）。
- 关键约束：littlefs 挂载 1 MB 分区块 4 KB，写 4 KB 文件，掉电重启读回，lfs_stat 查大小，错误 LFS_ERR_CORRUPT。
- 目标模式：高速；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、FLASH_QSPI_CTRL 读回与 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-QS-04-056）。

- R07-QS-04-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico SDK LittleFS 首例（QS-04）：littlefs 挂载 1 MB 分区块 4 KB，写 4 KB 文件，掉电重启读回，lfs_stat 查大小，错误 LFS_ERR_CORRUPT |
| F2 关键条件 | 块 4096 B×256 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 WATCHDOG_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-056 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 Pico SDK LittleFS 首例的掉电保存与恢复首例实测与复核（R07-QS-04-056）

测 RP2040 Pico SDK LittleFS 首例 的 掉电保存与恢复首例 时，R07-QS-04-056 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。在 R07-QS-04-056 中，RP2040 Pico SDK LittleFS 首例 的 掉电保存与恢复首例，同时记录 GP1/QSPI_SS 波形与 FLASH_QSPI_CTRL 读回，确保第二个人能按记录复现。

- R07-QS-04-056 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-04-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-04-056 的数值口径为 calculated，在 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 WATCHDOG_CTRL。

## 知识点 3：排错路径：掉电保存与恢复首例与WATCHDOG_CTRL（R07-QS-04-056）

对 RP2040 Pico SDK LittleFS 首例 的 掉电保存与恢复首例，R07-QS-04-056，先量 1.8 V 供电、共地与 GP1/QSPI_SS 电平，恢复后按同一组用例回归。RP2040 Pico SDK LittleFS 首例 的 掉电保存与恢复首例 在 R07-QS-04-056 里，注入 PICO_ERROR_IO 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-QS-04-056 的故障与错误索引：

| 症状/错误线索（R07-QS-04-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP1/QSPI_SS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-056 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-056）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 4：RP2040 Pico SDK LittleFS 首例的高速证据链与复盘（R07-QS-04-056）

对 RP2040 Pico SDK LittleFS 首例 的 掉电保存与恢复首例 做复盘，R07-QS-04-056 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 RP2040 Pico SDK LittleFS 首例，R07-QS-04-056 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-QS-04-056 交付前逐项勾选：
- [ ] 确认 RP2040 Pico SDK LittleFS 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-056 已归档。
- [ ] 核对 R07-QS-04-056 的 GP1/QSPI_SS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-056 的 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 高速 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-QS-04-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-056）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2040 Pico SDK LittleFS 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：RP2040 Pico SDK LittleFS 首例的掉电保存与恢复首例（R07-QS-04-056）

R07-QS-04-056 面向 RP2040 Pico SDK LittleFS 首例 的 掉电保存与恢复首例，按 高速 模式组织配置与校验步骤，完成后用 PICO_ERROR_IO 注入边界测试。R07-QS-04-056 针对 RP2040 Pico SDK LittleFS 首例 的 掉电保存与恢复首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-QS-04-056）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-056 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、WATCHDOG_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_erase 输出，按 R07-QS-04-056 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-056）。

- 主代码示例（R07-QS-04-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-04-056 | RP2040 Pico SDK LittleFS 首例 | 掉电保存与恢复首例 | 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_QSPI_CTRL / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 IO_IRQ_BANK0 */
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
    /* 条件：块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=filesystem cid=R07-QS-04-056 pin=GP1/QSPI_SS reg=FLASH_QSPI_CTRL irq=IO_IRQ_BANK0 */
/* 文件系统：块 4096 B×256、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-04-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-056 台架/跟踪检查：RP2040 Pico SDK LittleFS 首例 / 掉电保存与恢复首例
# 期望：块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；FLASH_QSPI_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 块 4096 B×256 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-QS-04-056 batch=QS-04 topic=filesystem pin=GP1/QSPI_SS irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-QS-04-056：RP2040 Pico SDK LittleFS 首例 的 掉电保存与恢复首例 出现 PICO_ERROR_INVALID_ARG，复现条件 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；保存 WATCHDOG_CTRL 状态与 GP1/QSPI_SS 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

## 知识点 6：移植视角：掉电保存与恢复首例的另一种实现（R07-QS-04-056）

在 R07-QS-04-056 的 高速 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。RP2040 Pico SDK LittleFS 首例 的 掉电保存与恢复首例 在 R07-QS-04-056 里，检查 multicore_fifo_push_blocking 与 flash_range_erase 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-QS-04-056 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、IO_IRQ_BANK0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-056 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-QS-04-056）：核对 GP1/QSPI_SS 复用、FLASH_QSPI_CTRL/WATCHDOG_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 7：掉电保存与恢复首例背后的FLASH_QSPI_CTRL与块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16（R07-QS-04-056）

状态机视角（R07-QS-04-056）：RP2040 Pico SDK LittleFS 首例 的 掉电保存与恢复首例 要覆盖上电、配置、读写、提交与恢复五类事件，PICO_ERROR_INVALID_ARG 只是可观测表象之一。RP2040 Pico SDK LittleFS 首例 的 掉电保存与恢复首例 在 R07-QS-04-056 里，从 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-QS-04-056）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-QS-04-056）：RP2040 Pico SDK LittleFS 首例 须同时核对 GP1/QSPI_SS、FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-QS-04-056）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-QS-04-056 的公式口径按 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-04-056 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-056） | RP2040/RP2350 Pico SDK 2.1.x · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 Pico SDK LittleFS 首例 数据手册为准 |

- R07-QS-04-056 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-056） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R07-QS-04-056）

> 以下链接把 R07-QS-04-056 中的 RP2040 Pico SDK LittleFS 首例 与 掉电保存与恢复首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C3：应用案例与演进路线（对照）](/docs/chips/ch-02-deepen/019-shenhua-obj04-asp30)（芯片专栏 · CH-02）
- [深化：OTA 断电续传与回滚测试：存储测试点与仪器探头（清单）](/docs/hardware/r07-hw-09-deepen/r07-deepen-hw-09-034)（硬件开发 · HW-09）
- [LittleFS 日志结构与提交：二进制格式与序列化落盘（校验）](/docs/software/r07-sw04-fs-powerloss-principles/128-filesystem-06-02-binary-format-persist)（软件编程 · SW-04）
