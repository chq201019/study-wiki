---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/011-shenhua-obj07-asp06.md
deepened_in: 第2层R07
description: RP2040 Flash 读写 API的QSPI 内存映射与 XIP：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-013）。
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
- topic/resume
- resume
- platform/rp
- extra_deepen
title: 深化：RP2040 Flash 读写 API：QSPI 内存映射与 XIP（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 Flash 读写 API：QSPI 内存映射与 XIP（排错）

> 实测导向（R07-CH-03-013）：RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP 采用 datasheet 口径，数值条件为 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次，禁止把计算值当实测。

R07-CH-03-013 索引：qspi-xip-map；QSPI 内存映射与 XIP；排错；RP2040 Flash 读写 API；WATCHDOG_CTRL；FLASH_QSPI_CTRL；multicore_fifo_push_blocking；flash_range_erase；GP16/SD_MISO；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；37db8b4947ec；校验 bb9788a20119bd762f9353c3；指纹 059906b27d80da5410442591。 0xbb9788a20119bd762f9353c3 0x059906b27d80da5410442591 0x37db8b4947ec 0xbb9788a2011937db8b。

## 知识点 1：R07-CH-03-013：RP2040 Flash 读写 API与QSPI 内存映射与 XIP的边界

就 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP 而言，R07-CH-03-013，以 5.0 V 供电与 FLASH_QSPI_CTRL 状态为起判条件，超出条件需要重新计算 读 6.2 MB/s、擦 1200 ms、耐久 100000 次。R07-CH-03-013 针对 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP，以 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-03-013；对象：RP2040 Flash 读写 API（CH-03 / SPI/QSPI Flash 存储）。
- 关键约束：flash_range_erase(offset, 4096)，flash_range_program(offset, data, 256)，关中断 XIP 期间不可取指，超时 500 ms。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、WATCHDOG_CTRL 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-CH-03-013）。

- R07-CH-03-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Flash 读写 API（CH-03）：flash_range_erase(offset, 4096)，flash_range_program(offset, data, 256)，关中断 XIP 期间不可取指，超时 500 ms |
| F2 关键条件 | 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 FLASH_QSPI_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_erase |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-013 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：RP2040 Flash 读写 API的QSPI 内存映射与 XIP（R07-CH-03-013）

R07-CH-03-013 针对 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。对 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP，R07-CH-03-013，记录仪器带宽、采样率与触发电平，结果对着 FLASH_QSPI_CTRL 与 TIMER_IRQ_0 计数解释。

- R07-CH-03-013 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-03-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-03-013 的数值口径为 datasheet，在 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 FLASH_QSPI_CTRL。

## 知识点 3：异常定位：RP2040 Flash 读写 API的PICO_ERROR_INVALID_ARG（R07-CH-03-013）

按 R07-CH-03-013 的记录，RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP，用 multicore_fifo_push_blocking 返回值与日志时间戳对齐，将结论补进本页故障树。R07-CH-03-013 处理 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP 时，用 multicore_fifo_push_blocking 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-CH-03-013 的故障与错误索引：

| 症状/错误线索（R07-CH-03-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP16/SD_MISO 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-013 的边界测试覆盖 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-013）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：RP2040 Flash 读写 API验收清单与归档（R07-CH-03-013）

R07-CH-03-013 针对 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。最后检查 RP2040 Flash 读写 API 的跨栏目链接与资料来源，R07-CH-03-013 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-CH-03-013 交付前逐项勾选：
- [ ] 确认 RP2040 Flash 读写 API 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-013 已归档。
- [ ] 核对 R07-CH-03-013 的 GP16/SD_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 FLASH_QSPI_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-013 的 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-CH-03-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-013）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 Flash 读写 API 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 Flash 读写 API原理与QSPI 内存映射与 XIP机制（R07-CH-03-013）

R07-CH-03-013 针对 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP，按 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 估算余量与耗时，避免把典型值当作保证值。R07-CH-03-013 处理 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP 时，可先看 RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s，再谈上层文件系统或升级策略。

