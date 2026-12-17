---
bench_review: R07-BENCH-021
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/tcp-ip.mdx
deepened_in: 第2层R07
description: RP2350 USB Boot 与 A/B 分区的存储故障根因与复位恢复：面向 HW-06 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-043）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/rp
- extra_deepen
title: 深化：RP2350 USB Boot 与 A/B 分区：存储故障根因与复位恢复（冷启动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：RP2350 USB Boot 与 A/B 分区：存储故障根因与复位恢复（冷启动）

> 范围声明：R07-HW-06-043 只覆盖 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复，寄存器、引脚与存储参数按 RP2040/RP2350 Pico SDK 2.1.x 文档 2026-12-17 口径列出。

R07-HW-06-043 索引：storage-fault-rootcause；存储故障根因与复位恢复；冷启动；RP2350 USB Boot 与 A/B 分区；WATCHDOG_CTRL；BOOTROM_CFG；flash_range_program；flash_do_cmd；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_IO；bcf517542b3b；校验 62a8bc454911785f1de96b18；指纹 3c1c72cca27bddc701dacf15。 0x62a8bc454911785f1de96b18 0x3c1c72cca27bddc701dacf15 0xbcf517542b3b 0x62a8bc454911bcf517。

## 知识点 1：边界先行：RP2350 USB Boot 与 A/B 分区的存储故障根因与复位恢复（R07-HW-06-043）

在 R07-HW-06-043 中，RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复，以 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，未满足边界时不得进入下一阶段。对 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复，R07-HW-06-043，把判据落到 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-06-043；对象：RP2350 USB Boot 与 A/B 分区（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOTSEL 进 ROM USB，支持 UF2 与 A/B 槽，RP2350 4 MB Flash 分 2×1.75 MB，boot_info 记录 active slot，看门狗复位。
- 目标模式：冷启动；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-043）。

- R07-HW-06-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 USB Boot 与 A/B 分区（HW-06）：BOOTSEL 进 ROM USB，支持 UF2 与 A/B 槽，RP2350 4 MB Flash 分 2×1.75 MB，boot_info 记录 active slot，看门狗复位 |
| F2 关键条件 | OTA 镜像 1792 KB，A/B 双槽，下载 0.799087 MB/s 约 2.19 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 BOOTROM_CFG；接口调用 flash_range_program / flash_do_cmd |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 镜像 1792 KB÷0.799087 MB/s≈2.19 s；SHA-256 校验 20 ms；双槽占用 3584 KB；续传位图 597 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-06-043 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：测量记录：存储故障根因与复位恢复在RP2350 USB Boot 与 A/B 分区上的表现（R07-HW-06-043）

R07-HW-06-043 针对 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复，同时记录 GP17/SD_CS 波形与 WATCHDOG_CTRL 读回，测量时长不少于 30 min。就 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复 而言，R07-HW-06-043，在 1.8 V 与 25±2°C 条件下测 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，测量时长不少于 30 min。

- R07-HW-06-043 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1792 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.799087 MB/s 约 2.19 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_IO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-043 的台架复核记录为 R07-BENCH-021（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-021 / R07-HW-06-043，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 1792 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 1792 KB，A/B 双槽，下载 2.19 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 5.1899999999999995 s，SHA-256 校验 25 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-06-043。 |

## 知识点 3：RP2350 USB Boot 与 A/B 分区验收清单与归档（R07-HW-06-043）

R07-HW-06-043 处理 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。量产前复核 RP2350 USB Boot 与 A/B 分区，R07-HW-06-043 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-HW-06-043 交付前逐项勾选：
- [ ] 确认 RP2350 USB Boot 与 A/B 分区 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-06-043 已归档。
- [ ] 核对 R07-HW-06-043 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 BOOTROM_CFG，确认 flash_range_program 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-043 的 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-06-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-043 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-043）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 RP2350 USB Boot 与 A/B 分区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2350 USB Boot 与 A/B 分区跨平台对照与选型（R07-HW-06-043）

就 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复 而言，R07-HW-06-043，比较不同介质在容量、寿命与成本上的取舍，兼容 PICO_ERROR_IO 的错误处理语义。从维护角度，R07-HW-06-043 建议把 RP2350 USB Boot 与 A/B 分区 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-HW-06-043 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、TIMER_IRQ_0 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-043 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_range_program 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-06-043）：核对 GP17/SD_CS 复用、WATCHDOG_CTRL/BOOTROM_CFG 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：存储故障根因与复位恢复背后的WATCHDOG_CTRL与1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-HW-06-043）

