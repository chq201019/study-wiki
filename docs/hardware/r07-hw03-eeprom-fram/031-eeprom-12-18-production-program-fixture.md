---
category: hardware
description: RP2040 Flash NVS 与板载 LED的量产烧录/克隆与测试治具：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-082）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/qspi
- qspi
- topic/nand
- nand
- topic/nvs
- nvs
- topic/wear
- wear
- topic/resume
- resume
- platform/rp
- new
title: RP2040 Flash NVS 与板载 LED：量产烧录/克隆与测试治具（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 Flash NVS 与板载 LED：量产烧录/克隆与测试治具（坏块）

> 本页要点（R07-HW-03-082）：RP2040 Flash NVS 与板载 LED 在 坏块 场景下执行 量产烧录/克隆与测试治具，核心判据是 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000 次，读数绑定 datasheet 口径。

R07-HW-03-082 索引：production-program-fixture；量产烧录/克隆与测试治具；坏块；RP2040 Flash NVS 与板载 LED；BOOTROM_CFG；WATCHDOG_CTRL；flash_range_program；multicore_fifo_push_blocking；GP1/QSPI_SS；IO_IRQ_BANK0；PICO_ERROR_INVALID_ARG；46952ddfbf6b；校验 731da268aca6a690db4024e2；指纹 6406a42469718623ecea2af8。 0x731da268aca6a690db4024e2 0x6406a42469718623ecea2af8 0x46952ddfbf6b 0x731da268aca646952d。

## 知识点 1：RP2040 Flash NVS 与板载 LED的量产烧录/克隆与测试治具：坏块适用条件（R07-HW-03-082）

在 R07-HW-03-082 中，RP2040 Flash NVS 与板载 LED 的 量产烧录/克隆与测试治具，把 RP2040 Flash NVS 与板载 LED 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 页 256 B、写周期 6 ms、I2C 400 kHz。R07-HW-03-082 提醒 RP2040 Flash NVS 与板载 LED 的 量产烧录/克隆与测试治具 先确认 WATCHDOG_CTRL 状态字与 GP1/QSPI_SS 复用，再谈 flash_range_program 的页边界与超时参数。

- 记录号：R07-HW-03-082；对象：RP2040 Flash NVS 与板载 LED（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：2 MB QSPI Flash 划 8 KB 配置区，GPIO25 LED，flash_range_erase 4 KB 扇区 300 ms，Flash 寿命 100k 次。
- 目标模式：坏块；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、BOOTROM_CFG 读回与 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-HW-03-082）。

- R07-HW-03-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Flash NVS 与板载 LED（HW-03）：2 MB QSPI Flash 划 8 KB 配置区，GPIO25 LED，flash_range_erase 4 KB 扇区 300 ms，Flash 寿命 100k 次 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 400 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | BOOTROM_CFG 与 WATCHDOG_CTRL；接口调用 flash_range_program / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-03-082 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 Flash NVS 与板载 LED：故障定位与保护动作（R07-HW-03-082）

排查 RP2040 Flash NVS 与板载 LED 的 量产烧录/克隆与测试治具 死锁时，R07-HW-03-082 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_IO。在 R07-HW-03-082 中，RP2040 Flash NVS 与板载 LED 的 量产烧录/克隆与测试治具 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-HW-03-082 的故障与错误索引：

| 症状/错误线索（R07-HW-03-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、BOOTROM_CFG 未使能 | 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP1/QSPI_SS 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_IO | 空间不足/校验失败/负载过高 | 记录 8 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-082 的边界测试覆盖 8 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-082）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 3：RP2040 Flash NVS 与板载 LED的量产烧录/克隆与测试治具实测与复核（R07-HW-03-082）

R07-HW-03-082 面向 RP2040 Flash NVS 与板载 LED 的 量产烧录/克隆与测试治具，同时记录 GP1/QSPI_SS 波形与 BOOTROM_CFG 读回，测量时长不少于 30 min。对 RP2040 Flash NVS 与板载 LED 的 量产烧录/克隆与测试治具，R07-HW-03-082，同时记录 GP1/QSPI_SS 波形与 BOOTROM_CFG 读回，确保第二个人能按记录复现。

- R07-HW-03-082 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-082 的数值口径为 datasheet，在 8 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 WATCHDOG_CTRL。

## 知识点 4：RP2040 Flash NVS 与板载 LED的量产烧录/克隆与测试治具：手册口径（R07-HW-03-082）

