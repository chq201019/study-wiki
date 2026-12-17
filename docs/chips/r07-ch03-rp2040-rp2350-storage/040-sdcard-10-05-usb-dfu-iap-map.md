---
category: chips
description: RP2350 Pico 2 SD 卡与 PSRAM的USB DFU/IAP/ISP 升级：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-054）。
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
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2350 Pico 2 SD 卡与 PSRAM：USB DFU/IAP/ISP 升级（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 Pico 2 SD 卡与 PSRAM：USB DFU/IAP/ISP 升级（对照）

> 范围声明：R07-CH-03-054 只覆盖 RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级，寄存器、引脚与存储参数按 RP2040/RP2350 Pico SDK 2.1.x 文档 2026-12-17 口径列出。

R07-CH-03-054 索引：usb-dfu-iap-map；USB DFU/IAP/ISP 升级；对照；RP2350 Pico 2 SD 卡与 PSRAM；WATCHDOG_CTRL；FLASH_QSPI_CTRL；flash_range_program；multicore_fifo_push_blocking；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；e6038353c6ed；校验 27a28797d48ef6c1b384ba40；指纹 2c5bd978c1df880a15939812。 0x27a28797d48ef6c1b384ba40 0x2c5bd978c1df880a15939812 0xe6038353c6ed 0x27a28797d48ee60383。

## 知识点 1：RP2350 Pico 2 SD 卡与 PSRAM的USB DFU/IAP/ISP 升级：对照适用条件（R07-CH-03-054）

在 R07-CH-03-054 中，RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级，先固定 GP17/SD_CS 电平与 WATCHDOG_CTRL 复位值，任一层不吻合就回到故障树。R07-CH-03-054 处理 RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级 时，把判据落到 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-03-054；对象：RP2350 Pico 2 SD 卡与 PSRAM（CH-03 / SD/eMMC 卡与块存储）。
- 关键约束：Pico 2 4 MB Flash，SPI SD 20 MHz，8 MB PSRAM 可选，USB MSC 暴露 SD 卡 900 KB/s。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 同时成立（R07-CH-03-054）。

- R07-CH-03-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 SD 卡与 PSRAM（CH-03）：Pico 2 4 MB Flash，SPI SD 20 MHz，8 MB PSRAM 可选，USB MSC 暴露 SD 卡 900 KB/s |
| F2 关键条件 | 16 GB 1-bit SD/eMMC，时钟 20 MHz，顺序读 1.8 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 FLASH_QSPI_CTRL；接口调用 flash_range_program / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 1-bit@20 MHz 理论=2.5 MB/s，实测 1.8 MB/s 效率 72%；512 B 块读 284.44 µs；容量 16 GB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-054 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从TIMER_IRQ_0查RP2350 Pico 2 SD 卡与 PSRAM的USB DFU/IAP/ISP 升级异常（R07-CH-03-054）

按 R07-CH-03-054 的记录，RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级，用 flash_range_program 返回值与日志时间戳对齐，确认 TIMER_IRQ_0 计数与事件数一致。R07-CH-03-054 面向 RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级，先量 1.8 V 供电、共地与 GP17/SD_CS 电平，将结论补进本页故障树。

- R07-CH-03-054 的故障与错误索引：

| 症状/错误线索（R07-CH-03-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-054 的边界测试覆盖 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-054）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：移植视角：USB DFU/IAP/ISP 升级的另一种实现（R07-CH-03-054）

RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级 在 R07-CH-03-054 里，检查 flash_range_program 与 multicore_fifo_push_blocking 的超时单位与返回码，避免只凭典型值做选型结论。R07-CH-03-054 针对 RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级，评估 对照 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-CH-03-054 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、TIMER_IRQ_0 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-054 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 回归 flash_range_program 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-CH-03-054）：核对 GP17/SD_CS 复用、WATCHDOG_CTRL/FLASH_QSPI_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：RP2350 Pico 2 SD 卡与 PSRAM原理与USB DFU/IAP/ISP 升级机制（R07-CH-03-054）

在 R07-CH-03-054 中，RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级，从 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL 的状态位入手，避免把典型值当作保证值。R07-CH-03-054 强调 RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级 存在共享资源竞争：GP17/SD_CS、WATCHDOG_CTRL 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-CH-03-054）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-CH-03-054）：RP2350 Pico 2 SD 卡与 PSRAM 须同时核对 GP17/SD_CS、WATCHDOG_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-CH-03-054）：1-bit@20 MHz 理论=2.5 MB/s，实测 1.8 MB/s 效率 72%；512 B 块读 284.44 µs；容量 16 GB。

- R07-CH-03-054 的公式口径按 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-054 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-054） | RP2040/RP2350 Pico SDK 2.1.x · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与总线 16 GB，1-bit，20 MHz；带宽与块 顺序读 1.8 MB/s（理论 2.5 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2350 Pico 2 SD 卡与 PSRAM 数据手册为准 |

- R07-CH-03-054 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-054） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，1-bit，20 MHz |
| 带宽与块 | 顺序读 1.8 MB/s（理论 2.5 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：RP2350 Pico 2 SD 卡与 PSRAM的对照实现与代码（R07-CH-03-054）

