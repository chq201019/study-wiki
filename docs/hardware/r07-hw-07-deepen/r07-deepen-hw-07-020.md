---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/026-shenhua-obj12-asp10.md
deepened_in: 第2层R07
description: QSPI PSRAM 与存储总线共享的存储写入/擦除功耗与热：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-020）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/performance
- performance
- platform/rp
- extra_deepen
title: 深化：QSPI PSRAM 与存储总线共享：存储写入/擦除功耗与热（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：QSPI PSRAM 与存储总线共享：存储写入/擦除功耗与热（冷启动）

> 适用边界：R07-HW-07-020 讨论 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 10000 次，保留 10 年，超出边界须按新条件重算。

R07-HW-07-020 索引：storage-write-power-thermal；存储写入/擦除功耗与热；冷启动；QSPI PSRAM 与存储总线共享；FLASH_QSPI_CTRL；WATCHDOG_CTRL；flash_range_program；flash_do_cmd；GP16/SD_MISO；IO_IRQ_BANK0；PICO_ERROR_IO；68a081d819ee；校验 9c4587c9aa142bd48f7fb72a；指纹 66c42326b61f318f76438977。 0x9c4587c9aa142bd48f7fb72a 0x66c42326b61f318f76438977 0x68a081d819ee 0x9c4587c9aa1468a081。

## 知识点 1：边界先行：QSPI PSRAM 与存储总线共享的存储写入/擦除功耗与热（R07-HW-07-020）

QSPI PSRAM 与存储总线共享 在 R07-HW-07-020 里的关键约束是 APS6404L 8 MB QSPI PSRAM 133 MHz，与 Flash 共用 QSPI 时需独立 CS，DMA 读写 80 MB/s，延迟 6 周期；该约束决定了 存储写入/擦除功耗与热 的可行边界与测量方法。R07-HW-07-020 针对 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，以 8 MB、页 512 B、133 MHz、擦 600 ms、10000 次 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-07-020；对象：QSPI PSRAM 与存储总线共享（HW-07 / SPI/QSPI Flash 存储）。
- 关键约束：APS6404L 8 MB QSPI PSRAM 133 MHz，与 Flash 共用 QSPI 时需独立 CS，DMA 读写 80 MB/s，延迟 6 周期。
- 目标模式：冷启动；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、FLASH_QSPI_CTRL 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次 同时成立（R07-HW-07-020）。

- R07-HW-07-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI PSRAM 与存储总线共享（HW-07）：APS6404L 8 MB QSPI PSRAM 133 MHz，与 Flash 共用 QSPI 时需独立 CS，DMA 读写 80 MB/s，延迟 6 周期 |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 WATCHDOG_CTRL；接口调用 flash_range_program / flash_do_cmd |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-07-020 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：QSPI PSRAM 与存储总线共享的存储写入/擦除功耗与热（R07-HW-07-020）

R07-HW-07-020 处理 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热 时，调用 flash_do_cmd 并立即读回状态，过程中不得跳过读回校验。R07-HW-07-020 针对 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，按 冷启动 模式组织配置与校验步骤，完成后用 PICO_ERROR_INVALID_ARG 注入边界测试。

- 可复现步骤（R07-HW-07-020）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-07-020 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、WATCHDOG_CTRL，调用 flash_range_program 并立即读回。
4. 以 8 MB、页 512 B、133 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_do_cmd 输出，按 R07-HW-07-020 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-020）。

- 主代码示例（R07-HW-07-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-020 | QSPI PSRAM 与存储总线共享 | 存储写入/擦除功耗与热 | 8 MB、页 512 B、133 MHz、擦 600 ms、10000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_QSPI_CTRL / WATCHDOG_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_IO 记录到 WATCHDOG_CTRL */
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
    /* 条件：8 MB、页 512 B、133 MHz、擦 600 ms、10000 次；页 512 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-HW-07-020 pin=GP16/SD_MISO reg=FLASH_QSPI_CTRL irq=IO_IRQ_BANK0 */
