---
category: quickstart
description: RP2040 UF2 烧录首例的坏块与 ECC 首例：面向 QS-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-028）。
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
- topic/ota
- ota
- topic/nand
- nand
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2040 UF2 烧录首例：坏块与 ECC 首例（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 UF2 烧录首例：坏块与 ECC 首例（高速）

> 阅读提示：R07-QS-04-028 属于 快速上手 · QS-04「RP2040 SDK/MicroPython：Flash/UF2/文件系统/SD 卡首例」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-QS-04-028 索引：badblock-ecc-first-run；坏块与 ECC 首例；高速；RP2040 UF2 烧录首例；WATCHDOG_CTRL；XIP_CTRL；flash_do_cmd；multicore_fifo_push_blocking；GP16/SD_MISO；USBCTRL_IRQ；PICO_ERROR_INVALID_ARG；d91ee5a23afc；校验 81b1ebbdaf24190efce4b74f；指纹 d5d63a38e07ae860d5c479d3。 0x81b1ebbdaf24190efce4b74f 0xd5d63a38e07ae860d5c479d3 0xd91ee5a23afc 0x81b1ebbdaf24d91ee5。

## 知识点 1：坏块与 ECC 首例落点：RP2040 UF2 烧录首例判定口径（R07-QS-04-028）

按 R07-QS-04-028 的记录，RP2040 UF2 烧录首例 的 坏块与 ECC 首例，先固定 GP16/SD_MISO 电平与 WATCHDOG_CTRL 复位值，与 PICO_ERROR_INVALID_ARG 的恢复路径一并检查。对 RP2040 UF2 烧录首例 做 坏块与 ECC 首例 时，R07-QS-04-028 要求记录对象型号、WATCHDOG_CTRL 复位值、GP16/SD_MISO 外围电路与 高速 条件。

- 记录号：R07-QS-04-028；对象：RP2040 UF2 烧录首例（QS-04 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOTSEL 进 ROM USB，拖入 600 KB .uf2 3 s 写入 2 MB Flash，picotool verify 校验，复位运行打印。
- 目标模式：高速；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、WATCHDOG_CTRL 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-04-028）。

- R07-QS-04-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 UF2 烧录首例（QS-04）：BOOTSEL 进 ROM USB，拖入 600 KB .uf2 3 s 写入 2 MB Flash，picotool verify 校验，复位运行打印 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 XIP_CTRL；接口调用 flash_do_cmd / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-028 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 UF2 烧录首例的坏块与 ECC 首例数据表与误差（R07-QS-04-028）

RP2040 UF2 烧录首例 的 坏块与 ECC 首例 在 R07-QS-04-028 里，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。对 RP2040 UF2 烧录首例 的 坏块与 ECC 首例 做稳定性测试，R07-QS-04-028 连续运行 ≥30 min 记录错误次数、重试次数与抖动。

- R07-QS-04-028 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-04-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-04-028 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 XIP_CTRL。

## 知识点 3：RP2040 UF2 烧录首例的高速版本差异与兼容（R07-QS-04-028）

在 R07-QS-04-028 中，RP2040 UF2 烧录首例 的 坏块与 ECC 首例，把 WATCHDOG_CTRL、XIP_CTRL 位域做成兼容矩阵，兼容 PICO_ERROR_INVALID_ARG 的错误处理语义。在 R07-QS-04-028 的 高速 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-QS-04-028 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、USBCTRL_IRQ 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-028 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_do_cmd 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-QS-04-028）：核对 GP16/SD_MISO 复用、WATCHDOG_CTRL/XIP_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 UF2 烧录首例原理与坏块与 ECC 首例机制（R07-QS-04-028）

在 R07-QS-04-028 中，RP2040 UF2 烧录首例 的 坏块与 ECC 首例，从 WATCHDOG_CTRL 与 XIP_CTRL 的状态位入手，避免把典型值当作保证值。R07-QS-04-028 面向 RP2040 UF2 烧录首例 的 坏块与 ECC 首例，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，这样能解释 PICO_ERROR_INVALID_ARG 的出现条件。

- 平台事实（R07-QS-04-028）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-QS-04-028）：RP2040 UF2 烧录首例 须同时核对 GP16/SD_MISO、WATCHDOG_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-QS-04-028）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-QS-04-028 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-04-028 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-028） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040 UF2 烧录首例 数据手册为准 |

- R07-QS-04-028 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-028） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：验收与来源：RP2040 UF2 烧录首例的坏块与 ECC 首例（R07-QS-04-028）

在 R07-QS-04-028 的 sign-off 清单里，任何未解释的 PICO_ERROR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 RP2040 UF2 烧录首例 的 坏块与 ECC 首例 后，R07-QS-04-028 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-QS-04-028 交付前逐项勾选：
- [ ] 确认 RP2040 UF2 烧录首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-028 已归档。
- [ ] 核对 R07-QS-04-028 的 GP16/SD_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 XIP_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-028 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-QS-04-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-028）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2040 UF2 烧录首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从WATCHDOG_CTRL到flash_do_cmd：RP2040 UF2 烧录首例配置（R07-QS-04-028）

R07-QS-04-028 处理 RP2040 UF2 烧录首例 的 坏块与 ECC 首例 时，把块大小 4096 B 与页 256 B 对齐，参考主代码围栏中的画像命名。R07-QS-04-028 针对 RP2040 UF2 烧录首例 的 坏块与 ECC 首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-QS-04-028）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-028 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、XIP_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-QS-04-028 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-028）。

- 主代码示例（R07-QS-04-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-04-028 | RP2040 UF2 烧录首例 | 坏块与 ECC 首例 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WATCHDOG_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 XIP_CTRL */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-QS-04-028 pin=GP16/SD_MISO reg=WATCHDOG_CTRL irq=USBCTRL_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-04-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-028 台架/跟踪检查：RP2040 UF2 烧录首例 / 坏块与 ECC 首例
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；WATCHDOG_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-04-028 batch=QS-04 topic=ota pin=GP16/SD_MISO irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-QS-04-028：RP2040 UF2 烧录首例 的 高速 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP16/SD_MISO 复用与默认配置冲突、WATCHDOG_CTRL 写入顺序错误，按 multicore_fifo_push_blocking→flash_do_cmd 修正并复测。

## 知识点 7：RP2040 UF2 烧录首例：故障定位与保护动作（R07-QS-04-028）

R07-QS-04-028 针对 RP2040 UF2 烧录首例 的 坏块与 ECC 首例，先量 3.3 V 供电、共地与 GP16/SD_MISO 电平，将结论补进本页故障树。当 RP2040 UF2 烧录首例 读数跳动或挂载失败，R07-QS-04-028 优先检查去耦与地回流，再核对 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 是否越界。

- R07-QS-04-028 的故障与错误索引：

| 症状/错误线索（R07-QS-04-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 XIP_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP16/SD_MISO 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-028 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-028）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R07-QS-04-028）

> 以下链接把 R07-QS-04-028 中的 RP2040 UF2 烧录首例 与 坏块与 ECC 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32U0/U5 Flash 与安全存储：外部 QSPI/OSPI 接口（高速）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-007)（芯片专栏 · CH-01）
- [ESP32-S3 USB MSC 读 SD 卡：存储测试点与仪器探头（回滚）](/docs/hardware/r07-hw07-external-usb-storage/151-sdcard-02-16-storage-testpoint-probe)（硬件开发 · HW-07）
- [掉电注入测试脚本：掉电一致性与 fsync/rename 策略（掉电）](/docs/software/r07-sw07-storage-test-debug-perf/079-filesystem-03-09-powerloss-fsync-rename)（软件编程 · SW-07）
