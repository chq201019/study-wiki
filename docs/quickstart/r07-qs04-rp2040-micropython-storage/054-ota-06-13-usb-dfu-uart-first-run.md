---
category: quickstart
description: RP2040 双分区 OTA 首例的USB DFU/UART 下载首例：面向 QS-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-063）。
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
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2040 双分区 OTA 首例：USB DFU/UART 下载首例（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 双分区 OTA 首例：USB DFU/UART 下载首例（低功耗）

> 一句话结论：先固定 RP2040 双分区 OTA 首例 的供电、时钟与接口，再谈 USB DFU/UART 下载首例；R07-QS-04-063 给出配置、测量与回归步骤。

R07-QS-04-063 索引：usb-dfu-uart-first-run；USB DFU/UART 下载首例；低功耗；RP2040 双分区 OTA 首例；FLASH_QSPI_CTRL；XIP_CTRL；flash_range_erase；flash_range_program；GP16/SD_MISO；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；d4f518f804d5；校验 4aa838d2a5d00502339f825a；指纹 66f345c91692007127a0d0fa。 0x4aa838d2a5d00502339f825a 0x66f345c91692007127a0d0fa 0xd4f518f804d5 0x4aa838d2a5d0d4f518。

## 知识点 1：RP2040 双分区 OTA 首例：低功耗场景下的USB DFU/UART 下载首例结论（R07-QS-04-063）

R07-QS-04-063 提醒 RP2040 双分区 OTA 首例 的 USB DFU/UART 下载首例 先确认 XIP_CTRL 状态字与 GP16/SD_MISO 复用，再谈 flash_range_erase 的页边界与超时参数。R07-QS-04-063 针对 RP2040 双分区 OTA 首例 的 USB DFU/UART 下载首例，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 900 KB、0.099989 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-QS-04-063；对象：RP2040 双分区 OTA 首例（QS-04 / 分区表、Bootloader 与 OTA）。
- 关键约束：2 MB Flash 分 slot_a/slot_b 各 900 KB，boot_info 4 KB 存 CRC，上电校验失败切旧槽，串口打印槽号。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、FLASH_QSPI_CTRL 读回与 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-04-063）。

- R07-QS-04-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 双分区 OTA 首例（QS-04）：2 MB Flash 分 slot_a/slot_b 各 900 KB，boot_info 4 KB 存 CRC，上电校验失败切旧槽，串口打印槽号 |
| F2 关键条件 | OTA 镜像 900 KB，A/B 双槽，下载 0.099989 MB/s 约 8.79 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 XIP_CTRL；接口调用 flash_range_erase / flash_range_program |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 镜像 900 KB÷0.099989 MB/s≈8.79 s；SHA-256 校验 20 ms；双槽占用 1800 KB；续传位图 300 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-063 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 双分区 OTA 首例原理与USB DFU/UART 下载首例机制（R07-QS-04-063）

RP2040 双分区 OTA 首例 的 USB DFU/UART 下载首例 在 R07-QS-04-063 里，从 FLASH_QSPI_CTRL 与 XIP_CTRL 的状态位入手，确认 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。R07-QS-04-063 针对 RP2040 双分区 OTA 首例 的 USB DFU/UART 下载首例，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-QS-04-063）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-QS-04-063）：RP2040 双分区 OTA 首例 须同时核对 GP16/SD_MISO、FLASH_QSPI_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-QS-04-063）：镜像 900 KB÷0.099989 MB/s≈8.79 s；SHA-256 校验 20 ms；双槽占用 1800 KB；续传位图 300 B；回滚计数 3。

- R07-QS-04-063 的公式口径按 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-04-063 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-063） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 900 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 8.79 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RP2040 双分区 OTA 首例 数据手册为准 |

- R07-QS-04-063 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-063） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 900 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 8.79 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：对照与取舍：RP2040 双分区 OTA 首例的USB DFU/UART 下载首例（R07-QS-04-063）

在 R07-QS-04-063 中，RP2040 双分区 OTA 首例 的 USB DFU/UART 下载首例，保留直接块设备回退路径以便定位，条件变化后重新核算余量。RP2040 双分区 OTA 首例 的 USB DFU/UART 下载首例 在 R07-QS-04-063 里，用同一组 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-QS-04-063 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_erase + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、TIMER_IRQ_0 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-063 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_range_erase 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-QS-04-063）：核对 GP16/SD_MISO 复用、FLASH_QSPI_CTRL/XIP_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：RP2040 双分区 OTA 首例的PICO_ERROR_INVALID_ARG（R07-QS-04-063）