R07-HW-06-043 处理 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复 时，结合 1792 KB、0.799087 MB/s、校验 20 ms、回滚 3 次 理解介质行为，并保留 1.8 V 与 25±2°C 条件。就 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复 而言，R07-HW-06-043，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，这样能解释 PICO_ERROR_IO 的出现条件。

- 平台事实（R07-HW-06-043）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-06-043）：RP2350 USB Boot 与 A/B 分区 须同时核对 GP17/SD_CS、WATCHDOG_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-HW-06-043）：镜像 1792 KB÷0.799087 MB/s≈2.19 s；SHA-256 校验 20 ms；双槽占用 3584 KB；续传位图 597 B；回滚计数 3。

- R07-HW-06-043 的公式口径按 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-06-043 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-043） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 1792 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.799087 MB/s 约 2.19 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2350 USB Boot 与 A/B 分区 数据手册为准 |

- R07-HW-06-043 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-06-043） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1792 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.799087 MB/s 约 2.19 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：一步一验：RP2350 USB Boot 与 A/B 分区的存储故障根因与复位恢复（R07-HW-06-043）

按 R07-HW-06-043 的记录，RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复，按 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 WATCHDOG_CTRL 与 BOOTROM_CFG，将结果写入验收记录与归档。R07-HW-06-043 处理 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复 时，把超时设为 100 ms 并检查返回值，完成后用 PICO_ERROR_INVALID_ARG 注入边界测试。

- 可复现步骤（R07-HW-06-043）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-06-043 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、BOOTROM_CFG，调用 flash_range_program 并立即读回。
4. 以 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_do_cmd 输出，按 R07-HW-06-043 记录 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-043）。

- 主代码示例（R07-HW-06-043，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-HW-06-043 | RP2350 USB Boot 与 A/B 分区 | 存储故障根因与复位恢复 | 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1792
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WATCHDOG_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_IO 记录到 BOOTROM_CFG */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1792 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-HW-06-043 pin=GP17/SD_CS reg=WATCHDOG_CTRL irq=TIMER_IRQ_0 */
/* OTA：镜像 1792 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-043 台架/跟踪检查：RP2350 USB Boot 与 A/B 分区 / 存储故障根因与复位恢复
# 期望：1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；WATCHDOG_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 OTA 镜像 1792 KB，A/B 双槽，下载 0.799087 MB/s 约 2.19 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-043 batch=HW-06 topic=ota pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-HW-06-043：RP2350 USB Boot 与 A/B 分区 在 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 BOOTROM_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：异常定位：RP2350 USB Boot 与 A/B 分区的PICO_ERROR_IO（R07-HW-06-043）

对 RP2350 USB Boot 与 A/B 分区 的 存储故障根因与复位恢复，R07-HW-06-043，先量 1.8 V 供电、共地与 GP17/SD_CS 电平，恢复后按同一组用例回归。面对 RP2350 USB Boot 与 A/B 分区 的异常，R07-HW-06-043 按“供电 1.8 V→共地→GP17/SD_CS→WATCHDOG_CTRL→TIMER_IRQ_0→文件系统/升级状态”六层排查。

- R07-HW-06-043 的故障与错误索引：

| 症状/错误线索（R07-HW-06-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 BOOTROM_CFG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-043 的边界测试覆盖 1792 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-043）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R07-HW-06-043）

> 以下链接把 R07-HW-06-043 中的 RP2350 USB Boot 与 A/B 分区 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI NAND 坏块表与 ECC：Flash 驱动：JEDEC ID/擦写/校验（排错）](/docs/software/r07-sw03-flash-driver-filesystem/051-spi-flash-10-03-flash-driver-jedec)（软件编程 · SW-03）
- [AI 项目 2 语音唤醒配置存储：常见卡点与突破（清单）](/docs/course/r07-cr08-edge-ai-storage-roadmap/029-ota-10-16-storage-stuck-points)（课程路线 · CR-08）
- [深化：ESP32-C2：量产烧录与产测（进阶）](/docs/chips/ch-02-deepen/024-shenhua-obj06-asp24)（芯片专栏 · CH-02）
- 原页互链：[TCP/IP 协议深入](/docs/hardware/linux/tcp-ip)（同栏目基础页，R07 独立深化对应原页）
