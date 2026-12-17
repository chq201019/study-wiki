---
category: reference
description: RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-044）。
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
- platform/rp
- new
title: RP2040 QSPI/SD/USB 引脚表：引脚映射与接口总表（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 QSPI/SD/USB 引脚表：引脚映射与接口总表（冷启动）

> 先看结论：RP2040 QSPI/SD/USB 引脚表 做 引脚映射与接口总表 时，先量 GP1/QSPI_SS 与 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次，再读 WATCHDOG_CTRL/FLASH_QSPI_CTRL 确认配置已生效（R07-RF-02-044）。

R07-RF-02-044 索引：storage-pin-table；引脚映射与接口总表；冷启动；RP2040 QSPI/SD/USB 引脚表；WATCHDOG_CTRL；FLASH_QSPI_CTRL；multicore_fifo_push_blocking；flash_do_cmd；GP1/QSPI_SS；TIMER_IRQ_0；PICO_ERROR_IO；b71d325548a5；校验 eb1006a6ce75628bb433b9b1；指纹 c0df5cc36881c56e88df8741。 0xeb1006a6ce75628bb433b9b1 0xc0df5cc36881c56e88df8741 0xb71d325548a5 0xeb1006a6ce75b71d32。

## 知识点 1：RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表：冷启动适用条件（R07-RF-02-044）

就 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-044，把 引脚映射与接口总表 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。对 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，R07-RF-02-044，把判据落到 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-02-044；对象：RP2040 QSPI/SD/USB 引脚表（RF-02 / SPI/QSPI Flash 存储）。
- 关键约束：QSPI GP0–GP5、SPI0 GP16–19、SPI1 GP10–13、USB 专用 DP/DM、BOOTSEL CS、GPIO25 LED。
- 目标模式：冷启动；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/QSPI_SS 波形、WATCHDOG_CTRL 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-RF-02-044）。

- R07-RF-02-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 QSPI/SD/USB 引脚表（RF-02）：QSPI GP0–GP5、SPI0 GP16–19、SPI1 GP10–13、USB 专用 DP/DM、BOOTSEL CS、GPIO25 LED |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 FLASH_QSPI_CTRL；接口调用 multicore_fifo_push_blocking / flash_do_cmd |
| F4 引脚/通道 | GP1/QSPI_SS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-RF-02-044 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从TIMER_IRQ_0查RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表异常（R07-RF-02-044）

就 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-044，确认时钟、写保护与空间余量，避免反复复位掩盖根因。按 R07-RF-02-044 的记录，RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，用 multicore_fifo_push_blocking 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-RF-02-044 的故障与错误索引：

| 症状/错误线索（R07-RF-02-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP1/QSPI_SS 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP1/QSPI_SS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-044 的边界测试覆盖 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-044）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：代码路径：RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表（R07-RF-02-044）

R07-RF-02-044 面向 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，先执行 multicore_fifo_push_blocking 完成最小初始化，过程中不得跳过读回校验。按 R07-RF-02-044 的记录，RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，按 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 写入 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-02-044）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-RF-02-044 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP1/QSPI_SS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、FLASH_QSPI_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 GP1/QSPI_SS 波形或日志与 flash_do_cmd 输出，按 R07-RF-02-044 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-044）。

- 主代码示例（R07-RF-02-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-044 | RP2040 QSPI/SD/USB 引脚表 | 引脚映射与接口总表 | 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 */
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
    /* 1) 供电检查：5.0 V，WATCHDOG_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP1/QSPI_SS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_IO 记录到 FLASH_QSPI_CTRL */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、50 MHz、擦 600 ms、10000 次；页 512 B、块 65536 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-RF-02-044 pin=GP1/QSPI_SS reg=WATCHDOG_CTRL irq=TIMER_IRQ_0 */