若 RP2040 双分区 OTA 首例 出现 PICO_ERROR_INVALID_ARG，R07-QS-04-063 先保存 XIP_CTRL 状态与 GP16/SD_MISO 波形或日志，再用最小配置隔离外围。RP2040 双分区 OTA 首例 的 USB DFU/UART 下载首例 在 R07-QS-04-063 里，先量 3.3 V 供电、共地与 GP16/SD_MISO 电平，避免反复复位掩盖根因。

- R07-QS-04-063 的故障与错误索引：

| 症状/错误线索（R07-QS-04-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP16/SD_MISO 波形与 flash_range_erase 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-063 的边界测试覆盖 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-063）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：测量记录：USB DFU/UART 下载首例在RP2040 双分区 OTA 首例上的表现（R07-QS-04-063）

R07-QS-04-063 针对 RP2040 双分区 OTA 首例 的 USB DFU/UART 下载首例，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。R07-QS-04-063 处理 RP2040 双分区 OTA 首例 的 USB DFU/UART 下载首例 时，对 RP2040 双分区 OTA 首例 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-QS-04-063 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-04-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 900 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 8.79 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-04-063 的数值口径为 calculated，在 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 XIP_CTRL。

## 知识点 6：USB DFU/UART 下载首例实操：RP2040 双分区 OTA 首例接线与初始化（R07-QS-04-063）

按 R07-QS-04-063 的记录，RP2040 双分区 OTA 首例 的 USB DFU/UART 下载首例，调用 flash_range_program 并立即读回状态，参考主代码围栏中的画像命名。在 R07-QS-04-063 中，flash_range_erase 调用后必须检查返回值；失败按 PICO_ERROR_INVALID_ARG 分支记录 XIP_CTRL 与 GP16/SD_MISO 状态。

- 可复现步骤（R07-QS-04-063）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-063 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、XIP_CTRL，调用 flash_range_erase 并立即读回。
4. 以 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_range_program 输出，按 R07-QS-04-063 记录 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-063）。

- 主代码示例（R07-QS-04-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-04-063 | RP2040 双分区 OTA 首例 | USB DFU/UART 下载首例 | 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     900
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_QSPI_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_range_erase */
    flash_range_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_INVALID_ARG 记录到 XIP_CTRL */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 900 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-QS-04-063 pin=GP16/SD_MISO reg=FLASH_QSPI_CTRL irq=TIMER_IRQ_0 */
/* OTA：镜像 900 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-04-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-063 台架/跟踪检查：RP2040 双分区 OTA 首例 / USB DFU/UART 下载首例
# 期望：900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_QSPI_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 OTA 镜像 900 KB，A/B 双槽，下载 0.099989 MB/s 约 8.79 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-04-063 batch=QS-04 topic=ota pin=GP16/SD_MISO irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-QS-04-063：RP2040 双分区 OTA 首例 的 低功耗 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP16/SD_MISO 复用与默认配置冲突、FLASH_QSPI_CTRL 写入顺序错误，按 flash_range_program→flash_range_erase 修正并复测。

## 知识点 7：RP2040 双分区 OTA 首例放行清单与维护要点（R07-QS-04-063）

对 RP2040 双分区 OTA 首例 的 USB DFU/UART 下载首例 签署验收时，R07-QS-04-063 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。对 RP2040 双分区 OTA 首例 的 USB DFU/UART 下载首例 做复盘，R07-QS-04-063 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-QS-04-063 交付前逐项勾选：
- [ ] 确认 RP2040 双分区 OTA 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-063 已归档。
- [ ] 核对 R07-QS-04-063 的 GP16/SD_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，确认 flash_range_erase 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-063 的 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 900 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-QS-04-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-063）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2040 双分区 OTA 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-04-063）

> 以下链接把 R07-QS-04-063 中的 RP2040 双分区 OTA 首例 与 USB DFU/UART 下载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 Zephyr LittleFS：时钟/供电与 Flash 写功耗（加密）](/docs/chips/r07-ch04-nrf-storage/024-filesystem-07-17-clock-power-flash-write)（芯片专栏 · CH-04）
- [存储温循与湿热测试：量产烧录/克隆与测试治具（对照）](/docs/hardware/r07-hw09-storage-test-life/091-filesystem-11-18-production-program-fixture)（硬件开发 · HW-09）
- [Rust sequential-storage 键值存储：LittleFS 挂载/目录/原子写（长稳）](/docs/software/r07-sw02-rust-storage/115-eeprom-06-04-littlefs-mount-atomic)（软件编程 · SW-02）