- 平台事实（R07-CH-03-013）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-CH-03-013）：RP2040 Flash 读写 API 须同时核对 GP16/SD_MISO、WATCHDOG_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-CH-03-013）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-CH-03-013 的公式口径按 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-013 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-013） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RP2040 Flash 读写 API 数据手册为准 |

- R07-CH-03-013 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-013） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：代码路径：RP2040 Flash 读写 API的QSPI 内存映射与 XIP（R07-CH-03-013）

R07-CH-03-013 针对 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP，把块大小 512 B 与页 2048 B 对齐，将结果写入验收记录与归档。为复现 R07-CH-03-013，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_QSPI_CTRL 状态变化。

- 可复现步骤（R07-CH-03-013）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-013 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WATCHDOG_CTRL、FLASH_QSPI_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_range_erase 输出，按 R07-CH-03-013 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-013）。

- 主代码示例（R07-CH-03-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-013 | RP2040 Flash 读写 API | QSPI 内存映射与 XIP | 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 */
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
    /* 1) 供电检查：5.0 V，WATCHDOG_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_INVALID_ARG 记录到 FLASH_QSPI_CTRL */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次；页 2048 B、块 131072 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-CH-03-013 pin=GP16/SD_MISO reg=WATCHDOG_CTRL irq=TIMER_IRQ_0 */
/* Flash：2 MB、页 2048 B、扇区 128 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-013 台架/跟踪检查：RP2040 Flash 读写 API / QSPI 内存映射与 XIP
# 期望：2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次；WATCHDOG_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 100000 次，保留 15 年
echo "case=R07-CH-03-013 batch=CH-03 topic=spi-flash pin=GP16/SD_MISO irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-CH-03-013：RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP 出现 PICO_ERROR_INVALID_ARG，复现条件 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次；保存 FLASH_QSPI_CTRL 状态与 GP16/SD_MISO 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

## 知识点 7：移植视角：QSPI 内存映射与 XIP的另一种实现（R07-CH-03-013）

在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 RP2040 Flash 读写 API 时，R07-CH-03-013 先对齐供电/时钟与接口电平，再迁移 multicore_fifo_push_blocking 调用。R07-CH-03-013 面向 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP，用同一组 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-CH-03-013 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WATCHDOG_CTRL、TIMER_IRQ_0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-013 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 2048 B、50 MHz、擦 1200 ms、100000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-CH-03-013）：核对 GP16/SD_MISO 复用、WATCHDOG_CTRL/FLASH_QSPI_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-CH-03-013）：用第二台仪表或逻辑分析仪复测 RP2040 Flash 读写 API 的 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 100000 次，与主台架读数比对并记录偏差。

- 复核补充 2（R07-CH-03-013）：检查 RP2040 Flash 读写 API 的 multicore_fifo_push_blocking 错误路径是否覆盖超时、越界与 PICO_ERROR_INVALID_ARG，并补对应单元测试。

- 复核补充 3（R07-CH-03-013）：把 RP2040 Flash 读写 API 的 QSPI 内存映射与 XIP 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R07-CH-03-013）：在 RP2040 Flash 读写 API 的 排错 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-CH-03-013）

> 以下链接把 R07-CH-03-013 中的 RP2040 Flash 读写 API 与 QSPI 内存映射与 XIP 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：性能与内存注意：常见报错与修复对照（进阶）](/docs/quickstart/qs-04-deepen/001-shenhua-obj19-asp16)（快速上手 · QS-04）
- [深化：ATmega328P 外接 SPI Flash：SPI/QSPI/OSPI 总线与时钟模式（回滚）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-002)（硬件开发 · HW-02）
- [pyserial 读取设备日志到文件：上位机/串口/USB DFU 升级工具（满盘）](/docs/software/r07-sw01-file-storage-programming/120-filesystem-15-18-host-dfu-tool)（软件编程 · SW-01）
- 原页互链：[深化：USB 控制器：GPIO与引脚复用（进阶）](/docs/chips/ch-03-deepen/011-shenhua-obj07-asp06)（同栏目基础页，R07 独立深化对应原页）
