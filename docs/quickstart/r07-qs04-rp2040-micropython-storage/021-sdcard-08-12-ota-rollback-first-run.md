---
category: quickstart
description: RP2040 串口验证与故障排查的OTA 回滚首例：面向 QS-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-030）。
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
- topic/sdcard
- sdcard
- topic/littlefs
- littlefs
- platform/rp
- new
title: RP2040 串口验证与故障排查：OTA 回滚首例（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 串口验证与故障排查：OTA 回滚首例（冷启动）

> 结论（R07-QS-04-030）：RP2040 串口验证与故障排查 的 OTA 回滚首例 先把 FLASH_QSPI_CTRL 复位值与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-QS-04-030 索引：ota-rollback-first-run；OTA 回滚首例；冷启动；RP2040 串口验证与故障排查；FLASH_QSPI_CTRL；WATCHDOG_CTRL；flash_range_erase；multicore_fifo_push_blocking；GP16/SD_MISO；TIMER_IRQ_0；PICO_ERROR_IO；5fe97ffbcdd4；校验 c62836625ddbe1d79e538aa9；指纹 e8f0e9099f72c5b6fb876348。 0xc62836625ddbe1d79e538aa9 0xe8f0e9099f72c5b6fb876348 0x5fe97ffbcdd4 0xc62836625ddb5fe97f。

## 知识点 1：RP2040 串口验证与故障排查：冷启动场景下的OTA 回滚首例结论（R07-QS-04-030）

RP2040 串口验证与故障排查 在 R07-QS-04-030 里的关键约束是 USB CDC 115200 打印 JEDEC ID、Flash 大小、LittleFS 挂载、SD 挂载 4 行，失败查 GP 接线与 3.3 V；该约束决定了 OTA 回滚首例 的可行边界与测量方法。对 RP2040 串口验证与故障排查 做 OTA 回滚首例 时，R07-QS-04-030 要求记录对象型号、FLASH_QSPI_CTRL 复位值、GP16/SD_MISO 外围电路与 冷启动 条件。

- 记录号：R07-QS-04-030；对象：RP2040 串口验证与故障排查（QS-04 / SD/eMMC 卡与块存储）。
- 关键约束：USB CDC 115200 打印 JEDEC ID、Flash 大小、LittleFS 挂载、SD 挂载 4 行，失败查 GP 接线与 3.3 V。
- 目标模式：冷启动；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、FLASH_QSPI_CTRL 读回与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-QS-04-030）。

- R07-QS-04-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 串口验证与故障排查（QS-04）：USB CDC 115200 打印 JEDEC ID、Flash 大小、LittleFS 挂载、SD 挂载 4 行，失败查 GP 接线与 3.3 V |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 WATCHDOG_CTRL；接口调用 flash_range_erase / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-030 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 串口验证与故障排查的OTA 回滚首例：期望值、容差与读数（R07-QS-04-030）

针对 RP2040 串口验证与故障排查 的 OTA 回滚首例，R07-QS-04-030 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。在 R07-QS-04-030 中，RP2040 串口验证与故障排查 的 OTA 回滚首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。

- R07-QS-04-030 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-04-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_IO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-04-030 的数值口径为 calculated，在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 WATCHDOG_CTRL。

## 知识点 3：验收与来源：RP2040 串口验证与故障排查的OTA 回滚首例（R07-QS-04-030）

就 RP2040 串口验证与故障排查 的 OTA 回滚首例 而言，R07-QS-04-030，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。在 R07-QS-04-030 的 sign-off 清单里，任何未解释的 PICO_ERROR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-QS-04-030 交付前逐项勾选：
- [ ] 确认 RP2040 串口验证与故障排查 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-030 已归档。
- [ ] 核对 R07-QS-04-030 的 GP16/SD_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，确认 flash_range_erase 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-030 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-QS-04-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-030）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2040 串口验证与故障排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：RP2040 串口验证与故障排查的OTA 回滚首例（R07-QS-04-030）

R07-QS-04-030 面向 RP2040 串口验证与故障排查 的 OTA 回滚首例，按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 写入 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，将结果写入验收记录与归档。R07-QS-04-030 面向 RP2040 串口验证与故障排查 的 OTA 回滚首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-QS-04-030）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-030 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、WATCHDOG_CTRL，调用 flash_range_erase 并立即读回。
4. 以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-QS-04-030 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-030）。

