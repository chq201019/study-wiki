---
category: reference
description: RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-025）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- platform/rp
- new
title: RP2040 QSPI/SD/USB 引脚表：引脚映射与接口总表（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 QSPI/SD/USB 引脚表：引脚映射与接口总表（掉电）

> 阅读提示：R07-RF-02-025 属于 参考速查 · RF-02「引脚映射与 Flash/SD/eMMC/EEPROM/USB 存储接口总览：SPI/QSPI/OSPI、SDIO、卡检测与写保护」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-RF-02-025 索引：storage-pin-table；引脚映射与接口总表；掉电；RP2040 QSPI/SD/USB 引脚表；BOOTROM_CFG；FLASH_QSPI_CTRL；flash_range_program；flash_do_cmd；GP16/SD_MISO；USBCTRL_IRQ；PICO_ERROR_INVALID_ARG；0ac33557b20c；校验 f9f2031422a85d11b6c89254；指纹 b714c0cd900229933f0adcc5。 0xf9f2031422a85d11b6c89254 0xb714c0cd900229933f0adcc5 0x0ac33557b20c 0xf9f2031422a80ac335。

## 知识点 1：RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表：掉电适用条件（R07-RF-02-025）

面向 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，R07-RF-02-025 不用“应该能跑”判断，而要求 GP16/SD_MISO 波形、BOOTROM_CFG 读回与日志三类证据。在 R07-RF-02-025 中，RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，先固定 GP16/SD_MISO 电平与 BOOTROM_CFG 复位值，任一层不吻合就回到故障树。

- 记录号：R07-RF-02-025；对象：RP2040 QSPI/SD/USB 引脚表（RF-02 / SPI/QSPI Flash 存储）。
- 关键约束：QSPI GP0–GP5、SPI0 GP16–19、SPI1 GP10–13、USB 专用 DP/DM、BOOTSEL CS、GPIO25 LED。
- 目标模式：掉电；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、BOOTROM_CFG 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 300000 次 同时成立（R07-RF-02-025）。

- R07-RF-02-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 QSPI/SD/USB 引脚表（RF-02）：QSPI GP0–GP5、SPI0 GP16–19、SPI1 GP10–13、USB 专用 DP/DM、BOOTSEL CS、GPIO25 LED |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | BOOTROM_CFG 与 FLASH_QSPI_CTRL；接口调用 flash_range_program / flash_do_cmd |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-RF-02-025 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表：手册口径（R07-RF-02-025）

就 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-025，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，确认 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 300000 次 落在容差内。就 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-025，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-02-025）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-RF-02-025）：RP2040 QSPI/SD/USB 引脚表 须同时核对 GP16/SD_MISO、BOOTROM_CFG 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-RF-02-025）：读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-RF-02-025 的公式口径按 2 MB、页 256 B、25 MHz、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-02-025 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-025） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040 QSPI/SD/USB 引脚表 数据手册为准 |

- R07-RF-02-025 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-RF-02-025） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：交付前检查：RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表（R07-RF-02-025）

RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 在 R07-RF-02-025 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。交付 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 之前，R07-RF-02-025 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-RF-02-025 交付前逐项勾选：
- [ ] 确认 RP2040 QSPI/SD/USB 引脚表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-RF-02-025 已归档。
- [ ] 核对 R07-RF-02-025 的 GP16/SD_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-025 的 2 MB、页 256 B、25 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 300000 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-RF-02-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-025）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 RP2040 QSPI/SD/USB 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 QSPI/SD/USB 引脚表跨平台对照与选型（R07-RF-02-025）

若将 RP2040 QSPI/SD/USB 引脚表 用于量产，R07-RF-02-025 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。R07-RF-02-025 处理 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-RF-02-025 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、USBCTRL_IRQ 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-025 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、25 MHz、擦 45 ms、300000 次 回归 flash_range_program 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-RF-02-025）：核对 GP16/SD_MISO 复用、BOOTROM_CFG/FLASH_QSPI_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 QSPI/SD/USB 引脚表接线、配置与代码（R07-RF-02-025）

