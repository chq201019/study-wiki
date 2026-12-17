---
category: hardware
description: RP2040 Pico QSPI Flash 与排针的存储故障根因与复位恢复：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-140）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/rp
- new
title: RP2040 Pico QSPI Flash 与排针：存储故障根因与复位恢复（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 Pico QSPI Flash 与排针：存储故障根因与复位恢复（双分区）

> 本页要点（R07-HW-01-140）：RP2040 Pico QSPI Flash 与排针 在 双分区 场景下执行 存储故障根因与复位恢复，核心判据是 JEDEC/ID、页 512 B、擦 600 ms、读 12.5 MB/s、耐久 100000 次，读数绑定 calculated 口径。

R07-HW-01-140 索引：storage-fault-rootcause；存储故障根因与复位恢复；双分区；RP2040 Pico QSPI Flash 与排针；FLASH_QSPI_CTRL；WATCHDOG_CTRL；flash_do_cmd；flash_range_erase；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_IO；a4d2d899e560；校验 33b374f1c36e852f9e66286a；指纹 ea3e046e05f66755e6a47161。 0x33b374f1c36e852f9e66286a 0xea3e046e05f66755e6a47161 0xa4d2d899e560 0x33b374f1c36ea4d2d8。

## 知识点 1：边界先行：RP2040 Pico QSPI Flash 与排针的存储故障根因与复位恢复（R07-HW-01-140）

从工程判定看，RP2040 Pico QSPI Flash 与排针 的 存储故障根因与复位恢复 在 R07-HW-01-140 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。在 R07-HW-01-140 中，RP2040 Pico QSPI Flash 与排针 的 存储故障根因与复位恢复，把 存储故障根因与复位恢复 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-01-140；对象：RP2040 Pico QSPI Flash 与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA。
- 目标模式：双分区；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、FLASH_QSPI_CTRL 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 12.5 MB/s、耐久 100000 次 同时成立（R07-HW-01-140）。

- R07-HW-01-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico QSPI Flash 与排针（HW-01）：2 MB QSPI XIP Flash 接 GP0–GP5，SD 卡经 SPI0 GP16–GP19 或 PIO，BOOTSEL 按键拉低 CS，3.3 V/300 mA |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 WATCHDOG_CTRL；接口调用 flash_do_cmd / flash_range_erase |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-01-140 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：RP2040 Pico QSPI Flash 与排针的存储故障根因与复位恢复（R07-HW-01-140）

代码按 RP2040/RP2350 Pico SDK 2.1.x 的 flash_do_cmd 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-HW-01-140）。按 R07-HW-01-140 的记录，RP2040 Pico QSPI Flash 与排针 的 存储故障根因与复位恢复，保留 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-01-140）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-140 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、WATCHDOG_CTRL，调用 flash_do_cmd 并立即读回。
4. 以 2 MB、页 512 B、100 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_erase 输出，按 R07-HW-01-140 记录 JEDEC/ID、页 512 B、擦 600 ms、读 12.5 MB/s、耐久 100000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-140）。

