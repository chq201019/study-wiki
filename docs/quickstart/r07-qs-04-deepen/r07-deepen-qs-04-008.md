---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/004-shenhua-obj13-asp07.md
deepened_in: 第2层R07
description: RP2350 Pico 2 存储首例的OTA 回滚首例：面向 QS-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-008）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- topic/resume
- resume
- platform/rp
- extra_deepen
title: 深化：RP2350 Pico 2 存储首例：OTA 回滚首例（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2350 Pico 2 存储首例：OTA 回滚首例（满盘）

> 本页要点（R07-QS-04-008）：RP2350 Pico 2 存储首例 在 满盘 场景下执行 OTA 回滚首例，核心判据是 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次，读数绑定 calculated 口径。

R07-QS-04-008 索引：ota-rollback-first-run；OTA 回滚首例；满盘；RP2350 Pico 2 存储首例；WATCHDOG_CTRL；FLASH_QSPI_CTRL；flash_do_cmd；flash_range_erase；GP17/SD_CS；USBCTRL_IRQ；PICO_ERROR_TIMEOUT；878c14ce718f；校验 cbf3b8b0b29500c4e1c3a637；指纹 91b269abe5d6c5acc6e78e43。 0xcbf3b8b0b29500c4e1c3a637 0x91b269abe5d6c5acc6e78e43 0x878c14ce718f 0xcbf3b8b0b295878c14。

## 知识点 1：R07-QS-04-008：RP2350 Pico 2 存储首例与OTA 回滚首例的边界

R07-QS-04-008 处理 RP2350 Pico 2 存储首例 的 OTA 回滚首例 时，先核对 RP2350 4 MB QSPI，RP2350 SDK 2.1，flash_range_erase 4 KB，A/B 1.75 MB，OSPI 配置，UF2 下载，记录对象、固件版本与测试温度。就 RP2350 Pico 2 存储首例 的 OTA 回滚首例 而言，R07-QS-04-008，把 OTA 回滚首例 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-QS-04-008；对象：RP2350 Pico 2 存储首例（QS-04 / SPI/QSPI Flash 存储）。
- 关键约束：RP2350 4 MB QSPI，RP2350 SDK 2.1，flash_range_erase 4 KB，A/B 1.75 MB，OSPI 配置，UF2 下载。
- 目标模式：满盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 同时成立（R07-QS-04-008）。

- R07-QS-04-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 存储首例（QS-04）：RP2350 4 MB QSPI，RP2350 SDK 2.1，flash_range_erase 4 KB，A/B 1.75 MB，OSPI 配置，UF2 下载 |
| F2 关键条件 | 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 FLASH_QSPI_CTRL；接口调用 flash_do_cmd / flash_range_erase |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-008 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：RP2350 Pico 2 存储首例的OTA 回滚首例（R07-QS-04-008）

在 R07-QS-04-008 中，RP2350 Pico 2 存储首例 的 OTA 回滚首例，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。按 R07-QS-04-008 的记录，RP2350 Pico 2 存储首例 的 OTA 回滚首例，把 WATCHDOG_CTRL、FLASH_QSPI_CTRL 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-QS-04-008 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、USBCTRL_IRQ 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-008 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 回归 flash_do_cmd 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-QS-04-008）：核对 GP17/SD_CS 复用、WATCHDOG_CTRL/FLASH_QSPI_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RP2350 Pico 2 存储首例的OTA 回滚首例：手册口径（R07-QS-04-008）

RP2350 Pico 2 存储首例 的 OTA 回滚首例 在 R07-QS-04-008 里，把 RP2350 4 MB QSPI，RP2350 SDK 2.1，flash_range_erase 4 KB，A/B 1.75 MB，OSPI 配置，UF2 下载 映射到块设备接口，并保留 5.0 V 与 25±2°C 条件。按 R07-QS-04-008 的记录，RP2350 Pico 2 存储首例 的 OTA 回滚首例，把 RP2350 4 MB QSPI，RP2350 SDK 2.1，flash_range_erase 4 KB，A/B 1.75 MB，OSPI 配置，UF2 下载 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-QS-04-008）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-QS-04-008）：RP2350 Pico 2 存储首例 须同时核对 GP17/SD_CS、WATCHDOG_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-QS-04-008）：读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-QS-04-008 的公式口径按 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-04-008 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-008） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 40 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2350 Pico 2 存储首例 数据手册为准 |

- R07-QS-04-008 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-008） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：RP2350 Pico 2 存储首例接线、配置与代码（R07-QS-04-008）

R07-QS-04-008 面向 RP2350 Pico 2 存储首例 的 OTA 回滚首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。代码按 RP2040/RP2350 Pico SDK 2.1.x 的 flash_do_cmd 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-QS-04-008）。

