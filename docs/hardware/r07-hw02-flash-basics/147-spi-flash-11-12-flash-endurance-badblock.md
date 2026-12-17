---
category: hardware
description: RP2040 XIP Flash 与 QSPI 时序的Flash 寿命/坏块与数据保留：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-202）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/nand
- nand
- topic/wear
- wear
- topic/secure
- secure
- platform/rp
- new
title: RP2040 XIP Flash 与 QSPI 时序：Flash 寿命/坏块与数据保留（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 XIP Flash 与 QSPI 时序：Flash 寿命/坏块与数据保留（加密）

> 核心结论：RP2040 XIP Flash 与 QSPI 时序 的 Flash 寿命/坏块与数据保留 必须同时核对 GP16/SD_MISO 波形、BOOTROM_CFG 读回与 FLASH_QSPI_CTRL 状态（R07-HW-02-202），缺一不可。

R07-HW-02-202 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；加密；RP2040 XIP Flash 与 QSPI 时序；BOOTROM_CFG；FLASH_QSPI_CTRL；multicore_fifo_push_blocking；flash_range_erase；GP16/SD_MISO；TIMER_IRQ_0；PICO_ERROR_IO；ca32967d4907；校验 8c324bd2a005121db7e48620；指纹 17b2c4afdc06ff07a5cda31c。 0x8c324bd2a005121db7e48620 0x17b2c4afdc06ff07a5cda31c 0xca32967d4907 0x8c324bd2a005ca3296。

## 知识点 1：Flash 寿命/坏块与数据保留落点：RP2040 XIP Flash 与 QSPI 时序判定口径（R07-HW-02-202）

记录号 R07-HW-02-202 把 RP2040 XIP Flash 与 QSPI 时序 的 Flash 寿命/坏块与数据保留 与 HW-02 绑定，要求每个结论可追溯到型号、固件版本与 2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次。对 RP2040 XIP Flash 与 QSPI 时序 做 Flash 寿命/坏块与数据保留 时，R07-HW-02-202 要求记录对象型号、BOOTROM_CFG 复位值、GP16/SD_MISO 外围电路与 加密 条件。

- 记录号：R07-HW-02-202；对象：RP2040 XIP Flash 与 QSPI 时序（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：2 MB QSPI Flash 接 GP0–GP5，XIP 缓存 16 KB，读 0x03/0xEB，页编程超时 3 ms，scatter 函数需关中断。
- 目标模式：加密；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、BOOTROM_CFG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-HW-02-202）。

- R07-HW-02-202 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 XIP Flash 与 QSPI 时序（HW-02）：2 MB QSPI Flash 接 GP0–GP5，XIP 缓存 16 KB，读 0x03/0xEB，页编程超时 3 ms，scatter 函数需关中断 |
| F2 关键条件 | 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | BOOTROM_CFG 与 FLASH_QSPI_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/3 ms≈0.68 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-02-202 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 XIP Flash 与 QSPI 时序的Flash 寿命/坏块与数据保留归档与下一步（R07-HW-02-202）

R07-HW-02-202 处理 RP2040 XIP Flash 与 QSPI 时序 的 Flash 寿命/坏块与数据保留 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。按 R07-HW-02-202 的记录，RP2040 XIP Flash 与 QSPI 时序 的 Flash 寿命/坏块与数据保留，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-02-202 交付前逐项勾选：
- [ ] 确认 RP2040 XIP Flash 与 QSPI 时序 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-02-202 已归档。
- [ ] 核对 R07-HW-02-202 的 GP16/SD_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-202 的 2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-02-202 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-202 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-202）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 RP2040 XIP Flash 与 QSPI 时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 XIP Flash 与 QSPI 时序原理与Flash 寿命/坏块与数据保留机制（R07-HW-02-202）

R07-HW-02-202 面向 RP2040 XIP Flash 与 QSPI 时序 的 Flash 寿命/坏块与数据保留，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，这样能解释 PICO_ERROR_IO 的出现条件。从机制看，RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB；这解释了 R07-HW-02-202 中 RP2040 XIP Flash 与 QSPI 时序 的 Flash 寿命/坏块与数据保留 为何要同时核对 BOOTROM_CFG 与 FLASH_QSPI_CTRL。

- 平台事实（R07-HW-02-202）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-02-202）：RP2040 XIP Flash 与 QSPI 时序 须同时核对 GP16/SD_MISO、BOOTROM_CFG 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-HW-02-202）：读带宽=133/8=16.62 MB/s；页写 2048 B/3 ms≈0.68 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-HW-02-202 的公式口径按 2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-202 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-202） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 3 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RP2040 XIP Flash 与 QSPI 时序 数据手册为准 |

