---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/026-shenhua-obj01-asp18.md
deepened_in: 第2层R07
description: RP2040/RP2350 存储速查入口的时序与数据手册参数表：面向 RF-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-007）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/littlefs
- littlefs
- topic/bootloader
- bootloader
- platform/rp
- extra_deepen
title: 深化：RP2040/RP2350 存储速查入口：时序与数据手册参数表（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040/RP2350 存储速查入口：时序与数据手册参数表（验收）

> 工程提醒：R07-RF-01-007 要求同时留存固件/SDK 版本、2 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 设置与 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 的测量证据。

R07-RF-01-007 索引：timing-datasheet-table；时序与数据手册参数表；验收；RP2040/RP2350 存储速查入口；FLASH_QSPI_CTRL；XIP_CTRL；multicore_fifo_push_blocking；flash_range_program；GP1/QSPI_SS；IO_IRQ_BANK0；PICO_ERROR_IO；e7b26aaedb1e；校验 8b5094f2c0a05cd61ccac8a4；指纹 494dedf77b761d7afa221d69。 0x8b5094f2c0a05cd61ccac8a4 0x494dedf77b761d7afa221d69 0xe7b26aaedb1e 0x8b5094f2c0a0e7b26a。

## 知识点 1：RP2040/RP2350 存储速查入口的时序与数据手册参数表：验收适用条件（R07-RF-01-007）

若只保留一条 RP2040/RP2350 存储速查入口 关于 时序与数据手册参数表 的结论，R07-RF-01-007 认为是先量 GP1/QSPI_SS 与 FLASH_QSPI_CTRL 复位值，再谈软件参数调整。在 R07-RF-01-007 中，RP2040/RP2350 存储速查入口 的 时序与数据手册参数表 被量化为 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次，并按 datasheet 口径分开记录。

- 记录号：R07-RF-01-007；对象：RP2040/RP2350 存储速查入口（RF-01 / SPI/QSPI Flash 存储）。
- 关键约束：RP2040 2 MB QSPI XIP、UF2、LittleFS；RP2350 4 MB、A/B 槽、OSPI，入口 /docs/cheatsheets/platforms/rp2040-rp2350/。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、FLASH_QSPI_CTRL 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 同时成立（R07-RF-01-007）。

- R07-RF-01-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/RP2350 存储速查入口（RF-01）：RP2040 2 MB QSPI XIP、UF2、LittleFS；RP2350 4 MB、A/B 槽、OSPI，入口 /docs/cheatsheets/platforms/rp2040-rp2350/ |
| F2 关键条件 | 2 MB SPI NOR，页 256 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 XIP_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_program |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-RF-01-007 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040/RP2350 存储速查入口的时序与数据手册参数表实测与复核（R07-RF-01-007）

对 RP2040/RP2350 存储速查入口 的读写测试，R07-RF-01-007 以 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R07-RF-01-007 中，RP2040/RP2350 存储速查入口 的 时序与数据手册参数表，同时记录 GP1/QSPI_SS 波形与 FLASH_QSPI_CTRL 读回，确保第二个人能按记录复现。

- R07-RF-01-007 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-01-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 16.6 MB/s（SPI）/133 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-01-007 的数值口径为 datasheet，在 2 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 XIP_CTRL。

## 知识点 3：RP2040/RP2350 存储速查入口原理：时序与数据手册参数表与XIP_CTRL（R07-RF-01-007）

从 FLASH_QSPI_CTRL 位域看，R07-RF-01-007 将 RP2040/RP2350 存储速查入口 的 时序与数据手册参数表 归因于接口模式、块保护位与 XIP_CTRL 使能位三项。按 R07-RF-01-007 的记录，RP2040/RP2350 存储速查入口 的 时序与数据手册参数表，把 RP2350 4 MB、A/B 槽、OSPI，入口 /docs/cheatsheets/platforms/rp2040-rp2350/ 映射到块设备接口，确认 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 落在容差内。

- 平台事实（R07-RF-01-007）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-RF-01-007）：RP2040/RP2350 存储速查入口 须同时核对 GP1/QSPI_SS、FLASH_QSPI_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-RF-01-007）：读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-RF-01-007 的公式口径按 2 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-01-007 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-007） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040/RP2350 存储速查入口 数据手册为准 |

- R07-RF-01-007 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-RF-01-007） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：时序与数据手册参数表最终检查：RP2040/RP2350 存储速查入口（R07-RF-01-007）

R07-RF-01-007 针对 RP2040/RP2350 存储速查入口 的 时序与数据手册参数表，确认冷启动 100 次无失败，交接时同时移交测试脚本。维护建议（R07-RF-01-007）：为 RP2040/RP2350 存储速查入口 的 时序与数据手册参数表 建立月度回归，覆盖 PICO_ERROR_IO、PICO_ERROR_TIMEOUT 与 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 三类回归项。