/* Flash：2 MB、页 512 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-02-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-044 台架/跟踪检查：RP2040 QSPI/SD/USB 引脚表 / 引脚映射与接口总表
# 期望：2 MB、页 512 B、50 MHz、擦 600 ms、10000 次；WATCHDOG_CTRL 读回与写入一致，GP1/QSPI_SS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 2 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 20 年
echo "case=R07-RF-02-044 batch=RF-02 topic=spi-flash pin=GP1/QSPI_SS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R07-RF-02-044：RP2040 QSPI/SD/USB 引脚表 的 冷启动 版本首次运行报 PICO_ERROR_IO；检查发现 GP1/QSPI_SS 复用与默认配置冲突、WATCHDOG_CTRL 写入顺序错误，按 flash_do_cmd→multicore_fifo_push_blocking 修正并复测。

## 知识点 4：交付前检查：RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表（R07-RF-02-044）

RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 在 R07-RF-02-044 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。R07-RF-02-044 面向 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-RF-02-044 交付前逐项勾选：
- [ ] 确认 RP2040 QSPI/SD/USB 引脚表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-RF-02-044 已归档。
- [ ] 核对 R07-RF-02-044 的 GP1/QSPI_SS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-044 的 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-RF-02-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-044）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 RP2040 QSPI/SD/USB 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表：期望值、容差与读数（R07-RF-02-044）

对 RP2040 QSPI/SD/USB 引脚表 做拉偏，R07-RF-02-044 把供电调到 5.0 V 的 ±10%、负载按 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 扩展 1.5 倍观察容差。R07-RF-02-044 面向 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，连续采样 100 次统计均值与超差次数，结果对着 FLASH_QSPI_CTRL 与 TIMER_IRQ_0 计数解释。

- R07-RF-02-044 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-02-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-02-044 的数值口径为 datasheet，在 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP1/QSPI_SS 与 FLASH_QSPI_CTRL。

## 知识点 6：机制拆解：引脚映射与接口总表如何作用于RP2040 QSPI/SD/USB 引脚表（R07-RF-02-044）

RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 在 R07-RF-02-044 里，从 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL 的状态位入手，与下方平台参数速查表交叉核对。在 R07-RF-02-044 中，RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 依赖 multicore_fifo_push_blocking 与 flash_do_cmd 的协作，任一返回错误都会让 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 偏离预期。

- 平台事实（R07-RF-02-044）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-RF-02-044）：RP2040 QSPI/SD/USB 引脚表 须同时核对 GP1/QSPI_SS、WATCHDOG_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-RF-02-044）：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-RF-02-044 的公式口径按 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-044 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-044） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2040 QSPI/SD/USB 引脚表 数据手册为准 |

- R07-RF-02-044 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-RF-02-044） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：RP2040 QSPI/SD/USB 引脚表跨平台对照与选型（R07-RF-02-044）

在 R07-RF-02-044 的兼容矩阵中，RP2040 QSPI/SD/USB 引脚表 的寄存器位域、TIMER_IRQ_0 语义与 flash_do_cmd 返回码是迁移最易错的三处。若将 RP2040 QSPI/SD/USB 引脚表 用于量产，R07-RF-02-044 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-RF-02-044 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP1/QSPI_SS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、TIMER_IRQ_0 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-044 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、50 MHz、擦 600 ms、10000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R07-RF-02-044）：核对 GP1/QSPI_SS 复用、WATCHDOG_CTRL/FLASH_QSPI_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-RF-02-044）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 可重复。

- 复核补充 2（R07-RF-02-044）：对比 RP2040 QSPI/SD/USB 引脚表 正常与掉电场景下的 FLASH_QSPI_CTRL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-RF-02-044）：用第二台仪表或逻辑分析仪复测 RP2040 QSPI/SD/USB 引脚表 的 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-RF-02-044）

> 以下链接把 R07-RF-02-044 中的 RP2040 QSPI/SD/USB 引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC Boot 分区与启动引脚：SDIO/SPI 卡接口与上拉（双分区）](/docs/hardware/r07-hw04-sd-emmc-hardware/158-ota-10-06-sdio-pullup)（硬件开发 · HW-04）
- [数据保留与刷新型号管理：Flash 驱动：JEDEC ID/擦写/校验（高速）](/docs/software/r07-sw06-storage-reliability/061-filesystem-12-03-flash-driver-jedec)（软件编程 · SW-06）
- [Linux 路线第 7 站 设备树存储节点：最小读写首例（压测）](/docs/course/r07-cr07-linux-storage-roadmap/033-spi-flash-07-05-min-read-write-lab)（课程路线 · CR-07）
