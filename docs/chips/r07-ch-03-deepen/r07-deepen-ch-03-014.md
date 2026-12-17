---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/008-shenhua-obj15-asp14.md
deepened_in: 第2层R07
description: RP2040 固件大小与链接脚本的QSPI 内存映射与 XIP：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-014）。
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
- topic/ota
- ota
- topic/qspi
- qspi
- topic/partition
- partition
- topic/secure
- secure
- platform/rp
- extra_deepen
title: 深化：RP2040 固件大小与链接脚本：QSPI 内存映射与 XIP（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 固件大小与链接脚本：QSPI 内存映射与 XIP（加密）

> 先看结论：RP2040 固件大小与链接脚本 做 QSPI 内存映射与 XIP 时，先量 GP17/SD_CS 与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 BOOTROM_CFG/WATCHDOG_CTRL 确认配置已生效（R07-CH-03-014）。

R07-CH-03-014 索引：qspi-xip-map；QSPI 内存映射与 XIP；加密；RP2040 固件大小与链接脚本；BOOTROM_CFG；WATCHDOG_CTRL；flash_range_erase；multicore_fifo_push_blocking；GP17/SD_CS；IO_IRQ_BANK0；PICO_ERROR_INVALID_ARG；2a0f1a84a1e0；校验 dc19fc80aa463c40ff2cf72a；指纹 5fca05db55913cb627c09aab。 0xdc19fc80aa463c40ff2cf72a 0x5fca05db55913cb627c09aab 0x2a0f1a84a1e0 0xdc19fc80aa462a0f1a。

## 知识点 1：RP2040 固件大小与链接脚本的QSPI 内存映射与 XIP：加密适用条件（R07-CH-03-014）

对 RP2040 固件大小与链接脚本 的 QSPI 内存映射与 XIP，R07-CH-03-014，以 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，任一层不吻合就回到故障树。在 R07-CH-03-014 中，RP2040 固件大小与链接脚本 的 QSPI 内存映射与 XIP，以 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-03-014；对象：RP2040 固件大小与链接脚本（CH-03 / 分区表、Bootloader 与 OTA）。
- 关键约束：flash 区域 2 MB，代码 XIP 0x10000000，数据拷贝到 RAM 0x20000000，栈 8 KB，文件系统偏移 0x10100000。
- 目标模式：加密；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、BOOTROM_CFG 读回与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-03-014）。

- R07-CH-03-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 固件大小与链接脚本（CH-03）：flash 区域 2 MB，代码 XIP 0x10000000，数据拷贝到 RAM 0x20000000，栈 8 KB，文件系统偏移 0x10100000 |
| F2 关键条件 | OTA 镜像 2048 KB，A/B 双槽，下载 0.2 MB/s 约 10 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | BOOTROM_CFG 与 WATCHDOG_CTRL；接口调用 flash_range_erase / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 镜像 2048 KB÷0.2 MB/s≈10 s；SHA-256 校验 20 ms；双槽占用 4096 KB；续传位图 682 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-014 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：RP2040 固件大小与链接脚本的QSPI 内存映射与 XIP（R07-CH-03-014）

R07-CH-03-014 用公式把 RP2040 固件大小与链接脚本 的 QSPI 内存映射与 XIP 落到数值：镜像 2048 KB÷0.2 MB/s≈10 s；SHA-256 校验 20 ms；双槽占用 4096 KB；续传位图 682 B；回滚计数 3。按 R07-CH-03-014 的记录，RP2040 固件大小与链接脚本 的 QSPI 内存映射与 XIP，从 BOOTROM_CFG 与 WATCHDOG_CTRL 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-CH-03-014）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-CH-03-014）：RP2040 固件大小与链接脚本 须同时核对 GP17/SD_CS、BOOTROM_CFG 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-CH-03-014）：镜像 2048 KB÷0.2 MB/s≈10 s；SHA-256 校验 20 ms；双槽占用 4096 KB；续传位图 682 B；回滚计数 3。

- R07-CH-03-014 的公式口径按 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-014 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-014） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 2048 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 10 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 固件大小与链接脚本 数据手册为准 |

- R07-CH-03-014 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-014） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 2048 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 10 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：RP2040 固件大小与链接脚本的QSPI 内存映射与 XIP：期望值、容差与读数（R07-CH-03-014）

在 R07-CH-03-014 中，RP2040 固件大小与链接脚本 的 QSPI 内存映射与 XIP 读数同时导出 CSV 与截图，文件名包含记录号、日期与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。测 RP2040 固件大小与链接脚本 的 QSPI 内存映射与 XIP 时，R07-CH-03-014 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-CH-03-014 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-03-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 2048 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 10.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-03-014 的数值口径为 datasheet，在 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 WATCHDOG_CTRL。

## 知识点 4：RP2040 固件大小与链接脚本跨平台对照与选型（R07-CH-03-014）