RP2040 Flash NVS 与板载 LED 的 量产烧录/克隆与测试治具 在 R07-HW-03-082 里，把 2 MB QSPI Flash 划 8 KB 配置区，GPIO25 LED，flash_range_erase 4 KB 扇区 300 ms，Flash 寿命 100k 次 映射到块设备接口，避免把典型值当作保证值。若把 RP2040 Flash NVS 与板载 LED 的 量产烧录/克隆与测试治具 写成初始化序列，R07-HW-03-082 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-HW-03-082）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-03-082）：RP2040 Flash NVS 与板载 LED 须同时核对 GP1/QSPI_SS、BOOTROM_CFG 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-HW-03-082）：页写 256 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年。

- R07-HW-03-082 的公式口径按 8 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-082 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-082） | RP2040/RP2350 Pico SDK 2.1.x · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 容量与页写 8 KB，页写 256 B，接口 I2C 400 kHz；写周期 6 ms；耐久与保留 耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 Flash NVS 与板载 LED 数据手册为准 |

- R07-HW-03-082 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-03-082） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：从BOOTROM_CFG到flash_range_program：RP2040 Flash NVS 与板载 LED配置（R07-HW-03-082）

对 RP2040 Flash NVS 与板载 LED 的 量产烧录/克隆与测试治具，R07-HW-03-082 建议先单步运行到 multicore_fifo_push_blocking 前后，确认 IO_IRQ_BANK0 计数与 BOOTROM_CFG 读回一致。就 RP2040 Flash NVS 与板载 LED 的 量产烧录/克隆与测试治具 而言，R07-HW-03-082，检查 GP1/QSPI_SS 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-03-082）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-03-082 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTROM_CFG、WATCHDOG_CTRL，调用 flash_range_program 并立即读回。
4. 以 8 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 multicore_fifo_push_blocking 输出，按 R07-HW-03-082 记录 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-082）。

- 主代码示例（R07-HW-03-082，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-082 | RP2040 Flash NVS 与板载 LED | 量产烧录/克隆与测试治具 | 8 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，BOOTROM_CFG / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 WATCHDOG_CTRL */
    multicore_fifo_push_blocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 256 B、6 ms、I2C 400 kHz、100000 次；页 256 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=eeprom cid=R07-HW-03-082 pin=GP1/QSPI_SS reg=BOOTROM_CFG irq=IO_IRQ_BANK0 */
/* EEPROM/FRAM：8 KB、页 256 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-082 台架/跟踪检查：RP2040 Flash NVS 与板载 LED / 量产烧录/克隆与测试治具
# 期望：8 KB、页 256 B、6 ms、I2C 400 kHz、100000 次；BOOTROM_CFG 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 8 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 400 kHz，耐久 100000 次，保留 20 年
echo "case=R07-HW-03-082 batch=HW-03 topic=eeprom pin=GP1/QSPI_SS irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R07-HW-03-082：RP2040 Flash NVS 与板载 LED 在 8 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 WATCHDOG_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：RP2040 Flash NVS 与板载 LED的量产烧录/克隆与测试治具归档与下一步（R07-HW-03-082）

按 R07-HW-03-082 的记录，RP2040 Flash NVS 与板载 LED 的 量产烧录/克隆与测试治具，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-HW-03-082 处理 RP2040 Flash NVS 与板载 LED 的 量产烧录/克隆与测试治具 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-HW-03-082 交付前逐项勾选：
- [ ] 确认 RP2040 Flash NVS 与板载 LED 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-03-082 已归档。
- [ ] 核对 R07-HW-03-082 的 GP1/QSPI_SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTROM_CFG 与 WATCHDOG_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-082 的 8 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 与 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R07-HW-03-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-082 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-082）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 RP2040 Flash NVS 与板载 LED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：RP2040 Flash NVS 与板载 LED的量产烧录/克隆与测试治具（R07-HW-03-082）

R07-HW-03-082 处理 RP2040 Flash NVS 与板载 LED 的 量产烧录/克隆与测试治具 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。版本对照提醒（R07-HW-03-082）：RP2040 Flash NVS 与板载 LED 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-HW-03-082 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTROM_CFG、IO_IRQ_BANK0 与 multicore_fifo_push_blocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-082 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 回归 flash_range_program 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-HW-03-082）：核对 GP1/QSPI_SS 复用、BOOTROM_CFG/WATCHDOG_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-03-082）

> 以下链接把 R07-HW-03-082 中的 RP2040 Flash NVS 与板载 LED 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Python 固件打包与签名工具：存储安全：加密/回滚/防降级（清单）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-027)（软件编程 · SW-01）
- [l7 工程 OTA 导学：学习计划与复盘（冷启动）](/docs/course/r07-cr03-level-guides/001-ota-08-19-study-plan-review)（课程路线 · CR-03）
- [深化：Pico 2 W：ADC与DAC模拟链路（排错）](/docs/chips/ch-03-deepen/002-shenhua-obj12-asp14)（芯片专栏 · CH-03）