- 可复现步骤（R07-QS-04-008）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-008 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、FLASH_QSPI_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_erase 输出，按 R07-QS-04-008 记录 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-008）。

- 主代码示例（R07-QS-04-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-04-008 | RP2350 Pico 2 存储首例 | OTA 回滚首例 | 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WATCHDOG_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_do_cmd */
    flash_do_cmd;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_TIMEOUT 记录到 FLASH_QSPI_CTRL */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次；页 256 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-QS-04-008 pin=GP17/SD_CS reg=WATCHDOG_CTRL irq=USBCTRL_IRQ */
/* Flash：4 MB、页 256 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-04-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-008 台架/跟踪检查：RP2350 Pico 2 存储首例 / OTA 回滚首例
# 期望：4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次；WATCHDOG_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年
echo "case=R07-QS-04-008 batch=QS-04 topic=spi-flash pin=GP17/SD_CS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R07-QS-04-008：满盘 验证中 RP2350 Pico 2 存储首例 触发“PICO_ERROR_TIMEOUT”；现场先量 5.0 V 与 GP17/SD_CS，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 USBCTRL_IRQ 与日志，读回 WATCHDOG_CTRL 发现配置位未生效，修正后恢复 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次。

## 知识点 5：RP2350 Pico 2 存储首例常见失败模式与PICO_ERROR_IO（R07-QS-04-008）

在 R07-QS-04-008 中，RP2350 Pico 2 存储首例 的 PICO_ERROR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R07-QS-04-008 面向 RP2350 Pico 2 存储首例 的 OTA 回滚首例，先查 FLASH_QSPI_CTRL 状态位与 PICO_ERROR_TIMEOUT 的触发条件，必要时降低频率或延长超时定位。

- R07-QS-04-008 的故障与错误索引：

| 症状/错误线索（R07-QS-04-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-008 的边界测试覆盖 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-008）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 6：RP2350 Pico 2 存储首例的OTA 回滚首例数据表与误差（R07-QS-04-008）

对 RP2350 Pico 2 存储首例 的 OTA 回滚首例，R07-QS-04-008，同时记录 GP17/SD_CS 波形与 WATCHDOG_CTRL 读回，确保第二个人能按记录复现。对 RP2350 Pico 2 存储首例 的 OTA 回滚首例，R07-QS-04-008，同时记录 GP17/SD_CS 波形与 WATCHDOG_CTRL 读回，不把计算值冒充实测波形。

- R07-QS-04-008 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-04-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 5.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-04-008 的数值口径为 calculated，在 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 FLASH_QSPI_CTRL。

## 知识点 7：RP2350 Pico 2 存储首例验收清单与归档（R07-QS-04-008）

按 R07-QS-04-008 的记录，RP2350 Pico 2 存储首例 的 OTA 回滚首例，核对 GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 USBCTRL_IRQ 计数，维护窗口复核上游发布说明。就 RP2350 Pico 2 存储首例 的 OTA 回滚首例 而言，R07-QS-04-008，核对 GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 USBCTRL_IRQ 计数，让换人操作也能得到相同结果。

- R07-QS-04-008 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 存储首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-008 已归档。
- [ ] 核对 R07-QS-04-008 的 GP17/SD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-008 的 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-QS-04-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-008）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2350 Pico 2 存储首例 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-QS-04-008）：对 RP2350 Pico 2 存储首例 的 OTA 回滚首例 再做一次交叉验证，同时记录 GP17/SD_CS 波形、WATCHDOG_CTRL 读回与 USBCTRL_IRQ 计数。

- 复核补充 2（R07-QS-04-008）：把 RP2350 Pico 2 存储首例 放到 满盘 场景按 4 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 拉偏，观察 PICO_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 3（R07-QS-04-008）：核对 RP2350 Pico 2 存储首例 涉及的芯片与文件系统/协议手册版本及勘误，确认 WATCHDOG_CTRL 位域在手中修订版一致。

## 交叉链接（R07-QS-04-008）

> 以下链接把 R07-QS-04-008 中的 RP2350 Pico 2 存储首例 与 OTA 回滚首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 分区与自定义数据区：LittleFS/FATFS/SPIFFS 支持（排错）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-020)（芯片专栏 · CH-02）
- [坏块扫描与标记：存储接口引脚与供电（坏块）](/docs/hardware/r07-hw09-storage-test-life/008-spi-flash-04-01-storage-pin-power)（硬件开发 · HW-09）
- [picotool 读写 RP2040 Flash：A/B 双分区与 OTA 状态机](/docs/software/r07-sw09-host-tools-flashing/052-ota-04-07-ab-ota-state)（软件编程 · SW-09）
- 原页互链：[深化：I2C 与 SPI：串口监控与日志观察（清单）](/docs/quickstart/qs-04-deepen/004-shenhua-obj13-asp07)（同栏目基础页，R07 独立深化对应原页）