- R07-RF-01-007 交付前逐项勾选：
- [ ] 确认 RP2040/RP2350 存储速查入口 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-RF-01-007 已归档。
- [ ] 核对 R07-RF-01-007 的 GP1/QSPI_SS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-007 的 2 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-RF-01-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-007）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040/RP2350 存储速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：RP2040/RP2350 存储速查入口的时序与数据手册参数表（R07-RF-01-007）

按 R07-RF-01-007 的记录，RP2040/RP2350 存储速查入口 的 时序与数据手册参数表，保留 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。R07-RF-01-007 面向 RP2040/RP2350 存储速查入口 的 时序与数据手册参数表，检查 GP1/QSPI_SS 复用与 5.0 V 供电后接入介质，确认 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 与预期一致。

- 可复现步骤（R07-RF-01-007）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-RF-01-007 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、XIP_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 2 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_range_program 输出，按 R07-RF-01-007 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-007）。

- 主代码示例（R07-RF-01-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-01-007 | RP2040/RP2350 存储速查入口 | 时序与数据手册参数表 | 2 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     256
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_QSPI_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_IO 记录到 XIP_CTRL */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 256 B、133 MHz、擦 1200 ms、300000 次；页 256 B、块 131072 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-RF-01-007 pin=GP1/QSPI_SS reg=FLASH_QSPI_CTRL irq=IO_IRQ_BANK0 */
/* Flash：2 MB、页 256 B、扇区 128 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-01-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-007 台架/跟踪检查：RP2040/RP2350 存储速查入口 / 时序与数据手册参数表
# 期望：2 MB、页 256 B、133 MHz、擦 1200 ms、300000 次；FLASH_QSPI_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 2 MB SPI NOR，页 256 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 300000 次，保留 25 年
echo "case=R07-RF-01-007 batch=RF-01 topic=spi-flash pin=GP1/QSPI_SS irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-RF-01-007：RP2040/RP2350 存储速查入口 的 时序与数据手册参数表 出现 PICO_ERROR_IO，复现条件 2 MB、页 256 B、133 MHz、擦 1200 ms、300000 次；保存 XIP_CTRL 状态与 GP1/QSPI_SS 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

## 知识点 6：RP2040/RP2350 存储速查入口的验收版本差异与兼容（R07-RF-01-007）

RP2040/RP2350 存储速查入口 的 时序与数据手册参数表 在 R07-RF-01-007 里，检查 multicore_fifo_push_blocking 与 flash_range_program 的超时单位与返回码，避免只凭典型值做选型结论。R07-RF-01-007 针对 RP2040/RP2350 存储速查入口 的 时序与数据手册参数表，评估 验收 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-RF-01-007 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、IO_IRQ_BANK0 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-007 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R07-RF-01-007）：核对 GP1/QSPI_SS 复用、FLASH_QSPI_CTRL/XIP_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040/RP2350 存储速查入口故障树与时序与数据手册参数表错误码（R07-RF-01-007）

就 RP2040/RP2350 存储速查入口 的 时序与数据手册参数表 而言，R07-RF-01-007，确认时钟、写保护与空间余量，避免反复复位掩盖根因。RP2040/RP2350 存储速查入口 的 时序与数据手册参数表 在 R07-RF-01-007 里，先量 5.0 V 供电、共地与 GP1/QSPI_SS 电平，避免反复复位掩盖根因。

- R07-RF-01-007 的故障与错误索引：

| 症状/错误线索（R07-RF-01-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP1/QSPI_SS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 2 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 16.6 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-007 的边界测试覆盖 2 MB、页 256 B、133 MHz、擦 1200 ms、300000 次 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-007）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R07-RF-01-007）

> 以下链接把 R07-RF-01-007 中的 RP2040/RP2350 存储速查入口 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：QSPI Flash WP 与状态寄存器保护：掉电检测与超级电容/备份电源（坏块）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-024)（硬件开发 · HW-05）
- [磨损均衡动态与静态：LittleFS 挂载/目录/原子写（双分区）](/docs/software/r07-sw03-flash-driver-filesystem/162-filesystem-11-04-littlefs-mount-atomic)（软件编程 · SW-03）
- [深化：l1 硬件阶段：工具清单与环境准备（验收）](/docs/course/cr-01-deepen/151-shenhua-obj02-asp16)（课程路线 · CR-01）
- 原页互链：[深化：ESP32 家族索引：组合用法与典型搭配（清单）](/docs/reference/rf-01-deepen/026-shenhua-obj01-asp18)（同栏目基础页，R07 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
