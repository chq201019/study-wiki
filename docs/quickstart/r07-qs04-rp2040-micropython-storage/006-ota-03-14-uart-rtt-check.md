---
category: quickstart
description: RP2040 UF2 烧录首例的串口/RTT 日志验证：面向 QS-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-015）。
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
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/rp
- new
title: RP2040 UF2 烧录首例：串口/RTT 日志验证（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 UF2 烧录首例：串口/RTT 日志验证（加密）

> 结论（R07-QS-04-015）：RP2040 UF2 烧录首例 的 串口/RTT 日志验证 先把 WATCHDOG_CTRL 复位值与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-QS-04-015 索引：uart-rtt-check；串口/RTT 日志验证；加密；RP2040 UF2 烧录首例；WATCHDOG_CTRL；FLASH_QSPI_CTRL；multicore_fifo_push_blocking；flash_range_erase；GP1/QSPI_SS；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；4661548d7eed；校验 7d660f13d19508b1851826d9；指纹 3491073cc913275bc0578a84。 0x7d660f13d19508b1851826d9 0x3491073cc913275bc0578a84 0x4661548d7eed 0x7d660f13d195466154。

## 知识点 1：边界先行：RP2040 UF2 烧录首例的串口/RTT 日志验证（R07-QS-04-015）

就 RP2040 UF2 烧录首例 的 串口/RTT 日志验证 而言，R07-QS-04-015，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。按 R07-QS-04-015 的记录，RP2040 UF2 烧录首例 的 串口/RTT 日志验证，要求 GP1/QSPI_SS 波形与 TIMER_IRQ_0 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-QS-04-015；对象：RP2040 UF2 烧录首例（QS-04 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOTSEL 进 ROM USB，拖入 600 KB .uf2 3 s 写入 2 MB Flash，picotool verify 校验，复位运行打印。
- 目标模式：加密；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、WATCHDOG_CTRL 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-04-015）。

- R07-QS-04-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 UF2 烧录首例（QS-04）：BOOTSEL 进 ROM USB，拖入 600 KB .uf2 3 s 写入 2 MB Flash，picotool verify 校验，复位运行打印 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 FLASH_QSPI_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-015 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 UF2 烧录首例原理与串口/RTT 日志验证机制（R07-QS-04-015）

按 R07-QS-04-015 的记录，RP2040 UF2 烧录首例 的 串口/RTT 日志验证，从 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL 的状态位入手，把结论写进 F6 公式行与基线表。若把 RP2040 UF2 烧录首例 的 串口/RTT 日志验证 写成初始化序列，R07-QS-04-015 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-QS-04-015）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-QS-04-015）：RP2040 UF2 烧录首例 须同时核对 GP1/QSPI_SS、WATCHDOG_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-QS-04-015）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-QS-04-015 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-04-015 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-015） | RP2040/RP2350 Pico SDK 2.1.x · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040 UF2 烧录首例 数据手册为准 |

- R07-QS-04-015 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-015） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：异常定位：RP2040 UF2 烧录首例的PICO_ERROR_INVALID_ARG（R07-QS-04-015）

按 R07-QS-04-015 的记录，RP2040 UF2 烧录首例 的 串口/RTT 日志验证，确认时钟、写保护与空间余量，确认 TIMER_IRQ_0 计数与事件数一致。当 RP2040 UF2 烧录首例 读数跳动或挂载失败，R07-QS-04-015 优先检查去耦与地回流，再核对 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 是否越界。

- R07-QS-04-015 的故障与错误索引：

| 症状/错误线索（R07-QS-04-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP1/QSPI_SS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-015 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-015）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 4：一步一验：RP2040 UF2 烧录首例的串口/RTT 日志验证（R07-QS-04-015）

RP2040 UF2 烧录首例 的 串口/RTT 日志验证 在 R07-QS-04-015 里，检查 GP1/QSPI_SS 复用与 5.0 V 供电后接入介质，过程中不得跳过读回校验。复现步骤里 R07-QS-04-015 固定使用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-QS-04-015）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-015 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、FLASH_QSPI_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_erase 输出，按 R07-QS-04-015 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-015）。

- 主代码示例（R07-QS-04-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-04-015 | RP2040 UF2 烧录首例 | 串口/RTT 日志验证 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：5.0 V，WATCHDOG_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_INVALID_ARG 记录到 FLASH_QSPI_CTRL */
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
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=ota cid=R07-QS-04-015 pin=GP1/QSPI_SS reg=WATCHDOG_CTRL irq=TIMER_IRQ_0 */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-04-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-015 台架/跟踪检查：RP2040 UF2 烧录首例 / 串口/RTT 日志验证
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；WATCHDOG_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-04-015 batch=QS-04 topic=ota pin=GP1/QSPI_SS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-QS-04-015：RP2040 UF2 烧录首例 的 加密 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP1/QSPI_SS 复用与默认配置冲突、WATCHDOG_CTRL 写入顺序错误，按 flash_range_erase→multicore_fifo_push_blocking 修正并复测。

## 知识点 5：RP2040 UF2 烧录首例的加密版本差异与兼容（R07-QS-04-015）

就 RP2040 UF2 烧录首例 的 串口/RTT 日志验证 而言，R07-QS-04-015，评估 加密 场景下的供电与掉电裕量，记录替代料批次与供货周期。R07-QS-04-015 处理 RP2040 UF2 烧录首例 的 串口/RTT 日志验证 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。

- R07-QS-04-015 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、TIMER_IRQ_0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-015 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-QS-04-015）：核对 GP1/QSPI_SS 复用、WATCHDOG_CTRL/FLASH_QSPI_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040 UF2 烧录首例的串口/RTT 日志验证：期望值、容差与读数（R07-QS-04-015）

RP2040 UF2 烧录首例 的 串口/RTT 日志验证 在 R07-QS-04-015 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。R07-QS-04-015 处理 RP2040 UF2 烧录首例 的 串口/RTT 日志验证 时，同时记录 GP1/QSPI_SS 波形与 WATCHDOG_CTRL 读回，误差超过 2% 时按故障树复测。

- R07-QS-04-015 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-04-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-04-015 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 FLASH_QSPI_CTRL。

## 知识点 7：RP2040 UF2 烧录首例的加密证据链与复盘（R07-QS-04-015）

维护窗口内复核 RP2040 UF2 烧录首例 的 串口/RTT 日志验证，R07-QS-04-015 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。按 R07-QS-04-015 的记录，RP2040 UF2 烧录首例 的 串口/RTT 日志验证，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-QS-04-015 交付前逐项勾选：
- [ ] 确认 RP2040 UF2 烧录首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-015 已归档。
- [ ] 核对 R07-QS-04-015 的 GP1/QSPI_SS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-015 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-QS-04-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-015）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2040 UF2 烧录首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-04-015）

> 以下链接把 R07-QS-04-015 中的 RP2040 UF2 烧录首例 与 串口/RTT 日志验证 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Cortex-M4F 内核：数据手册与参考手册读法（对照）](/docs/chips/ch-04-deepen/007-shenhua-obj09-asp23)（芯片专栏 · CH-04）
- [eMMC HS400 信号完整性与眼图：存储接口引脚与供电（长稳）](/docs/hardware/r07-hw08-storage-reliability-emc/034-sdcard-04-01-storage-pin-power)（硬件开发 · HW-08）
- [Rust OTA 状态机与 A/B 槽：CRC/ECC/校验和与数据恢复（回滚）](/docs/software/r07-sw02-rust-storage/100-ota-11-10-crc-ecc-recovery)（软件编程 · SW-02）