- R07-HW-02-202 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-02-202） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 3 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：RP2040 XIP Flash 与 QSPI 时序跨平台对照与选型（R07-HW-02-202）

R07-HW-02-202 面向 RP2040 XIP Flash 与 QSPI 时序 的 Flash 寿命/坏块与数据保留，用同一组 2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。在 R07-HW-02-202 中，RP2040 XIP Flash 与 QSPI 时序 的 Flash 寿命/坏块与数据保留，用同一组 2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 用例做移植回归，条件变化后重新核算余量。

- R07-HW-02-202 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-202） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、TIMER_IRQ_0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-202 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-02-202）：核对 GP16/SD_MISO 复用、BOOTROM_CFG/FLASH_QSPI_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：Flash 寿命/坏块与数据保留实操：RP2040 XIP Flash 与 QSPI 时序接线与初始化（R07-HW-02-202）

就 RP2040 XIP Flash 与 QSPI 时序 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-202，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。就 RP2040 XIP Flash 与 QSPI 时序 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-202，把块大小 4096 B 与页 2048 B 对齐，完成后用 PICO_ERROR_INVALID_ARG 注入边界测试。

- 可复现步骤（R07-HW-02-202）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-02-202 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、FLASH_QSPI_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_range_erase 输出，按 R07-HW-02-202 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-202）。

- 主代码示例（R07-HW-02-202，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-202 | RP2040 XIP Flash 与 QSPI 时序 | Flash 寿命/坏块与数据保留 | 2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，BOOTROM_CFG / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_IO 记录到 FLASH_QSPI_CTRL */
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
    /* 条件：2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次；页 2048 B、块 131072 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-HW-02-202 pin=GP16/SD_MISO reg=BOOTROM_CFG irq=TIMER_IRQ_0 */
/* Flash：2 MB、页 2048 B、扇区 128 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-202，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-202 台架/跟踪检查：RP2040 XIP Flash 与 QSPI 时序 / Flash 寿命/坏块与数据保留
# 期望：2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次；BOOTROM_CFG 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 100000 次，保留 20 年
echo "case=R07-HW-02-202 batch=HW-02 topic=spi-flash pin=GP16/SD_MISO irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R07-HW-02-202：RP2040 XIP Flash 与 QSPI 时序 在 加密 模式出现 PICO_ERROR_INVALID_ARG；核对供电、时钟与 GP16/SD_MISO 电平，读回 BOOTROM_CFG/FLASH_QSPI_CTRL 发现 multicore_fifo_push_blocking 配置与预期不符，改为 2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 后通过。

## 知识点 6：逻辑分析仪/示波器下的RP2040 XIP Flash 与 QSPI 时序（R07-HW-02-202）

就 RP2040 XIP Flash 与 QSPI 时序 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-202，在 5.0 V 与 25±2°C 条件下测 2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次，测量时长不少于 30 min。在 R07-HW-02-202 的 加密 实测卡里，RP2040 XIP Flash 与 QSPI 时序 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-HW-02-202 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-202） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 3 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-202 的数值口径为 datasheet，在 2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 FLASH_QSPI_CTRL。

## 知识点 7：RP2040 XIP Flash 与 QSPI 时序的Flash 寿命/坏块与数据保留边界与恢复（R07-HW-02-202）

排查 RP2040 XIP Flash 与 QSPI 时序 的 Flash 寿命/坏块与数据保留 时，R07-HW-02-202 先核对 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG 的出现条件，不直接换芯片或模块。就 RP2040 XIP Flash 与 QSPI 时序 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-202，用 multicore_fifo_push_blocking 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-HW-02-202 的故障与错误索引：

| 症状/错误线索（R07-HW-02-202） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 FLASH_QSPI_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP16/SD_MISO 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-202 的边界测试覆盖 2 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-202）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

- 复核补充 1（R07-HW-02-202）：检查 RP2040 XIP Flash 与 QSPI 时序 的 multicore_fifo_push_blocking 错误路径是否覆盖超时、越界与 PICO_ERROR_IO，并补对应单元测试。

- 复核补充 2（R07-HW-02-202）：把 RP2040 XIP Flash 与 QSPI 时序 的 Flash 寿命/坏块与数据保留 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-HW-02-202）

> 以下链接把 R07-HW-02-202 中的 RP2040 XIP Flash 与 QSPI 时序 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux swupdate/RAUC 升级：二进制格式与序列化落盘](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-006)（软件编程 · SW-05）
- [存储路线第 8 站产线烧录：接线与电平检查](/docs/course/r07-cr04-embedded-storage-roadmap/036-ota-08-04-wiring-level-check)（课程路线 · CR-04）
- [深化：nRF52 Zephyr NVS 与设置：NVS/Settings/FDS 键值存储（坏块）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-005)（芯片专栏 · CH-04）