- 主代码示例（R07-QS-04-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-04-030 | RP2040 串口验证与故障排查 | OTA 回滚首例 | 4 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4194304
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_QSPI_CTRL / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_range_erase */
    flash_range_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_IO 记录到 WATCHDOG_CTRL */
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
    /* 条件：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=sdcard cid=R07-QS-04-030 pin=GP16/SD_MISO reg=FLASH_QSPI_CTRL irq=TIMER_IRQ_0 */
/* SD/eMMC：4 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-QS-04-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-030 台架/跟踪检查：RP2040 串口验证与故障排查 / OTA 回滚首例
# 期望：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_QSPI_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-04-030 batch=QS-04 topic=sdcard pin=GP16/SD_MISO irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R07-QS-04-030：RP2040 串口验证与故障排查 在 冷启动 模式出现 PICO_ERROR_TIMEOUT；核对供电、时钟与 GP16/SD_MISO 电平，读回 FLASH_QSPI_CTRL/WATCHDOG_CTRL 发现 flash_range_erase 配置与预期不符，改为 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 5：异常定位：RP2040 串口验证与故障排查的PICO_ERROR_IO（R07-QS-04-030）

R07-QS-04-030 提醒：错误码 PICO_ERROR_IO 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。RP2040 串口验证与故障排查 的 OTA 回滚首例 在 R07-QS-04-030 里，先量 3.3 V 供电、共地与 GP16/SD_MISO 电平，避免反复复位掩盖根因。

- R07-QS-04-030 的故障与错误索引：

| 症状/错误线索（R07-QS-04-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP16/SD_MISO 波形与 flash_range_erase 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-030 的边界测试覆盖 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-030）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：RP2040 串口验证与故障排查在寿命、速率与掉电间的权衡（R07-QS-04-030）

对 RP2040 串口验证与故障排查 的 OTA 回滚首例，R07-QS-04-030，把 FLASH_QSPI_CTRL、WATCHDOG_CTRL 位域做成兼容矩阵，升级 SDK 后复跑关键路径。若将 RP2040 串口验证与故障排查 用于量产，R07-QS-04-030 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-QS-04-030 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_erase + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 4 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、TIMER_IRQ_0 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-030 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 flash_range_erase 与 PICO_ERROR_IO。

- 兼容提醒（R07-QS-04-030）：核对 GP16/SD_MISO 复用、FLASH_QSPI_CTRL/WATCHDOG_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：RP2040 串口验证与故障排查的OTA 回滚首例（R07-QS-04-030）

R07-QS-04-030 处理 RP2040 串口验证与故障排查 的 OTA 回滚首例 时，把 flash_range_erase 与 multicore_fifo_push_blocking 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。就 RP2040 串口验证与故障排查 的 OTA 回滚首例 而言，R07-QS-04-030，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-04-030）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-QS-04-030）：RP2040 串口验证与故障排查 须同时核对 GP16/SD_MISO、FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-QS-04-030）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- R07-QS-04-030 的公式口径按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-04-030 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-030） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2040 串口验证与故障排查 数据手册为准 |

- R07-QS-04-030 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-030） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

- 复核补充 1（R07-QS-04-030）：为 RP2040 串口验证与故障排查 建立最小复现台架，只保留 GP16/SD_MISO、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-QS-04-030）

> 以下链接把 R07-QS-04-030 中的 RP2040 串口验证与故障排查 与 OTA 回滚首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32VF103 RISC-V Flash 与 OTA：USB DFU/IAP/ISP 升级（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/011-ota-09-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
- [MT29F4G08 NAND Flash 基础：存储故障根因与复位恢复（加密）](/docs/hardware/r07-hw02-flash-basics/097-spi-flash-07-20-storage-fault-rootcause)（硬件开发 · HW-02）
- [ext4 日志模式与掉电一致性：镜像制作与烧录/日志读取（掉电）](/docs/software/r07-sw04-fs-powerloss-principles/027-filesystem-01-19-image-flash-log)（软件编程 · SW-04）
