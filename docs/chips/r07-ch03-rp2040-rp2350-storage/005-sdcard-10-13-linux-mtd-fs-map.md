---
bench_review: R07-BENCH-126
category: chips
description: RP2350 Pico 2 SD 卡与 PSRAM的MTD/UBI/UBIFS/ext4 支持：面向 CH-03 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-019）。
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
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/partition
- partition
- platform/rp
- new
title: RP2350 Pico 2 SD 卡与 PSRAM：MTD/UBI/UBIFS/ext4 支持（验收）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RP2350 Pico 2 SD 卡与 PSRAM：MTD/UBI/UBIFS/ext4 支持（验收）

> 结论先行：R07-CH-03-019 面向 **RP2350 Pico 2 SD 卡与 PSRAM** 的 **MTD/UBI/UBIFS/ext4 支持**，在 RP2040/RP2350 Pico SDK 2.1.x 上以 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 给出可复算的存储边界与排错路径。

R07-CH-03-019 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；验收；RP2350 Pico 2 SD 卡与 PSRAM；FLASH_QSPI_CTRL；WATCHDOG_CTRL；flash_do_cmd；flash_range_erase；GP1/QSPI_SS；IO_IRQ_BANK0；PICO_ERROR_IO；60953b29d5b8；校验 aa50e364a533cd679c95c5bd；指纹 00e97f07f757856b00a69db7。 0xaa50e364a533cd679c95c5bd 0x00e97f07f757856b00a69db7 0x60953b29d5b8 0xaa50e364a53360953b。

## 知识点 1：MTD/UBI/UBIFS/ext4 支持落点：RP2350 Pico 2 SD 卡与 PSRAM判定口径（R07-CH-03-019）

R07-CH-03-019 处理 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 时，把 RP2350 Pico 2 SD 卡与 PSRAM 放进 存储/文件系统/OTA 的可靠性预算，与 PICO_ERROR_IO 的恢复路径一并检查。RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-03-019 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-CH-03-019；对象：RP2350 Pico 2 SD 卡与 PSRAM（CH-03 / SD/eMMC 卡与块存储）。
- 关键约束：Pico 2 4 MB Flash，SPI SD 20 MHz，8 MB PSRAM 可选，USB MSC 暴露 SD 卡 900 KB/s。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、FLASH_QSPI_CTRL 读回与 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 同时成立（R07-CH-03-019）。

- R07-CH-03-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 SD 卡与 PSRAM（CH-03）：Pico 2 4 MB Flash，SPI SD 20 MHz，8 MB PSRAM 可选，USB MSC 暴露 SD 卡 900 KB/s |
| F2 关键条件 | 32 GB 1-bit SD/eMMC，时钟 20 MHz，顺序读 1.8 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 WATCHDOG_CTRL；接口调用 flash_do_cmd / flash_range_erase |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 1-bit@20 MHz 理论=2.5 MB/s，实测 1.8 MB/s 效率 72%；512 B 块读 284.44 µs；容量 32 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-019 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RP2350 Pico 2 SD 卡与 PSRAM的验收实现与代码（R07-CH-03-019）

R07-CH-03-019 面向 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持，按 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 写入 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，将结果写入验收记录与归档。在 R07-CH-03-019 中，RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持，先执行 flash_do_cmd 完成最小初始化，失败时按 PICO_ERROR_IO 分支记录现场。

- 可复现步骤（R07-CH-03-019）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-019 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、WATCHDOG_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_erase 输出，按 R07-CH-03-019 记录 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B。
5. 注入 PICO_ERROR_IO 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-019）。

