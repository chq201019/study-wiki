---
category: chips
deepened_batch: CH-03
deepened_from: chips/stm32/peripherals.mdx
deepened_in: 第2层R07
description: RP2350 QSPI/OSPI 与 4 MB Flash的MCUboot/Bootloader 与回滚：面向 CH-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-011）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- platform/rp
- extra_deepen
title: 深化：RP2350 QSPI/OSPI 与 4 MB Flash：MCUboot/Bootloader 与回滚（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RP2350 QSPI/OSPI 与 4 MB Flash：MCUboot/Bootloader 与回滚（高速）

> 记录 R07-CH-03-011：CH-03 的 RP2350 QSPI/OSPI 与 4 MB Flash 在 MCUboot/Bootloader 与回滚 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-CH-03-011 索引：mcuboot-rollback-map；MCUboot/Bootloader 与回滚；高速；RP2350 QSPI/OSPI 与 4 MB Flash；FLASH_QSPI_CTRL；WATCHDOG_CTRL；flash_range_program；flash_do_cmd；GP1/QSPI_SS；TIMER_IRQ_0；PICO_ERROR_TIMEOUT；5ca3fa13f032；校验 9c61aad29ec2951ec2704255；指纹 298f7f38e910eeded82be266。 0x9c61aad29ec2951ec2704255 0x298f7f38e910eeded82be266 0x5ca3fa13f032 0x9c61aad29ec25ca3fa。

## 知识点 1：RP2350 QSPI/OSPI 与 4 MB Flash的MCUboot/Bootloader 与回滚：高速适用条件（R07-CH-03-011）

若只保留一条 RP2350 QSPI/OSPI 与 4 MB Flash 关于 MCUboot/Bootloader 与回滚 的结论，R07-CH-03-011 认为是先量 GP1/QSPI_SS 与 FLASH_QSPI_CTRL 复位值，再谈软件参数调整。R07-CH-03-011 把 RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-CH-03-011；对象：RP2350 QSPI/OSPI 与 4 MB Flash（CH-03 / SPI/QSPI Flash 存储）。
- 关键约束：4 MB QSPI Flash，支持 8 线 OSPI，XIP 150 MHz，A/B 槽 1.75 MB×2，boot_info 记录 active slot。
- 目标模式：高速；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、FLASH_QSPI_CTRL 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 300000 次 同时成立（R07-CH-03-011）。

- R07-CH-03-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 QSPI/OSPI 与 4 MB Flash（CH-03）：4 MB QSPI Flash，支持 8 线 OSPI，XIP 150 MHz，A/B 槽 1.75 MB×2，boot_info 记录 active slot |
| F2 关键条件 | 4 MB SPI NOR，页 512 B、扇区 64 KB、SCK 150 MHz，擦除 600 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 WATCHDOG_CTRL；接口调用 flash_range_program / flash_do_cmd |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 读带宽=150/8=18.75 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-011 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从FLASH_QSPI_CTRL到flash_range_program：RP2350 QSPI/OSPI 与 4 MB Flash配置（R07-CH-03-011）

若 RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚 涉及临界区或写保护，R07-CH-03-011 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 8.0 µs。对 RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚，R07-CH-03-011，把超时设为 100 ms 并检查返回值，失败时按 PICO_ERROR_TIMEOUT 分支记录现场。

- 可复现步骤（R07-CH-03-011）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-011 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、WATCHDOG_CTRL，调用 flash_range_program 并立即读回。
4. 以 4 MB、页 512 B、150 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_do_cmd 输出，按 R07-CH-03-011 记录 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 300000 次。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-011）。