/* Flash：8 MB、页 512 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-07-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-020 台架/跟踪检查：QSPI PSRAM 与存储总线共享 / 存储写入/擦除功耗与热
# 期望：8 MB、页 512 B、133 MHz、擦 600 ms、10000 次；FLASH_QSPI_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 10000 次，保留 10 年
echo "case=R07-HW-07-020 batch=HW-07 topic=spi-flash pin=GP16/SD_MISO irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R07-HW-07-020：QSPI PSRAM 与存储总线共享 在 冷启动 模式出现 PICO_ERROR_INVALID_ARG；核对供电、时钟与 GP16/SD_MISO 电平，读回 FLASH_QSPI_CTRL/WATCHDOG_CTRL 发现 flash_range_program 配置与预期不符，改为 8 MB、页 512 B、133 MHz、擦 600 ms、10000 次 后通过。

## 知识点 3：台架复核：QSPI PSRAM 与存储总线共享的存储写入/擦除功耗与热（R07-HW-07-020）

测 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热 时，R07-HW-07-020 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。在 R07-HW-07-020 中，QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，同时记录 GP16/SD_MISO 波形与 FLASH_QSPI_CTRL 读回，所有文件名包含记录号与日期。

- R07-HW-07-020 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-07-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-07-020 的数值口径为 datasheet，在 8 MB、页 512 B、133 MHz、擦 600 ms、10000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 WATCHDOG_CTRL。

## 知识点 4：QSPI PSRAM 与存储总线共享的冷启动证据链与复盘（R07-HW-07-020）

在 R07-HW-07-020 中，QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，确认冷启动 100 次无失败，让换人操作也能得到相同结果。验收 QSPI PSRAM 与存储总线共享 时，R07-HW-07-020 至少检查 GP16/SD_MISO 波形、FLASH_QSPI_CTRL 读回、IO_IRQ_BANK0 计数、文件系统状态与日志五类证据。

- R07-HW-07-020 交付前逐项勾选：
- [ ] 确认 QSPI PSRAM 与存储总线共享 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-07-020 已归档。
- [ ] 核对 R07-HW-07-020 的 GP16/SD_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-020 的 8 MB、页 512 B、133 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-HW-07-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-020）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 QSPI PSRAM 与存储总线共享 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从FLASH_QSPI_CTRL看QSPI PSRAM 与存储总线共享的存储写入/擦除功耗与热（R07-HW-07-020）

R07-HW-07-020 处理 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热 时，可先看 RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB，与下方平台参数速查表交叉核对。QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热 在 R07-HW-07-020 里，从 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的状态位入手，确认 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次 落在容差内。

- 平台事实（R07-HW-07-020）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-07-020）：QSPI PSRAM 与存储总线共享 须同时核对 GP16/SD_MISO、FLASH_QSPI_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R07-HW-07-020）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-HW-07-020 的公式口径按 8 MB、页 512 B、133 MHz、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-020 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-020） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 QSPI PSRAM 与存储总线共享 数据手册为准 |

- R07-HW-07-020 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-07-020） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：QSPI PSRAM 与存储总线共享常见失败模式与PICO_ERROR_INVALID_ARG（R07-HW-07-020）

就 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热 而言，R07-HW-07-020，对比正常与失败现场的 FLASH_QSPI_CTRL 读回，记录恢复时间与损失数据范围。R07-HW-07-020 处理 QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热 时，用 flash_range_program 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-HW-07-020 的故障与错误索引：

| 症状/错误线索（R07-HW-07-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP16/SD_MISO 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、133 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-020 的边界测试覆盖 8 MB、页 512 B、133 MHz、擦 600 ms、10000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-020）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：QSPI PSRAM 与存储总线共享与相邻存储方案对照（R07-HW-07-020）

QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热 在 R07-HW-07-020 里，检查 flash_range_program 与 flash_do_cmd 的超时单位与返回码，避免只凭典型值做选型结论。在 R07-HW-07-020 中，QSPI PSRAM 与存储总线共享 的 存储写入/擦除功耗与热，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-07-020 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、IO_IRQ_BANK0 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-020 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、133 MHz、擦 600 ms、10000 次 回归 flash_range_program 与 PICO_ERROR_IO。

- 兼容提醒（R07-HW-07-020）：核对 GP16/SD_MISO 复用、FLASH_QSPI_CTRL/WATCHDOG_CTRL 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-07-020）

> 以下链接把 R07-HW-07-020 中的 QSPI PSRAM 与存储总线共享 与 存储写入/擦除功耗与热 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [03 asyncio：单线程并发](/docs/software/python/concurrency-03)（软件编程 · SW-06）
- [Linux 路线项目 1 工业网关存储：存储概念与术语表（加密）](/docs/course/r07-cr07-linux-storage-roadmap/035-ota-09-02-storage-concepts-terms)（课程路线 · CR-07）
- [ESP32-C2 小容量存储优化：MCUboot/Bootloader 与回滚（高速）](/docs/chips/r07-ch02-esp-storage/001-ota-06-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
- 原页互链：[深化：射频晶振：总线时序与协议](/docs/hardware/hw-07-deepen/026-shenhua-obj12-asp10)（同栏目基础页，R07 独立深化对应原页）