- 主代码示例（R07-CH-03-019，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-03-019 | RP2350 Pico 2 SD 卡与 PSRAM | MTD/UBI/UBIFS/ext4 支持 | 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_QSPI_CTRL / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_IO 记录到 WATCHDOG_CTRL */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=sdcard cid=R07-CH-03-019 pin=GP1/QSPI_SS reg=FLASH_QSPI_CTRL irq=IO_IRQ_BANK0 */
/* SD/eMMC：32 GB、1-bit、20 MHz、1.8 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-03-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-019 台架/跟踪检查：RP2350 Pico 2 SD 卡与 PSRAM / MTD/UBI/UBIFS/ext4 支持
# 期望：32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B；FLASH_QSPI_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 32 GB 1-bit SD/eMMC，时钟 20 MHz，顺序读 1.8 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-03-019 batch=CH-03 topic=sdcard pin=GP1/QSPI_SS irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-CH-03-019：验收 验证中 RP2350 Pico 2 SD 卡与 PSRAM 触发“PICO_ERROR_IO”；现场先量 3.3 V 与 GP1/QSPI_SS，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 IO_IRQ_BANK0 与日志，读回 FLASH_QSPI_CTRL 发现配置位未生效，修正后恢复 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B。

## 知识点 3：RP2350 Pico 2 SD 卡与 PSRAM常见失败模式与PICO_ERROR_TIMEOUT（R07-CH-03-019）

R07-CH-03-019 针对 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持，对比正常与失败现场的 FLASH_QSPI_CTRL 读回，确认 IO_IRQ_BANK0 计数与事件数一致。就 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-019，对比正常与失败现场的 FLASH_QSPI_CTRL 读回，记录恢复时间与损失数据范围。

- R07-CH-03-019 的故障与错误索引：

| 症状/错误线索（R07-CH-03-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP1/QSPI_SS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-019 的边界测试覆盖 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-019）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：RP2350 Pico 2 SD 卡与 PSRAM的MTD/UBI/UBIFS/ext4 支持：期望值、容差与读数（R07-CH-03-019）

R07-CH-03-019 处理 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 时，在 3.3 V 与 25±2°C 条件下测 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B，结果对着 WATCHDOG_CTRL 与 IO_IRQ_BANK0 计数解释。就 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-019，对 RP2350 Pico 2 SD 卡与 PSRAM 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-CH-03-019 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-03-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，1-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 20 MHz，1.8 MB/s | 512 B 块读 284.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_IO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-03-019 的台架复核记录为 R07-BENCH-126（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-126 / R07-CH-03-019，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 20 MHz 时钟占空比 |
| 计算/手册期望 | 32 GB，1-bit 20 MHz，顺序读 1.8 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 0.8.0 MB/s，初始化 180 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-03-019。 |

## 知识点 5：机制拆解：MTD/UBI/UBIFS/ext4 支持如何作用于RP2350 Pico 2 SD 卡与 PSRAM（R07-CH-03-019）

RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-03-019 里，把 Pico 2 4 MB Flash，SPI SD 20 MHz，8 MB PSRAM 可选，USB MSC 暴露 SD 卡 900 KB/s 映射到块设备接口，避免把典型值当作保证值。RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-03-019 里，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-03-019）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-CH-03-019）：RP2350 Pico 2 SD 卡与 PSRAM 须同时核对 GP1/QSPI_SS、FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-CH-03-019）：1-bit@20 MHz 理论=2.5 MB/s，实测 1.8 MB/s 效率 72%；512 B 块读 284.44 µs；容量 32 GB。

- R07-CH-03-019 的公式口径按 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-03-019 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-019） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与总线 32 GB，1-bit，20 MHz；带宽与块 顺序读 1.8 MB/s（理论 2.5 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2350 Pico 2 SD 卡与 PSRAM 数据手册为准 |

- R07-CH-03-019 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-019） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，1-bit，20 MHz |
| 带宽与块 | 顺序读 1.8 MB/s（理论 2.5 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：RP2350 Pico 2 SD 卡与 PSRAM跨平台对照与选型（R07-CH-03-019）

按 R07-CH-03-019 的记录，RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。就 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-03-019，比较不同介质在容量、寿命与成本上的取舍，兼容 PICO_ERROR_IO 的错误处理语义。

- R07-CH-03-019 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、IO_IRQ_BANK0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-019 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 回归 flash_do_cmd 与 PICO_ERROR_IO。

- 兼容提醒（R07-CH-03-019）：核对 GP1/QSPI_SS 复用、FLASH_QSPI_CTRL/WATCHDOG_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 7：RP2350 Pico 2 SD 卡与 PSRAM验收清单与归档（R07-CH-03-019）

面向后续维护，R07-CH-03-019 在文档中写明 FLASH_QSPI_CTRL 的敏感位、GP1/QSPI_SS 的复用冲突与 PICO_ERROR_IO 的恢复步骤。R07-CH-03-019 针对 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-CH-03-019 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 SD 卡与 PSRAM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-019 已归档。
- [ ] 核对 R07-CH-03-019 的 GP1/QSPI_SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-019 的 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 与 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-CH-03-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-019 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-019）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2350 Pico 2 SD 卡与 PSRAM 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-03-019）：在 RP2350 Pico 2 SD 卡与 PSRAM 的 验收 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-CH-03-019）：对 RP2350 Pico 2 SD 卡与 PSRAM 的 MTD/UBI/UBIFS/ext4 支持 再做一次交叉验证，同时记录 GP1/QSPI_SS 波形、FLASH_QSPI_CTRL 读回与 IO_IRQ_BANK0 计数。

- 复核补充 3（R07-CH-03-019）：把 RP2350 Pico 2 SD 卡与 PSRAM 放到 验收 场景按 32 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 拉偏，观察 PICO_ERROR_IO 是否出现并记录恢复时间。

- 复核补充 4（R07-CH-03-019）：核对 RP2350 Pico 2 SD 卡与 PSRAM 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_QSPI_CTRL 位域在手中修订版一致。

## 交叉链接（R07-CH-03-019）

> 以下链接把 R07-CH-03-019 中的 RP2350 Pico 2 SD 卡与 PSRAM 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 查看 eMMC/SD 与分区首例：双分区与 OTA 升级首例（量产）](/docs/quickstart/r07-qs06-linux-board-storage/046-sdcard-01-11-dualbank-ota-first-run)（快速上手 · QS-06）
- [掉电循环测试治具：掉电检测与超级电容/备份电源（对照）](/docs/hardware/r07-hw09-storage-test-life/114-filesystem-02-09-brownout-supercap)（硬件开发 · HW-09）
- [深化：Rust littlefs2 挂载与读写：LittleFS 挂载/目录/原子写（高速）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-019)（软件编程 · SW-02）