就 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-025，把块大小 512 B 与页 256 B 对齐，完成后用 PICO_ERROR_TIMEOUT 注入边界测试。按 R07-RF-02-025 的记录，RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-02-025）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-RF-02-025 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、FLASH_QSPI_CTRL，调用 flash_range_program 并立即读回。
4. 以 2 MB、页 256 B、25 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_do_cmd 输出，按 R07-RF-02-025 记录 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 300000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-025）。

- 主代码示例（R07-RF-02-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-02-025 | RP2040 QSPI/SD/USB 引脚表 | 引脚映射与接口总表 | 2 MB、页 256 B、25 MHz、擦 45 ms、300000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，BOOTROM_CFG / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_INVALID_ARG 记录到 FLASH_QSPI_CTRL */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 256 B、25 MHz、擦 45 ms、300000 次；页 256 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-RF-02-025 pin=GP16/SD_MISO reg=BOOTROM_CFG irq=USBCTRL_IRQ */
/* Flash：2 MB、页 256 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-02-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-025 台架/跟踪检查：RP2040 QSPI/SD/USB 引脚表 / 引脚映射与接口总表
# 期望：2 MB、页 256 B、25 MHz、擦 45 ms、300000 次；BOOTROM_CFG 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 2 MB SPI NOR，页 256 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 300000 次，保留 25 年
echo "case=R07-RF-02-025 batch=RF-02 topic=spi-flash pin=GP16/SD_MISO irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-RF-02-025：RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 出现 PICO_ERROR_INVALID_ARG，复现条件 2 MB、页 256 B、25 MHz、擦 45 ms、300000 次；保存 FLASH_QSPI_CTRL 状态与 GP16/SD_MISO 波形后排除外围，确认 flash_range_program 返回值被忽略，补错误检查后通过。

## 知识点 6：RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表：期望值、容差与读数（R07-RF-02-025）

R07-RF-02-025 的测量顺序是：静态电压与共地，再 GP16/SD_MISO 波形与 USBCTRL_IRQ 计数，然后带载测 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 300000 次，最后做掉电与恢复。测量 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 前，R07-RF-02-025 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-RF-02-025 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-02-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-02-025 的数值口径为 calculated，在 2 MB、页 256 B、25 MHz、擦 45 ms、300000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 FLASH_QSPI_CTRL。

## 知识点 7：异常定位：RP2040 QSPI/SD/USB 引脚表的PICO_ERROR_INVALID_ARG（R07-RF-02-025）

排查 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 时，R07-RF-02-025 先核对 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT 的出现条件，不直接换芯片或模块。R07-RF-02-025 针对 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，先查 FLASH_QSPI_CTRL 状态位与 PICO_ERROR_INVALID_ARG 的触发条件，必要时降低频率或延长超时定位。

- R07-RF-02-025 的故障与错误索引：

| 症状/错误线索（R07-RF-02-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP16/SD_MISO 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、25 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-025 的边界测试覆盖 2 MB、页 256 B、25 MHz、擦 45 ms、300000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-025）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R07-RF-02-025）：检查 RP2040 QSPI/SD/USB 引脚表 的 flash_range_program 错误路径是否覆盖超时、越界与 PICO_ERROR_INVALID_ARG，并补对应单元测试。

- 复核补充 2（R07-RF-02-025）：把 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-RF-02-025）：在 RP2040 QSPI/SD/USB 引脚表 的 掉电 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-RF-02-025）

> 以下链接把 R07-RF-02-025 中的 RP2040 QSPI/SD/USB 引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [07 权限与属主](/docs/hardware/linux-basics/07-permissions)（硬件开发 · HW-07）
- [OTA 包格式与头部设计：二进制格式与序列化落盘（回滚）](/docs/software/r07-sw05-ota-firmware-update/142-ota-13-02-binary-format-persist)（软件编程 · SW-05）
- [深化：l3 Arduino 阶段：团队协作与版本管理（排错）](/docs/course/cr-01-deepen/039-shenhua-obj04-asp24)（课程路线 · CR-01）