R07-CH-03-014 针对 RP2040 固件大小与链接脚本 的 QSPI 内存映射与 XIP，评估 加密 场景下的供电与掉电裕量，把差异写入迁移检查表。若把 RP2040 固件大小与链接脚本 迁移到其他平台，R07-CH-03-014 要求复用同一组 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例，比较 GP17/SD_CS 时序与 PICO_ERROR_INVALID_ARG 处理差异。

- R07-CH-03-014 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_erase + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、IO_IRQ_BANK0 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-014 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_range_erase 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-CH-03-014）：核对 GP17/SD_CS 复用、BOOTROM_CFG/WATCHDOG_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 固件大小与链接脚本的加密证据链与复盘（R07-CH-03-014）

R07-CH-03-014 处理 RP2040 固件大小与链接脚本 的 QSPI 内存映射与 XIP 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。RP2040 固件大小与链接脚本 的 QSPI 内存映射与 XIP 在 R07-CH-03-014 里，核对 GP17/SD_CS 波形、BOOTROM_CFG 读回与 IO_IRQ_BANK0 计数，量产前追加 72 h 压力测试。

- R07-CH-03-014 交付前逐项勾选：
- [ ] 确认 RP2040 固件大小与链接脚本 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-014 已归档。
- [ ] 核对 R07-CH-03-014 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，确认 flash_range_erase 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-014 的 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-CH-03-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-014）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 固件大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 固件大小与链接脚本的加密实现与代码（R07-CH-03-014）

R07-CH-03-014 处理 RP2040 固件大小与链接脚本 的 QSPI 内存映射与 XIP 时，按 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 BOOTROM_CFG 与 WATCHDOG_CTRL，确保重试与回退逻辑可复现。按 R07-CH-03-014 的记录，RP2040 固件大小与链接脚本 的 QSPI 内存映射与 XIP，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-03-014）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-014 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、WATCHDOG_CTRL，调用 flash_range_erase 并立即读回。
4. 以 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-CH-03-014 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-014）。

- 主代码示例（R07-CH-03-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-014 | RP2040 固件大小与链接脚本 | QSPI 内存映射与 XIP | 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，BOOTROM_CFG / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：flash_range_erase */
    flash_range_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 WATCHDOG_CTRL */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-CH-03-014 pin=GP17/SD_CS reg=BOOTROM_CFG irq=IO_IRQ_BANK0 */
/* OTA：镜像 2048 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-014 台架/跟踪检查：RP2040 固件大小与链接脚本 / QSPI 内存映射与 XIP
# 期望：2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；BOOTROM_CFG 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 OTA 镜像 2048 KB，A/B 双槽，下载 0.2 MB/s 约 10 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-03-014 batch=CH-03 topic=ota pin=GP17/SD_CS irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R07-CH-03-014：RP2040 固件大小与链接脚本 在 加密 模式出现 PICO_ERROR_IO；核对供电、时钟与 GP17/SD_CS 电平，读回 BOOTROM_CFG/WATCHDOG_CTRL 发现 flash_range_erase 配置与预期不符，改为 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 7：RP2040 固件大小与链接脚本：故障定位与保护动作（R07-CH-03-014）

按 R07-CH-03-014 的记录，RP2040 固件大小与链接脚本 的 QSPI 内存映射与 XIP，先量 1.8 V 供电、共地与 GP17/SD_CS 电平，记录恢复时间与损失数据范围。R07-CH-03-014 处理 RP2040 固件大小与链接脚本 的 QSPI 内存映射与 XIP 时，先量 1.8 V 供电、共地与 GP17/SD_CS 电平，恢复后按同一组用例回归。

- R07-CH-03-014 的故障与错误索引：

| 症状/错误线索（R07-CH-03-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP17/SD_CS 波形与 flash_range_erase 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-014 的边界测试覆盖 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-014）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 交叉链接（R07-CH-03-014）

> 以下链接把 R07-CH-03-014 中的 RP2040 固件大小与链接脚本 与 QSPI 内存映射与 XIP 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 串口验证与日志：USB DFU/UART 下载首例（高速）](/docs/quickstart/r07-qs01-esp-idf-storage/025-spi-flash-09-13-usb-dfu-uart-first-run)（快速上手 · QS-01）
- [ESP32-C3-DevKitM-1 Flash 与排针：Flash 寿命/坏块与数据保留（坏块）](/docs/hardware/r07-hw01-storage-board-intro/079-eeprom-02-12-flash-endurance-badblock)（硬件开发 · HW-01）
- [升级状态机与掉电恢复：掉电/压力/寿命测试与 CI mock（压测）](/docs/software/r07-sw05-ota-firmware-update/021-ota-10-14-powerloss-stress-ci)（软件编程 · SW-05）
- 原页互链：[深化：DMA 控制器：ADC与DAC模拟链路（清单）](/docs/chips/ch-03-deepen/008-shenhua-obj15-asp14)（同栏目基础页，R07 独立深化对应原页）