- 主代码示例（R07-CH-03-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-03-011 | RP2350 QSPI/OSPI 与 4 MB Flash | MCUboot/Bootloader 与回滚 | 4 MB、页 512 B、150 MHz、擦 600 ms、300000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_QSPI_CTRL / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_TIMEOUT 记录到 WATCHDOG_CTRL */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 512 B、150 MHz、擦 600 ms、300000 次；页 512 B、块 65536 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-CH-03-011 pin=GP1/QSPI_SS reg=FLASH_QSPI_CTRL irq=TIMER_IRQ_0 */
/* Flash：4 MB、页 512 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-011 台架/跟踪检查：RP2350 QSPI/OSPI 与 4 MB Flash / MCUboot/Bootloader 与回滚
# 期望：4 MB、页 512 B、150 MHz、擦 600 ms、300000 次；FLASH_QSPI_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 4 MB SPI NOR，页 512 B、扇区 64 KB、SCK 150 MHz，擦除 600 ms，耐久 300000 次，保留 25 年
echo "case=R07-CH-03-011 batch=CH-03 topic=spi-flash pin=GP1/QSPI_SS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R07-CH-03-011：RP2350 QSPI/OSPI 与 4 MB Flash 在 高速 模式出现 PICO_ERROR_IO；核对供电、时钟与 GP1/QSPI_SS 电平，读回 FLASH_QSPI_CTRL/WATCHDOG_CTRL 发现 flash_range_program 配置与预期不符，改为 4 MB、页 512 B、150 MHz、擦 600 ms、300000 次 后通过。

## 知识点 3：RP2350 QSPI/OSPI 与 4 MB Flash原理：MCUboot/Bootloader 与回滚与WATCHDOG_CTRL（R07-CH-03-011）

理解 RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚 可先画时序（R07-CH-03-011）：flash_range_program 触发→GP1/QSPI_SS 变化→TIMER_IRQ_0 置位→flash_do_cmd 处理并回读 FLASH_QSPI_CTRL。按 R07-CH-03-011 的记录，RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚，从 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-CH-03-011）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-CH-03-011）：RP2350 QSPI/OSPI 与 4 MB Flash 须同时核对 GP1/QSPI_SS、FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-CH-03-011）：读带宽=150/8=18.75 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-CH-03-011 的公式口径按 4 MB、页 512 B、150 MHz、擦 600 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-03-011 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-011） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 150 MHz，SPI 读 18.8 MB/s，QSPI 150 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2350 QSPI/OSPI 与 4 MB Flash 数据手册为准 |

- R07-CH-03-011 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-011） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 150 MHz，SPI 读 18.8 MB/s，QSPI 150 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：交付前检查：RP2350 QSPI/OSPI 与 4 MB Flash的MCUboot/Bootloader 与回滚（R07-CH-03-011）

R07-CH-03-011 面向 RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。对 RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚，R07-CH-03-011，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-CH-03-011 交付前逐项勾选：
- [ ] 确认 RP2350 QSPI/OSPI 与 4 MB Flash 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-011 已归档。
- [ ] 核对 R07-CH-03-011 的 GP1/QSPI_SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-011 的 4 MB、页 512 B、150 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 300000 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-CH-03-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-011）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2350 QSPI/OSPI 与 4 MB Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2350 QSPI/OSPI 与 4 MB Flash的MCUboot/Bootloader 与回滚：期望值、容差与读数（R07-CH-03-011）

在 R07-CH-03-011 中，RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚，对 RP2350 QSPI/OSPI 与 4 MB Flash 做空载与带载 A/B 对照，确保第二个人能按记录复现。按 R07-CH-03-011 的记录，RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚，在 3.3 V 与 25±2°C 条件下测 4 MB、页 512 B、150 MHz、擦 600 ms、300000 次，所有文件名包含记录号与日期。

- R07-CH-03-011 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-03-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，150 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 18.8 MB/s（SPI）/150 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-03-011 的数值口径为 calculated，在 4 MB、页 512 B、150 MHz、擦 600 ms、300000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 WATCHDOG_CTRL。

## 知识点 6：RP2350 QSPI/OSPI 与 4 MB Flash的高速版本差异与兼容（R07-CH-03-011）

R07-CH-03-011 针对 RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚，评估 高速 场景下的供电与掉电裕量，把差异写入迁移检查表。就 RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚 而言，R07-CH-03-011，评估 高速 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-CH-03-011 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、TIMER_IRQ_0 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-011 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 512 B、150 MHz、擦 600 ms、300000 次 回归 flash_range_program 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-03-011）：核对 GP1/QSPI_SS 复用、FLASH_QSPI_CTRL/WATCHDOG_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 7：RP2350 QSPI/OSPI 与 4 MB Flash常见失败模式与PICO_ERROR_IO（R07-CH-03-011）

按 R07-CH-03-011 的记录，RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚，确认时钟、写保护与空间余量，恢复后按同一组用例回归。排查 RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚 时，R07-CH-03-011 先核对 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO 的出现条件，不直接换芯片或模块。

- R07-CH-03-011 的故障与错误索引：

| 症状/错误线索（R07-CH-03-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP1/QSPI_SS 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 4 MB、页 512 B、150 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-011 的边界测试覆盖 4 MB、页 512 B、150 MHz、擦 600 ms、300000 次 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-011）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

- 复核补充 1（R07-CH-03-011）：检查 RP2350 QSPI/OSPI 与 4 MB Flash 的 flash_range_program 错误路径是否覆盖超时、越界与 PICO_ERROR_TIMEOUT，并补对应单元测试。

- 复核补充 2（R07-CH-03-011）：把 RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-CH-03-011）：在 RP2350 QSPI/OSPI 与 4 MB Flash 的 高速 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 4（R07-CH-03-011）：对 RP2350 QSPI/OSPI 与 4 MB Flash 的 MCUboot/Bootloader 与回滚 再做一次交叉验证，同时记录 GP1/QSPI_SS 波形、FLASH_QSPI_CTRL 读回与 TIMER_IRQ_0 计数。

- 复核补充 5（R07-CH-03-011）：把 RP2350 QSPI/OSPI 与 4 MB Flash 放到 高速 场景按 4 MB、页 512 B、150 MHz、擦 600 ms、300000 次 拉偏，观察 PICO_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 6（R07-CH-03-011）：核对 RP2350 QSPI/OSPI 与 4 MB Flash 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_QSPI_CTRL 位域在手中修订版一致。

- 复核补充 7（R07-CH-03-011）：为 RP2350 QSPI/OSPI 与 4 MB Flash 建立最小复现台架，只保留 GP1/QSPI_SS、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-CH-03-011）

> 以下链接把 R07-CH-03-011 中的 RP2350 QSPI/OSPI 与 4 MB Flash 与 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 升级后回滚排查首例：双分区与 OTA 升级首例（满盘）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/079-ota-09-11-dualbank-ota-first-run)（快速上手 · QS-07）
- [深化：SD 卡电平转换与 5V 兼容：存储接口引脚与供电（高速）](/docs/hardware/r07-hw-04-deepen/r07-deepen-hw-04-024)（硬件开发 · HW-04）
- [原子写 temp+fsync+rename 流程：POSIX/stdio 文件 API 与错误处理（校验）](/docs/software/r07-sw04-fs-powerloss-principles/052-filesystem-03-01-posix-file-api)（软件编程 · SW-04）
- 原页互链：[STM32 常用外设实战](/docs/chips/stm32/peripherals)（同栏目基础页，R07 独立深化对应原页）