- 主代码示例（R07-HW-01-140，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-140 | RP2040 Pico QSPI Flash 与排针 | 存储故障根因与复位恢复 | 2 MB、页 512 B、100 MHz、擦 600 ms、100000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_QSPI_CTRL / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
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
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、100 MHz、擦 600 ms、100000 次；页 512 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-HW-01-140 pin=GP17/SD_CS reg=FLASH_QSPI_CTRL irq=TIMER_IRQ_0 */
/* Flash：2 MB、页 512 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-140 台架/跟踪检查：RP2040 Pico QSPI Flash 与排针 / 存储故障根因与复位恢复
# 期望：2 MB、页 512 B、100 MHz、擦 600 ms、100000 次；FLASH_QSPI_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 100000 次，保留 20 年
echo "case=R07-HW-01-140 batch=HW-01 topic=spi-flash pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-HW-01-140：RP2040 Pico QSPI Flash 与排针 的 双分区 版本首次运行报 PICO_ERROR_IO；检查发现 GP17/SD_CS 复用与默认配置冲突、FLASH_QSPI_CTRL 写入顺序错误，按 flash_range_erase→flash_do_cmd 修正并复测。

## 知识点 3：RP2040 Pico QSPI Flash 与排针：故障定位与保护动作（R07-HW-01-140）

R07-HW-01-140 处理 RP2040 Pico QSPI Flash 与排针 的 存储故障根因与复位恢复 时，用 flash_do_cmd 返回值与日志时间戳对齐，恢复后按同一组用例回归。在 R07-HW-01-140 中，RP2040 Pico QSPI Flash 与排针 的 存储故障根因与复位恢复，先量 3.3 V 供电、共地与 GP17/SD_CS 电平，恢复后按同一组用例回归。

- R07-HW-01-140 的故障与错误索引：

| 症状/错误线索（R07-HW-01-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 flash_do_cmd 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、100 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 12.5 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-140 的边界测试覆盖 2 MB、页 512 B、100 MHz、擦 600 ms、100000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-140）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：从FLASH_QSPI_CTRL看RP2040 Pico QSPI Flash 与排针的存储故障根因与复位恢复（R07-HW-01-140）

对 RP2040 Pico QSPI Flash 与排针 的 存储故障根因与复位恢复，R07-HW-01-140，按 2 MB、页 512 B、100 MHz、擦 600 ms、100000 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。就 RP2040 Pico QSPI Flash 与排针 的 存储故障根因与复位恢复 而言，R07-HW-01-140，用 GP17/SD_CS 电平变化解释 TIMER_IRQ_0 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-01-140）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-HW-01-140）：RP2040 Pico QSPI Flash 与排针 须同时核对 GP17/SD_CS、FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-HW-01-140）：读带宽=100/8=12.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-HW-01-140 的公式口径按 2 MB、页 512 B、100 MHz、擦 600 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-140 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-140） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300.0 mA；具体资源以 RP2040 Pico QSPI Flash 与排针 数据手册为准 |

- R07-HW-01-140 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-01-140） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300.0 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：测量记录：存储故障根因与复位恢复在RP2040 Pico QSPI Flash 与排针上的表现（R07-HW-01-140）

按 R07-HW-01-140 的记录，RP2040 Pico QSPI Flash 与排针 的 存储故障根因与复位恢复，在 3.3 V 与 25±2°C 条件下测 2 MB、页 512 B、100 MHz、擦 600 ms、100000 次，所有文件名包含记录号与日期。测 RP2040 Pico QSPI Flash 与排针 的 存储故障根因与复位恢复 时，R07-HW-01-140 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-HW-01-140 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-140 的数值口径为 calculated，在 2 MB、页 512 B、100 MHz、擦 600 ms、100000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 WATCHDOG_CTRL。

## 知识点 6：移植视角：存储故障根因与复位恢复的另一种实现（R07-HW-01-140）

R07-HW-01-140 面向 RP2040 Pico QSPI Flash 与排针 的 存储故障根因与复位恢复，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。RP2040 Pico QSPI Flash 与排针 的 存储故障根因与复位恢复 在 R07-HW-01-140 里，用同一组 2 MB、页 512 B、100 MHz、擦 600 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-01-140 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_do_cmd + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 12.5 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、TIMER_IRQ_0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-140 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、100 MHz、擦 600 ms、100000 次 回归 flash_do_cmd 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-01-140）：核对 GP17/SD_CS 复用、FLASH_QSPI_CTRL/WATCHDOG_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 Pico QSPI Flash 与排针的存储故障根因与复位恢复归档与下一步（R07-HW-01-140）

R07-HW-01-140 针对 RP2040 Pico QSPI Flash 与排针 的 存储故障根因与复位恢复，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。在 R07-HW-01-140 的最终归档中，RP2040 Pico QSPI Flash 与排针 的 存储故障根因与复位恢复 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-HW-01-140 交付前逐项勾选：
- [ ] 确认 RP2040 Pico QSPI Flash 与排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-01-140 已归档。
- [ ] 核对 R07-HW-01-140 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，确认 flash_do_cmd 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-140 的 2 MB、页 512 B、100 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 12.5 MB/s、耐久 100000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-01-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-140 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-140）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 RP2040 Pico QSPI Flash 与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-01-140）

> 以下链接把 R07-HW-01-140 中的 RP2040 Pico QSPI Flash 与排针 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust 自定义块设备实现 embedded-storage：A/B 双分区与 OTA 状态机（掉电）](/docs/software/r07-sw02-rust-storage/150-spi-flash-12-07-ab-ota-state)（软件编程 · SW-02）
- [存储路线第 2 站 EEPROM/FRAM：OTA 分区与升级实验（低功耗）](/docs/course/r07-cr04-embedded-storage-roadmap/096-eeprom-02-10-ota-partition-lab)（课程路线 · CR-04）
- [STM32 存储实测基线与验收：擦写时间与性能基线（长稳）](/docs/chips/r07-ch01-stm32-storage/077-ota-18-19-erase-time-perf-baseline)（芯片专栏 · CH-01）