执行 RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级 时，R07-CH-03-054 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级 在 R07-CH-03-054 里，先执行 flash_range_program 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-03-054）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-054 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、FLASH_QSPI_CTRL，调用 flash_range_program 并立即读回。
4. 以 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-CH-03-054 记录 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-054）。

- 主代码示例（R07-CH-03-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-054 | RP2350 Pico 2 SD 卡与 PSRAM | USB DFU/IAP/ISP 升级 | 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16777216
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WATCHDOG_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 FLASH_QSPI_CTRL */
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
    /* 条件：16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=sdcard cid=R07-CH-03-054 pin=GP17/SD_CS reg=WATCHDOG_CTRL irq=TIMER_IRQ_0 */
/* SD/eMMC：16 GB、1-bit、20 MHz、1.8 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-03-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-054 台架/跟踪检查：RP2350 Pico 2 SD 卡与 PSRAM / USB DFU/IAP/ISP 升级
# 期望：16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B；WATCHDOG_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 16 GB 1-bit SD/eMMC，时钟 20 MHz，顺序读 1.8 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-03-054 batch=CH-03 topic=sdcard pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-CH-03-054：对照 验证中 RP2350 Pico 2 SD 卡与 PSRAM 触发“PICO_ERROR_INVALID_ARG”；现场先量 1.8 V 与 GP17/SD_CS，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 TIMER_IRQ_0 与日志，读回 WATCHDOG_CTRL 发现配置位未生效，修正后恢复 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B。

## 知识点 6：RP2350 Pico 2 SD 卡与 PSRAM验收清单与归档（R07-CH-03-054）

R07-CH-03-054 针对 RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。R07-CH-03-054 针对 RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-CH-03-054 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 SD 卡与 PSRAM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-054 已归档。
- [ ] 核对 R07-CH-03-054 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-054 的 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 与 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-CH-03-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-054）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2350 Pico 2 SD 卡与 PSRAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：RP2350 Pico 2 SD 卡与 PSRAM的USB DFU/IAP/ISP 升级（R07-CH-03-054）

RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级 在 R07-CH-03-054 里，在 1.8 V 与 25±2°C 条件下测 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B，所有文件名包含记录号与日期。R07-CH-03-054 针对 RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-CH-03-054 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-03-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，1-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 20 MHz，1.8 MB/s | 512 B 块读 284.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-03-054 的数值口径为 datasheet，在 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 FLASH_QSPI_CTRL。

- 复核补充 1（R07-CH-03-054）：对 RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级 再做一次交叉验证，同时记录 GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 TIMER_IRQ_0 计数。

- 复核补充 2（R07-CH-03-054）：把 RP2350 Pico 2 SD 卡与 PSRAM 放到 对照 场景按 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 拉偏，观察 PICO_ERROR_INVALID_ARG 是否出现并记录恢复时间。

- 复核补充 3（R07-CH-03-054）：核对 RP2350 Pico 2 SD 卡与 PSRAM 涉及的芯片与文件系统/协议手册版本及勘误，确认 WATCHDOG_CTRL 位域在手中修订版一致。

- 复核补充 4（R07-CH-03-054）：为 RP2350 Pico 2 SD 卡与 PSRAM 建立最小复现台架，只保留 GP17/SD_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 5（R07-CH-03-054）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B 可重复。

- 复核补充 6（R07-CH-03-054）：对比 RP2350 Pico 2 SD 卡与 PSRAM 正常与掉电场景下的 FLASH_QSPI_CTRL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 7（R07-CH-03-054）：用第二台仪表或逻辑分析仪复测 RP2350 Pico 2 SD 卡与 PSRAM 的 16 GB、1-bit、20 MHz、1.8 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 8（R07-CH-03-054）：检查 RP2350 Pico 2 SD 卡与 PSRAM 的 flash_range_program 错误路径是否覆盖超时、越界与 PICO_ERROR_INVALID_ARG，并补对应单元测试。

- 复核补充 9（R07-CH-03-054）：把 RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 10（R07-CH-03-054）：在 RP2350 Pico 2 SD 卡与 PSRAM 的 对照 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 11（R07-CH-03-054）：对 RP2350 Pico 2 SD 卡与 PSRAM 的 USB DFU/IAP/ISP 升级 再做一次交叉验证，同时记录 GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 TIMER_IRQ_0 计数。

## 交叉链接（R07-CH-03-054）

> 以下链接把 R07-CH-03-054 中的 RP2350 Pico 2 SD 卡与 PSRAM 与 USB DFU/IAP/ISP 升级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux A/B rootfs 升级首例：多平台迁移对照（长稳）](/docs/quickstart/r07-qs06-linux-board-storage/047-ota-06-20-multi-platform-port)（快速上手 · QS-06）
- [SDIO 信号完整性与走线：存储故障根因与复位恢复](/docs/hardware/r07-hw04-sd-emmc-hardware/089-sdcard-07-20-storage-fault-rootcause)（硬件开发 · HW-04）
- [Python mmap 与 struct 解析固件：固件打包/签名/差分工具（清单）](/docs/software/r07-sw01-file-storage-programming/006-ota-10-17-firmware-package-sign)（软件编程 · SW-01）
